// What connects a tutor with their own students:
//
//   invites/{code}      a tutor's personal invitation, or a group's
//   groups/{id}         a tutor's group; members carry its id in users.groups
//   assignments/{id}    a task a tutor gave one student
//   submissions/{id}    homework a student sent; the tutor comments and grades
//   tutorCards/{uid}    the tutor's contacts and permanent video room
//   studentNotes/{uid}  the tutor's private note about a student; the student
//                       can't read it
//   progress/{uid}      sections a student finished, for the tutor and for
//                       the student's other devices
//
// firestore.rules makes sure a tutor reads only their own students' data.
// This service keeps the lists that the badges and banners need up to date
// for whoever is signed in; pages ask it for anything longer.

import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../state/app_state.dart';
import 'auth_service.dart';
import 'doc_store.dart';
import 'live_service.dart';

class Invite {
  final String code, tutorUid, tutorName, groupId, groupName;
  const Invite(this.code, {required this.tutorUid, required this.tutorName, this.groupId = '', this.groupName = ''});

  factory Invite.fromMap(String code, Doc m) => Invite(
        code,
        tutorUid: (m['tutorUid'] ?? '') as String,
        tutorName: (m['tutorName'] ?? '') as String,
        groupId: (m['groupId'] ?? '') as String,
        groupName: (m['groupName'] ?? '') as String,
      );
}

class Group {
  final String id, tutorUid, name, invite;

  /// Code of the group lesson that is running ('' = none) and when it began.
  final String liveCode;
  final DateTime? liveAt;
  const Group(this.id, {required this.tutorUid, required this.name, required this.invite, this.liveCode = '', this.liveAt});

  /// A lesson nobody ended (closed laptop) stops being announced after a while.
  bool get isLive => liveCode.isNotEmpty && liveAt != null && DateTime.now().difference(liveAt!) < LiveService.maxAge;

  factory Group.fromMap(String id, Doc m) => Group(
        id,
        tutorUid: (m['tutorUid'] ?? '') as String,
        name: (m['name'] ?? '') as String,
        invite: (m['invite'] ?? '') as String,
        liveCode: (m['live'] ?? '') as String,
        liveAt: m['liveAt'] as DateTime?,
      );
}

/// How students reach a tutor, and the tutor's permanent video room.
class TutorCard {
  final String name, telegram, whatsapp, email, room;
  const TutorCard({this.name = '', this.telegram = '', this.whatsapp = '', this.email = '', this.room = ''});

  factory TutorCard.fromMap(Doc m) => TutorCard(
        name: (m['name'] ?? '') as String,
        telegram: (m['telegram'] ?? '') as String,
        whatsapp: (m['whatsapp'] ?? '') as String,
        email: (m['email'] ?? '') as String,
        room: (m['room'] ?? '') as String,
      );
}

class Assignment {
  final String id, tutorUid, tutorName, studentUid, studentName, lessonId, title, note;
  final int section;
  final List<String> items;
  final DateTime? due, createdAt;

  const Assignment(this.id, this.tutorUid, this.tutorName, this.studentUid, this.studentName, this.lessonId, this.section, this.title,
      this.items, this.note, this.due, this.createdAt);

  factory Assignment.fromMap(String id, Doc m) => Assignment(
        id,
        (m['tutorUid'] ?? '') as String,
        (m['tutorName'] ?? '') as String,
        (m['studentUid'] ?? '') as String,
        (m['studentName'] ?? '') as String,
        (m['lesson'] ?? '') as String,
        (m['section'] as num? ?? 0).toInt(),
        (m['title'] ?? '') as String,
        [for (final x in (m['items'] as List? ?? const [])) '$x'],
        (m['note'] ?? '') as String,
        m['due'] as DateTime?,
        m['createdAt'] as DateTime?,
      );
}

class WorkItem {
  final String text, note;
  final bool done;
  const WorkItem(this.text, {this.done = false, this.note = ''});
  factory WorkItem.fromMap(Map m) => WorkItem('${m['text'] ?? ''}', done: m['done'] == true, note: '${m['note'] ?? ''}');
  Doc toMap() => {'text': text, 'done': done, 'note': note};
}

class Submission {
  final String id, tutorUid, studentUid, studentName, lessonId, title, written, comment, grade;
  final int section;
  final List<WorkItem> items;
  final bool checked;
  final DateTime? at, checkedAt;

  const Submission(this.id, this.tutorUid, this.studentUid, this.studentName, this.lessonId, this.section, this.title, this.items,
      this.written, this.checked, this.comment, this.grade, this.at, this.checkedAt);

  factory Submission.fromMap(String id, Doc m) => Submission(
        id,
        (m['tutorUid'] ?? '') as String,
        (m['studentUid'] ?? '') as String,
        (m['studentName'] ?? '') as String,
        (m['lesson'] ?? '') as String,
        (m['section'] as num? ?? 0).toInt(),
        (m['title'] ?? '') as String,
        [for (final x in (m['items'] as List? ?? const [])) if (x is Map) WorkItem.fromMap(x)],
        (m['written'] ?? '') as String,
        m['status'] == 'checked',
        (m['comment'] ?? '') as String,
        (m['grade'] ?? '') as String,
        m['at'] as DateTime?,
        m['checkedAt'] as DateTime?,
      );

  /// Works are listed newest first; one just sent may not have its time yet.
  static int newestFirst(Submission a, Submission b) => (b.at ?? DateTime.now()).compareTo(a.at ?? DateTime.now());
}

/// A student's finished sections and last lesson, as the tutor sees them.
class Progress {
  final List<String> done;
  final String last;
  final DateTime? updatedAt;
  const Progress(this.done, this.last, this.updatedAt);
}

class TutoringService extends ChangeNotifier {
  final DocStore store;
  final AuthService auth;
  final AppState state;

  TutoringService(this.store, this.auth, this.state) {
    auth.addListener(_sync);
    state.addListener(_scheduleProgress);
    _sync();
  }

  // ----- kept up to date for the signed-in person -----

  /// Tutor: own groups. Student: groups they are in.
  List<Group> groups = const [];

  /// Tutor: homework waiting to be checked. Student: everything they sent.
  List<Submission> submissions = const [];

  /// Student: tasks from the tutor.
  List<Assignment> assignments = const [];

  /// Tutor: own card. Student: their tutor's card.
  TutorCard? card;

  /// Admin: people who asked to become a tutor.
  int tutorRequests = 0;

  /// Tutor: works to check. Student: tasks not sent yet.
  int get openWork => auth.isTutor ? submissions.length : assignments.where((a) => submissionFor(a) == null).length;

  /// The latest work the student sent for a task (null = not sent yet).
  Submission? submissionFor(Assignment a) => submissions
      .where((s) =>
          s.lessonId == a.lessonId && s.section == a.section && (a.createdAt == null || s.at == null || s.at!.isAfter(a.createdAt!)))
      .firstOrNull;

  String _who = '-';
  final _subs = <StreamSubscription>[];
  final _groupSubs = <String, StreamSubscription>{};

  void _on<T>(Stream<T> stream, void Function(T) use) => _subs.add(stream.listen((v) {
        use(v);
        notifyListeners();
      }, onError: (Object e) => debugPrint('tutoring: $e')));

  void _clear() {
    for (final s in [..._subs, ..._groupSubs.values]) {
      s.cancel();
    }
    _subs.clear();
    _groupSubs.clear();
    groups = const [];
    submissions = const [];
    assignments = const [];
    card = null;
    tutorRequests = 0;
  }

  /// Called on every account change: (re)subscribes when the person, their
  /// role or their tutor changed.
  void _sync() {
    final uid = auth.uid;
    final tutorUid = auth.isTutor ? uid : auth.profile?.tutorUid;
    final who = '$uid ${auth.isTutor} ${auth.isAdmin} $tutorUid';
    if (who != _who) {
      final samePerson = _who.split(' ').first == '$uid';
      _who = who;
      _clear();
      if (uid != null) {
        List<Submission> works(List<DocRow> rows) =>
            [for (final r in rows) Submission.fromMap(r.id, r.data)]..sort(Submission.newestFirst);
        if (auth.isTutor) {
          _on(store.watchWhere('groups', {'tutorUid': uid}), (rows) {
            groups = [for (final r in rows) Group.fromMap(r.id, r.data)]
              ..sort((a, b) => a.name.toLowerCase().compareTo(b.name.toLowerCase()));
          });
          _on(store.watchWhere('submissions', {'tutorUid': uid, 'status': 'new'}), (rows) => submissions = works(rows));
          _ensureCard(uid).catchError((Object e) => debugPrint('tutoring: $e'));
          _moveOldNotes(uid).catchError((Object e) => debugPrint('tutoring: $e'));
          if (auth.isAdmin) _on(store.watchWhere('users', {'tutorRequest': true}), (rows) => tutorRequests = rows.length);
        } else {
          _on(store.watchWhere('submissions', {'studentUid': uid}), (rows) => submissions = works(rows));
          _on(store.watchWhere('assignments', {'studentUid': uid}), (rows) {
            assignments = [for (final r in rows) Assignment.fromMap(r.id, r.data)]
              ..sort((a, b) => (b.createdAt ?? DateTime.now()).compareTo(a.createdAt ?? DateTime.now()));
          });
        }
        if ((tutorUid ?? '').isNotEmpty) {
          _on(store.watch('tutorCards/$tutorUid'), (d) => card = d == null ? null : TutorCard.fromMap(d));
        }
      }
      if (!samePerson) _loadProgress();
      notifyListeners();
    }
    if (!auth.isTutor) _watchMyGroups();
  }

  void _watchMyGroups() {
    final ids = auth.profile?.groups ?? const <String>[];
    for (final gone in _groupSubs.keys.where((g) => !ids.contains(g)).toList()) {
      _groupSubs.remove(gone)?.cancel();
      groups = groups.where((g) => g.id != gone).toList();
      notifyListeners();
    }
    for (final id in ids) {
      if (_groupSubs.containsKey(id)) continue;
      _groupSubs[id] = store.watch('groups/$id').listen((d) {
        groups = [
          for (final g in groups) if (g.id != id) g,
          if (d != null) Group.fromMap(id, d),
        ];
        notifyListeners();
      }, onError: (_) {});
    }
  }

  // ----- invitations -----
  Future<Invite?> invite(String code) async {
    final c = LiveService.normalize(code);
    if (c.isEmpty) return null;
    try {
      final d = await store.get('invites/$c');
      return d == null ? null : Invite.fromMap(c, d);
    } catch (_) {
      return null;
    }
  }

  Future<String> _newInvite({String groupId = '', String groupName = ''}) async {
    final code = LiveService.newCode();
    await store.set('invites/$code', {
      'tutorUid': auth.uid,
      'tutorName': auth.displayName,
      'groupId': groupId,
      'groupName': groupName,
      'at': DocStore.now,
    });
    return code;
  }

  final Map<String, Future<String>> _personal = {};

  /// The tutor's personal invitation; made the first time it is needed.
  Future<String> personalInvite() {
    final uid = auth.uid!;
    return _personal[uid] ??= _findPersonal(uid);
  }

  Future<String> _findPersonal(String uid) async {
    try {
      final mine = await store.findWhere('invites', {'tutorUid': uid, 'groupId': ''});
      return mine.isEmpty ? await _newInvite() : mine.first.id;
    } catch (_) {
      _personal.remove(uid)?.ignore();
      rethrow;
    }
  }

  /// The signed-in student enrols with the tutor who made the invitation
  /// (and joins the group, if it is a group's).
  Future<void> accept(Invite i) {
    final p = auth.profile!;
    // Groups belong to a tutor, so a new tutor means leaving the old ones.
    final kept = p.tutorUid == i.tutorUid ? p.groups : const <String>[];
    return store.update('users/${p.uid}', {
      'tutorUid': i.tutorUid,
      'invite': i.code,
      'groups': <String>{...kept, if (i.groupId.isNotEmpty) i.groupId}.toList(),
    });
  }

  // ----- private notes -----
  /// [saved] and the [old] note from the student's profile as one text.
  static String joinNotes(String saved, String old) =>
      old.isEmpty || saved.contains(old) ? saved : [if (saved.isNotEmpty) saved, old].join('\n\n');

  Future<String> noteAbout(StudentProfile s) async {
    final d = await store.get('studentNotes/${s.uid}');
    return joinNotes((d?['note'] ?? '') as String, s.oldNote);
  }

  Future<void> saveNote(StudentProfile s, String note) async {
    await store.set('studentNotes/${s.uid}', {'note': note, 'updatedAt': DocStore.now});
    // Only once the new copy is saved, so nothing can get lost.
    if (s.oldNote.isNotEmpty) await store.update('users/${s.uid}', {'tutorNote': DocStore.remove});
  }

  /// Notes used to be in the student's profile, which the student can read.
  /// The first time a tutor (the admin: for everyone) opens this version,
  /// their notes move to studentNotes/.
  Future<void> _moveOldNotes(String uid) async {
    final key = 'notesMoved:$uid';
    final prefs = await SharedPreferences.getInstance();
    if (prefs.getBool(key) ?? false) return;
    for (final r in await store.findWhere('users', auth.isAdmin ? const {} : {'tutorUid': uid})) {
      final s = StudentProfile.fromMap(r.id, r.data);
      if (s.oldNote.isNotEmpty) await saveNote(s, await noteAbout(s));
    }
    await prefs.setBool(key, true);
  }

  // ----- groups -----
  Future<void> createGroup(String name) async {
    final id = store.newId();
    final code = await _newInvite(groupId: id, groupName: name);
    await store.set('groups/$id', {'tutorUid': auth.uid, 'name': name, 'invite': code, 'live': '', 'at': DocStore.now});
  }

  Future<void> renameGroup(Group g, String name) async {
    await store.update('groups/${g.id}', {'name': name});
    if (g.invite.isNotEmpty) await store.update('invites/${g.invite}', {'groupName': name});
  }

  Future<void> setMember(Group g, StudentProfile s, bool on) => store.update('users/${s.uid}', {
        'groups': on ? <String>{...s.groups, g.id}.toList() : [for (final x in s.groups) if (x != g.id) x],
      });

  Future<void> deleteGroup(Group g, List<StudentProfile> members) async {
    for (final s in members) {
      await setMember(g, s, false);
    }
    if (g.invite.isNotEmpty) await store.delete('invites/${g.invite}');
    await store.delete('groups/${g.id}');
  }

  // ----- homework -----
  Future<void> assign({
    required List<StudentProfile> to,
    required String lessonId,
    required int section,
    required String title,
    required List<String> items,
    String note = '',
    DateTime? due,
  }) async {
    for (final s in to) {
      await store.set('assignments/${store.newId()}', {
        'tutorUid': auth.uid,
        'tutorName': auth.displayName,
        'studentUid': s.uid,
        'studentName': s.label,
        'lesson': lessonId,
        'section': section,
        'title': title,
        'items': items,
        'note': note,
        'due': ?due,
        'createdAt': DocStore.now,
      });
    }
  }

  Future<void> removeAssignment(String id) => store.delete('assignments/$id');

  Future<void> submit({
    required String lessonId,
    required int section,
    required String title,
    required List<WorkItem> items,
    required String written,
  }) =>
      store.set('submissions/${store.newId()}', {
        'tutorUid': auth.profile!.tutorUid,
        'studentUid': auth.uid,
        'studentName': auth.displayName,
        'lesson': lessonId,
        'section': section,
        'title': title,
        'items': [for (final i in items) i.toMap()],
        'written': written,
        'at': DocStore.now,
        'status': 'new',
      });

  Future<void> check(Submission s, {required String comment, required String grade}) => store.update('submissions/${s.id}', {
        'status': 'checked',
        'comment': comment,
        'grade': grade,
        'checkedAt': DocStore.now,
      });

  /// Tutor: works already checked, newest first.
  Stream<List<Submission>> checked() => store.watchWhere('submissions', {'tutorUid': auth.uid, 'status': 'checked'}).map(
      (rows) => [for (final r in rows) Submission.fromMap(r.id, r.data)]..sort(Submission.newestFirst));

  /// The [tutorUid] filter is what lets the server allow a tutor's query;
  /// the admin may ask for any student's.
  Map<String, Object?> _of(String studentUid) => {'studentUid': studentUid, if (!auth.isAdmin) 'tutorUid': auth.uid};

  Stream<List<Assignment>> assignmentsOf(String studentUid) =>
      store.watchWhere('assignments', _of(studentUid)).map((rows) => [for (final r in rows) Assignment.fromMap(r.id, r.data)]
        ..sort((a, b) => (b.createdAt ?? DateTime.now()).compareTo(a.createdAt ?? DateTime.now())));

  Stream<List<Submission>> submissionsOf(String studentUid) => store
      .watchWhere('submissions', _of(studentUid))
      .map((rows) => [for (final r in rows) Submission.fromMap(r.id, r.data)]..sort(Submission.newestFirst));

  // ----- tutor's card -----
  /// Students read their tutor's name from the card, so every tutor has one.
  Future<void> _ensureCard(String uid) async {
    if (await store.get('tutorCards/$uid') == null && auth.uid == uid) await saveCard();
  }

  Future<void> saveCard({String? telegram, String? whatsapp, String? email, String? room}) => store.set('tutorCards/${auth.uid}', {
        'name': auth.displayName,
        'telegram': telegram ?? card?.telegram ?? '',
        'whatsapp': whatsapp ?? card?.whatsapp ?? '',
        'email': email ?? card?.email ?? '',
        'room': room ?? card?.room ?? '',
      });

  // ----- progress -----
  Future<Progress?> progressOf(String uid) async {
    final d = await store.get('progress/$uid');
    if (d == null) return null;
    return Progress([for (final x in (d['done'] as List? ?? const [])) '$x'], (d['last'] ?? '') as String, d['updatedAt'] as DateTime?);
  }

  Timer? _progressTimer;
  String? _progressFor;
  String _saved = '';

  /// Signing in brings the account's progress to this device. Progress made
  /// here before signing in is added to it, unless it was someone else's.
  Future<void> _loadProgress() async {
    _progressTimer?.cancel();
    _progressFor = null;
    final uid = auth.uid;
    if (uid == null || auth.profile == null) return;
    try {
      final p = await progressOf(uid);
      if (auth.uid != uid) return;
      state.takeProgress(uid, p?.done ?? const [], p?.last ?? '');
      _progressFor = uid;
      _saved = p == null ? '' : _snapshot(p.done, p.last);
      _scheduleProgress();
    } catch (_) {
      // Offline: this device's progress is kept and sent next time.
    }
  }

  static String _snapshot(Iterable<String> done, String last) => '${(done.toList()..sort()).join(',')}|$last';

  void _scheduleProgress() {
    final uid = _progressFor;
    if (uid == null || auth.uid != uid) return;
    final now = _snapshot(state.doneSections, state.lastLessonId ?? '');
    if (now == _saved || now == '|') return;
    _progressTimer?.cancel();
    _progressTimer = Timer(const Duration(milliseconds: 1500), () async {
      if (auth.uid != uid) return;
      try {
        await store.set('progress/$uid', {
          'done': state.doneSections.toList(),
          'last': state.lastLessonId ?? '',
          'updatedAt': DocStore.now,
        });
        _saved = now;
      } catch (_) {}
    });
  }

  @override
  void dispose() {
    auth.removeListener(_sync);
    state.removeListener(_scheduleProgress);
    _progressTimer?.cancel();
    _clear();
    super.dispose();
  }
}
