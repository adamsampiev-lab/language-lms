// Accounts: students and the tutor.
//
// Students sign up with name, email and password and must accept the terms
// and the privacy notice (KVKK + GDPR) and confirm they are 18 or older.
// A new account gets a free trial (features.freeTrialDays in the config).
// After that, access runs until "accessUntil", which only the tutor can set
// (manual bank transfer / EFT: the student pays, the tutor switches access on).
//
// Roles:
//   student – users/{uid}; "tutorUid" is the tutor they enrolled with
//   tutor   – a document tutors/{uid} exists; sees only their own students
//   admin   – a document admins/{uid} exists; sees everyone, adds tutors and
//             moves students between tutors. That document can only be made
//             from Cloud Shell (tool/make-admin.sh), never from the app.
// Someone can ask to become a tutor (users.tutorRequest); the admin decides.
// firestore.rules enforces all of this on the server too.
//
// Two implementations:
//   FirebaseAuthService – Firebase Authentication + Firestore users/{uid}
//   DemoAuthService     – everything kept on this device, for demo mode

import 'dart:async';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../config/app_config.dart';
import 'doc_store.dart';

/// Version of the terms + privacy notice the student accepted. Bump it when
/// the texts change, and the app asks everyone to accept again.
const consentVersion = '2026-12-22';

class StudentProfile {
  final String uid;
  final String name;
  final String email;
  final DateTime? createdAt;
  final DateTime? accessUntil;
  final DateTime? paymentNoticeAt;
  final String paymentNote;
  final String consentVersionAccepted;

  /// A tutor's note from before notes had their own place (studentNotes/),
  /// until TutoringService moves it there.
  final String oldNote;

  /// The tutor this student enrolled with ('' = none).
  final String tutorUid;

  /// Ids of the tutor's groups this student is in.
  final List<String> groups;

  /// Asked to become a tutor and waits for the admin.
  final bool tutorRequest;

  const StudentProfile({
    required this.uid,
    required this.name,
    required this.email,
    this.createdAt,
    this.accessUntil,
    this.paymentNoticeAt,
    this.paymentNote = '',
    this.consentVersionAccepted = '',
    this.oldNote = '',
    this.tutorUid = '',
    this.groups = const [],
    this.tutorRequest = false,
  });

  String get label => name.trim().isEmpty ? email : name.trim();

  DateTime? trialEnd(int days) => days <= 0 ? null : createdAt?.add(Duration(days: days));

  bool inTrial(int days, [DateTime? now]) => trialEnd(days)?.isAfter(now ?? DateTime.now()) ?? false;
  bool paid([DateTime? now]) => accessUntil?.isAfter(now ?? DateTime.now()) ?? false;
  bool hasAccess(int trialDays) => paid() || inTrial(trialDays);
  bool get consentCurrent => consentVersionAccepted == consentVersion;

  /// Days of access left (trial or paid), 0 when none.
  int daysLeft(int trialDays) {
    final now = DateTime.now();
    final ends = [accessUntil, trialEnd(trialDays)].whereType<DateTime>().where((d) => d.isAfter(now)).toList()..sort();
    return ends.isEmpty ? 0 : ends.last.difference(now).inHours ~/ 24 + 1;
  }

  static DateTime? _date(dynamic v) => v is Timestamp
      ? v.toDate()
      : v is DateTime
      ? v
      : v is String
          ? DateTime.tryParse(v)
          : v is int
              ? DateTime.fromMillisecondsSinceEpoch(v)
              : null;

  factory StudentProfile.fromMap(String uid, Map<String, dynamic> m) => StudentProfile(
        uid: uid,
        name: (m['name'] ?? '') as String,
        email: (m['email'] ?? '') as String,
        createdAt: _date(m['createdAt']),
        accessUntil: _date(m['accessUntil']),
        paymentNoticeAt: _date((m['paymentNotice'] as Map?)?['at']),
        paymentNote: ((m['paymentNotice'] as Map?)?['note'] ?? '') as String,
        consentVersionAccepted: ((m['consent'] as Map?)?['version'] ?? '') as String,
        oldNote: (m['tutorNote'] ?? '') as String,
        tutorUid: (m['tutorUid'] ?? '') as String,
        groups: [for (final g in (m['groups'] as List? ?? const [])) '$g'],
        tutorRequest: m['tutorRequest'] == true,
      );

  /// Everything stored about the student, for "Download my data" (GDPR art. 15/20).
  Map<String, dynamic> toExport() => {
        'uid': uid,
        'name': name,
        'email': email,
        'createdAt': createdAt?.toIso8601String(),
        'accessUntil': accessUntil?.toIso8601String(),
        'paymentNotice': paymentNoticeAt == null ? null : {'at': paymentNoticeAt!.toIso8601String(), 'note': paymentNote},
        'consentVersion': consentVersionAccepted,
        'tutorUid': tutorUid,
        'groups': groups,
      };
}

/// Error with a short code the screens turn into a translated message:
/// wrong-password, email-in-use, weak-password, invalid-email,
/// not-a-tutor, requires-recent-login, network, unknown.
class AuthFailure implements Exception {
  final String code;
  AuthFailure(this.code);
  @override
  String toString() => code;
}

/// A tutor in the admin's list.
class TutorInfo {
  final String uid, name, email;
  const TutorInfo(this.uid, this.name, this.email);
  String get label => name.trim().isEmpty ? email : name.trim();
}

abstract class AuthService extends ChangeNotifier {
  final DocStore store;
  AuthService(this.store);

  bool get isSignedIn;

  /// Tutor or admin.
  bool get isTutor;
  bool get isAdmin;
  String? get email;
  String? get uid;

  /// The signed-in person's profile (null for none / tutor without one).
  StudentProfile? get profile;

  /// How this person is called in invitations and homework.
  String get displayName {
    final n = profile?.name.trim() ?? '';
    return n.isEmpty ? (email ?? '').split('@').first : n;
  }

  Future<void> init();

  Future<void> signUp({required String name, required String email, required String password, bool wantsToTeach = false});
  Future<void> signIn({required String email, required String password});

  /// Signs in and checks the account is a tutor; throws not-a-tutor if not.
  Future<void> signInTutor({required String email, required String password});
  Future<void> signOut();
  Future<void> sendPasswordReset(String email);

  /// Deletes the account and its data (GDPR art. 17). [password] is needed
  /// when the sign-in is old.
  Future<void> deleteAccount({String? password});

  /// True for the demo: the tutor form asks only for a password.
  bool get needsEmail;

  // ----- own profile -----
  static Doc _consent() => {'version': consentVersion, 'at': DocStore.now, 'terms': true, 'privacy': true, 'adult': true};

  static Doc _newUser(String name, String email, bool wantsToTeach) => {
        'name': name,
        'email': email,
        'createdAt': DocStore.now,
        'consent': _consent(),
        if (wantsToTeach) 'tutorRequest': true,
      };

  Future<void> _updateMe(Doc data) => store.update('users/${uid!}', data);

  Future<void> acceptCurrentConsent() => _updateMe({'consent': _consent()});
  Future<void> updateName(String name) => _updateMe({'name': name});
  Future<void> sendPaymentNotice(String note) => _updateMe({
        'paymentNotice': {'at': DocStore.now, 'note': note},
      });

  /// Asks the admin to make this account a tutor (or takes the request back).
  Future<void> requestTutor(bool on) => _updateMe({'tutorRequest': on});

  /// Homework, tasks, progress and the tutor's note of a student who deletes their account.
  Future<void> _deleteMyData(String uid) async {
    for (final c in const ['submissions', 'assignments']) {
      for (final d in await store.findWhere(c, {'studentUid': uid})) {
        await store.delete('$c/${d.id}');
      }
    }
    await store.delete('progress/$uid');
    await store.delete('studentNotes/$uid');
    await store.delete('users/$uid');
  }

  // ----- tutor: own students; admin: everyone -----
  Stream<List<StudentProfile>> students() =>
      store.watchWhere('users', isAdmin ? const {} : {'tutorUid': uid}).map((rows) => [for (final r in rows) StudentProfile.fromMap(r.id, r.data)]
        ..sort((a, b) => (b.createdAt ?? DateTime.now()).compareTo(a.createdAt ?? DateTime.now())));

  Future<void> setAccessUntil(String uid, DateTime? until) =>
      store.update('users/$uid', {'accessUntil': until ?? DocStore.remove});

  // ----- admin only -----
  /// Everyone who can have students: the tutors and the admin, whose role is
  /// not in tutors/.
  Stream<List<TutorInfo>> tutors() => store.watchWhere('tutors', const {}).map((rows) => [
        if (isAdmin && !rows.any((r) => r.id == uid)) TutorInfo(uid!, displayName, email ?? ''),
        for (final r in rows) TutorInfo(r.id, (r.data['name'] ?? '') as String, (r.data['email'] ?? '') as String),
      ]..sort((a, b) => a.label.toLowerCase().compareTo(b.label.toLowerCase())));

  Future<void> makeTutor(StudentProfile s) async {
    await store.set('tutors/${s.uid}', {'name': s.name, 'email': s.email, 'addedAt': DocStore.now});
    if (s.tutorRequest) await declineTutor(s.uid);
  }

  /// Closes a request without making the person a tutor.
  Future<void> declineTutor(String uid) => store.update('users/$uid', {'tutorRequest': false});
  Future<void> removeTutor(String uid) => store.delete('tutors/$uid');

  /// Moves a student to another tutor ('' = none). Groups belong to a tutor,
  /// so the student leaves the old ones.
  Future<void> moveStudent(String uid, String tutorUid) =>
      store.update('users/$uid', {'tutorUid': tutorUid, 'groups': <String>[]});

  static AuthService create(AppConfig config, DocStore store) =>
      config.usesFirebase ? FirebaseAuthService(config, store) : DemoAuthService(config, store);
}

// =====================================================================
// Firebase
// =====================================================================
class FirebaseAuthService extends AuthService {
  final AppConfig config;
  FirebaseAuthService(this.config, super.store);
  final _auth = FirebaseAuth.instance;
  bool _tutor = false, _admin = false;
  StudentProfile? _profile;
  StreamSubscription<Doc?>? _profileSub;

  @override
  bool get isSignedIn => _auth.currentUser != null;
  @override
  bool get isTutor => _tutor || _admin;
  @override
  bool get isAdmin => _admin;
  @override
  String? get email => _auth.currentUser?.email;
  @override
  String? get uid => _auth.currentUser?.uid;
  @override
  StudentProfile? get profile => _profile;
  @override
  bool get needsEmail => true;

  @override
  Future<void> init() async {
    await _refresh(_auth.currentUser);
    _auth.authStateChanges().listen((u) async {
      await _refresh(u);
      notifyListeners();
    });
  }

  Future<bool> _exists(String path) async {
    try {
      return await store.get(path) != null;
    } catch (_) {
      return false;
    }
  }

  Future<void> _readRole(String uid) async {
    final r = await Future.wait([_exists('tutors/$uid'), _exists('admins/$uid')]);
    _tutor = r[0];
    _admin = r[1];
  }

  Future<void> _refresh(User? u) async {
    _profileSub?.cancel();
    _profileSub = null;
    if (u == null) {
      _tutor = _admin = false;
      _profile = null;
      return;
    }
    await _readRole(u.uid);
    // The server rules read the trial length and the account requirement
    // from settings/app, so keep it in line with app_config.json.
    if (isTutor) {
      FirebaseFirestore.instance.doc('settings/app').set({
        'requireAccount': config.requireAccount,
        'freeTrialDays': config.freeTrialDays,
      }, SetOptions(merge: true)).ignore();
    }
    StudentProfile? read(Doc? d) => d == null ? null : StudentProfile.fromMap(u.uid, d);
    try {
      _profile = read(await store.get('users/${u.uid}'));
    } catch (_) {
      _profile = null;
    }
    // Live updates, so access turns on the moment the tutor switches it.
    _profileSub = store.watch('users/${u.uid}').listen((d) async {
      final asked = _profile?.tutorRequest ?? false;
      _profile = read(d);
      // The admin answered a "make me a tutor" request.
      if (asked && !(_profile?.tutorRequest ?? false)) await _readRole(u.uid);
      notifyListeners();
    }, onError: (_) {});
  }

  AuthFailure _map(FirebaseAuthException e) => AuthFailure(switch (e.code) {
        'wrong-password' || 'user-not-found' || 'invalid-credential' || 'invalid-login-credentials' => 'wrong-password',
        'email-already-in-use' => 'email-in-use',
        'weak-password' => 'weak-password',
        'invalid-email' => 'invalid-email',
        'requires-recent-login' => 'requires-recent-login',
        'network-request-failed' => 'network',
        _ => 'unknown',
      });

  @override
  Future<void> signUp({required String name, required String email, required String password, bool wantsToTeach = false}) async {
    try {
      final cred = await _auth.createUserWithEmailAndPassword(email: email, password: password);
      // The email as Firebase stores it (the rules compare them).
      await store.set('users/${cred.user!.uid}', AuthService._newUser(name, cred.user!.email ?? email, wantsToTeach));
      await _refresh(cred.user);
      notifyListeners();
    } on FirebaseAuthException catch (e) {
      throw _map(e);
    }
  }

  @override
  Future<void> signIn({required String email, required String password}) async {
    try {
      final cred = await _auth.signInWithEmailAndPassword(email: email, password: password);
      await _refresh(cred.user);
      notifyListeners();
    } on FirebaseAuthException catch (e) {
      throw _map(e);
    }
  }

  @override
  Future<void> signInTutor({required String email, required String password}) async {
    await signIn(email: email, password: password);
    if (!isTutor) {
      await signOut();
      throw AuthFailure('not-a-tutor');
    }
  }

  @override
  Future<void> signOut() async {
    await _auth.signOut();
    await _refresh(null);
    notifyListeners();
  }

  @override
  Future<void> sendPasswordReset(String email) async {
    try {
      await _auth.sendPasswordResetEmail(email: email);
    } on FirebaseAuthException catch (e) {
      throw _map(e);
    }
  }

  @override
  Future<void> deleteAccount({String? password}) async {
    final u = _auth.currentUser;
    if (u == null) return;
    try {
      if (password != null && u.email != null) {
        await u.reauthenticateWithCredential(EmailAuthProvider.credential(email: u.email!, password: password));
      }
      await _deleteMyData(u.uid);
      await u.delete();
      await _refresh(null);
      notifyListeners();
    } on FirebaseAuthException catch (e) {
      throw _map(e);
    }
  }
}

// =====================================================================
// Demo mode: accounts stored on this device only
// =====================================================================
class DemoAuthService extends AuthService {
  final AppConfig config;
  DemoAuthService(this.config, super.store);

  /// The built-in demo tutor, who is also the admin. More tutors can be made
  /// on the Students page; they sign in with their email like students.
  static const tutorId = 'demo-tutor';
  static final _currentKey = 'demo_current_uid${DocStore.demoTab}';
  static final _tutorKey = 'demo_tutor_signed_in${DocStore.demoTab}';

  String? _uid;
  bool _tutor = false;
  StudentProfile? _profile;
  StreamSubscription<Doc?>? _sub, _roleSub;

  @override
  bool get isSignedIn => _uid != null;
  @override
  bool get isTutor => isAdmin || _tutor;
  @override
  bool get isAdmin => _uid == tutorId;
  @override
  String? get email => isAdmin ? 'demo tutor' : _profile?.email;
  @override
  String? get uid => _uid;
  @override
  StudentProfile? get profile => _profile;
  @override
  bool get needsEmail => false;
  @override
  String get displayName => isAdmin && config.tutorName.isNotEmpty ? config.tutorName : super.displayName;

  @override
  Future<void> init() async {
    final p = await SharedPreferences.getInstance();
    await _enter((p.getBool(_tutorKey) ?? false) ? tutorId : p.getString(_currentKey), save: false);
  }

  Future<void> _enter(String? uid, {bool save = true}) async {
    _sub?.cancel();
    _roleSub?.cancel();
    final d = uid == null ? null : await store.get('users/$uid');
    if (uid != tutorId && d == null) uid = null;
    _uid = uid;
    _profile = d == null ? null : StudentProfile.fromMap(uid!, d);
    _tutor = uid != null && await store.get('tutors/$uid') != null;
    if (isAdmin) await store.set('tutors/$tutorId', {'name': displayName, 'email': 'demo tutor', 'addedAt': DocStore.now});
    if (uid != null && uid != tutorId) {
      _sub = store.watch('users/$uid').listen((d) {
        _profile = d == null ? null : StudentProfile.fromMap(uid!, d);
        notifyListeners();
      });
      _roleSub = store.watch('tutors/$uid').listen((d) {
        if (_tutor == (d != null)) return;
        _tutor = d != null;
        notifyListeners();
      });
    }
    if (save) {
      final p = await SharedPreferences.getInstance();
      uid == null || isAdmin ? await p.remove(_currentKey) : await p.setString(_currentKey, uid);
      await p.setBool(_tutorKey, isAdmin);
      notifyListeners();
    }
  }

  Future<DocRow?> _byEmail(String email) async {
    for (final r in await store.findWhere('users', const {})) {
      if ((r.data['email'] as String).toLowerCase() == email.toLowerCase()) return r;
    }
    return null;
  }

  @override
  Future<void> signUp({required String name, required String email, required String password, bool wantsToTeach = false}) async {
    if (!email.contains('@')) throw AuthFailure('invalid-email');
    if (password.length < 6) throw AuthFailure('weak-password');
    if (await _byEmail(email) != null) throw AuthFailure('email-in-use');
    final id = 'demo-${store.newId().substring(0, 10)}';
    await store.set('users/$id', {
      ...AuthService._newUser(name, email, wantsToTeach),
      'password': password, // demo only: never do this with real accounts
    });
    await _enter(id);
  }

  @override
  Future<void> signIn({required String email, required String password}) async {
    final r = await _byEmail(email);
    if (r == null || r.data['password'] != password) throw AuthFailure('wrong-password');
    await _enter(r.id);
  }

  @override
  Future<void> signInTutor({required String email, required String password}) async {
    if (password != config.demoTutorPassword) throw AuthFailure('wrong-password');
    await _enter(tutorId);
  }

  @override
  Future<void> signOut() => _enter(null);

  @override
  Future<void> sendPasswordReset(String email) async {}

  @override
  Future<void> deleteAccount({String? password}) async {
    final id = _uid;
    if (id == null) return;
    await _sub?.cancel();
    await _deleteMyData(id);
    await _enter(null);
  }
}
