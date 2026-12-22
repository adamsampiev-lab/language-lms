// Live lessons: the tutor's screen leads, students' screens follow.
//
// The tutor taps "Start lesson". The app makes a short code (e.g. "K7M2QX")
// and keeps one small record up to date: liveSessions/{code}
//
//   { tutorUid, tutorName, route, meetingUrl, groupId, groupName, active,
//     act, updatedAt }
//
// * route: the page the tutor is showing. Students' apps open the same page.
// * act: what someone just did inside a block (played audio, flipped a card,
//   chose an answer ...), repeated on the other screens; see
//   widgets/live_sync.dart.
//     { by: uid, d: device id, t: true when it comes from the tutor,
//       l: that device's last 6 actions [{id, k: key, v: value as JSON}] }
//   Tutor and student see each other's actions. In a group lesson a
//   student's actions reach only the tutor.
//
// Video and voice stay in Zoom / Meet; this only syncs the lesson.

import 'dart:async';
import 'dart:convert';
import 'dart:math';

import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'auth_service.dart';
import 'doc_store.dart';

class LiveSession {
  final String code, tutorUid, tutorName, route, groupId, groupName;
  final bool active;

  /// Link of the video call, shown to students as "Join the call".
  final String meetingUrl;

  const LiveSession(this.code,
      {this.tutorUid = '',
      this.tutorName = '',
      required this.route,
      this.meetingUrl = '',
      this.groupId = '',
      this.groupName = '',
      this.active = true});

  factory LiveSession.fromMap(String code, Doc m) => LiveSession(
        code,
        tutorUid: (m['tutorUid'] ?? '') as String,
        tutorName: (m['tutorName'] ?? '') as String,
        route: (m['route'] ?? '/') as String,
        meetingUrl: (m['meetingUrl'] ?? '') as String,
        groupId: (m['groupId'] ?? '') as String,
        groupName: (m['groupName'] ?? '') as String,
        active: (m['active'] ?? false) as bool,
      );

  LiveSession at(String route) => LiveSession(code,
      tutorUid: tutorUid, tutorName: tutorName, route: route, meetingUrl: meetingUrl, groupId: groupId, groupName: groupName, active: active);
}

class LiveService extends ChangeNotifier {
  final DocStore store;
  final AuthService auth;
  final SharedPreferences _prefs;

  LiveService(this.store, this.auth, this._prefs) {
    _soundOn = _prefs.getBool(_soundPref) ?? false;
    _resume();
  }

  /// A lesson nobody touched for this long is over, even if nobody ended it.
  static const maxAge = Duration(hours: 4);

  LiveSession? _hosting, _following;
  StreamSubscription<Doc?>? _sub;

  /// The lesson this device is teaching (tutor), or null.
  LiveSession? get hosting => _hosting;

  /// The lesson this device is following (student), or null.
  LiveSession? get following => _following;

  LiveSession? get current => _hosting ?? _following;
  bool get inLesson => current != null;

  /// Goes up each time this device starts or joins a lesson. Blocks use it in
  /// their keys, so both sides begin the lesson from the same clean state.
  int epoch = 0;

  /// Set when the lesson this device followed was ended by the tutor; the
  /// app shows a message once and clears it.
  bool endedNotice = false;

  /// Letters and digits that can't be confused (no O/0, I/1).
  static String newCode() {
    const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
    final r = Random.secure();
    return List.generate(6, (_) => chars[r.nextInt(chars.length)]).join();
  }

  static String normalize(String code) => code.trim().toUpperCase().replaceAll(RegExp(r'[^A-Z0-9]'), '');

  // ----- sound -----
  static const _soundPref = 'liveSound';
  bool _soundOn = false;

  /// The tutor's "sound here too" choice, remembered on this device.
  bool get soundOn => _soundOn;
  set soundOn(bool v) {
    _soundOn = v;
    _prefs.setBool(_soundPref, v);
    notifyListeners();
  }

  /// Only the student's device is heard by default. The tutor's player runs
  /// silently, so that both stay in step.
  bool get muted => _hosting != null && !_soundOn;

  // ----- tutor -----
  Future<String> start(String route, {String meetingUrl = '', String groupId = '', String groupName = ''}) async {
    final code = newCode();
    final s = LiveSession(code,
        tutorUid: auth.uid!,
        tutorName: auth.displayName,
        route: route,
        meetingUrl: meetingUrl,
        groupId: groupId,
        groupName: groupName);
    await store.set('liveSessions/$code', {
      'tutorUid': s.tutorUid,
      'tutorName': s.tutorName,
      'route': route,
      'meetingUrl': meetingUrl,
      'groupId': groupId,
      'groupName': groupName,
      'active': true,
      'updatedAt': DocStore.now,
    });
    if (groupId.isNotEmpty) await store.update('groups/$groupId', {'live': code, 'liveAt': DocStore.now});
    _host(s);
    return code;
  }

  void _host(LiveSession s) {
    _hosting = s;
    epoch++;
    _remember(s.code);
    _sub?.cancel();
    // The tutor listens too: students' actions come back in the same record.
    _sub = store.watch('liveSessions/${s.code}').listen((d) => d == null ? null : _receive(d), onError: (_) {});
    notifyListeners();
  }

  /// The tutor opened another page.
  void moveTo(String route) {
    final h = _hosting;
    if (h == null || h.route == route) return;
    _hosting = h.at(route);
    store.update('liveSessions/${h.code}', {'route': route, 'updatedAt': DocStore.now}).catchError(_ignore);
  }

  static void _ignore(Object _) {}

  Future<void> end() async {
    final h = _hosting;
    if (h == null) return;
    _hosting = null;
    _sub?.cancel();
    _remember(null);
    notifyListeners();
    await store.update('liveSessions/${h.code}', {'active': false, 'updatedAt': DocStore.now});
    if (h.groupId.isNotEmpty) await store.update('groups/${h.groupId}', {'live': ''});
  }

  // ----- student -----

  /// Returns false if there is no active lesson with this code.
  Future<bool> join(String code) async {
    code = normalize(code);
    if (code.isEmpty) return false;
    final Doc? d;
    try {
      d = await store.get('liveSessions/$code');
    } catch (_) {
      return false;
    }
    if (d == null || d['active'] != true) return false;
    // The tutor opening their own link is already in the lesson.
    if (_hosting?.code == code) return true;
    // Actions from before joining are not repeated.
    _seen.addAll(_actionsOf(d).map((a) => '${a['id']}'));
    _following = LiveSession.fromMap(code, d);
    epoch++;
    _remember(code);
    await _sub?.cancel();
    _sub = store.watch('liveSessions/$code').listen((d) {
      if (d == null || d['active'] != true) return _stopFollowing(ended: true);
      final next = LiveSession.fromMap(code, d);
      final changed = next.route != _following?.route || next.meetingUrl != _following?.meetingUrl;
      _following = next;
      _receive(d);
      if (changed) notifyListeners();
    }, onError: (_) => _stopFollowing(ended: true));
    notifyListeners();
    return true;
  }

  void _stopFollowing({required bool ended}) {
    _sub?.cancel();
    _sub = null;
    _following = null;
    _remember(null);
    endedNotice = ended;
    notifyListeners();
  }

  void leave() => _stopFollowing(ended: false);

  // ----- after a page reload -----
  static final _codePref = 'liveCode${DocStore.demoTab}';
  void _remember(String? code) => code == null ? _prefs.remove(_codePref) : _prefs.setString(_codePref, code);

  /// Reloading the page does not drop anyone out of a running lesson.
  Future<void> _resume() async {
    final code = _prefs.getString(_codePref);
    // Two demo tabs share one storage; only a numbered tab knows its own.
    if (code == null || (store is DemoDocStore && DocStore.demoTab.isEmpty)) return;
    try {
      final d = await store.get('liveSessions/$code');
      final at = d?['updatedAt'];
      final fresh = d?['active'] == true && at is DateTime && DateTime.now().difference(at) < maxAge;
      if (!fresh) return _remember(null);
      if (d!['tutorUid'] == auth.uid) {
        _seen.addAll(_actionsOf(d).map((a) => '${a['id']}'));
        _host(LiveSession.fromMap(code, d));
      } else {
        await join(code);
      }
    } catch (_) {}
  }

  // ----- actions inside blocks -----
  final String _device = newCode();
  int _count = 0;
  List<Map<String, dynamic>> _sent = [];
  final Set<String> _seen = {};
  final Map<String, Set<void Function(Object?)>> _listeners = {};

  /// Actions that came in just before their block opened on this screen.
  final Map<String, (Object?, DateTime)> _early = {};

  static List<Map> _actionsOf(Doc d) {
    final l = (d['act'] as Map?)?['l'];
    return l is List ? [for (final a in l) if (a is Map) a] : const [];
  }

  /// Repeats [value] on the other screens (nothing happens outside a lesson).
  void send(String key, Object? value) {
    final s = current;
    final uid = auth.uid;
    if (s == null || uid == null) return;
    final a = {'id': '$_device${++_count}', 'k': key, 'v': jsonEncode(value)};
    _seen.add(a['id']!);
    _sent = [..._sent, a];
    if (_sent.length > 6) _sent = _sent.sublist(_sent.length - 6);
    store.update('liveSessions/${s.code}', {
      'act': {'by': uid, 'd': _device, 't': _hosting != null, 'l': _sent},
      'updatedAt': DocStore.now,
    }).catchError(_ignore);
  }

  void _receive(Doc d) {
    final act = d['act'];
    if (act is! Map || act['d'] == _device) return;
    if ('${d['groupId'] ?? ''}'.isNotEmpty && act['t'] != true && _hosting == null) return;
    for (final a in _actionsOf(d)) {
      if (!_seen.add('${a['id']}')) continue;
      final Object? value;
      try {
        value = jsonDecode('${a['v']}');
      } catch (_) {
        continue;
      }
      final key = '${a['k']}';
      final to = _listeners[key];
      if (to == null || to.isEmpty) {
        _early[key] = (value, DateTime.now());
      } else {
        for (final f in to.toList()) {
          f(value);
        }
      }
    }
  }

  /// Calls [apply] when someone else in the lesson sends an action with this
  /// key. Returns a function that stops listening.
  VoidCallback listen(String key, void Function(Object? value) apply) {
    (_listeners[key] ??= {}).add(apply);
    final early = _early.remove(key);
    if (early != null && DateTime.now().difference(early.$2) < const Duration(seconds: 4)) {
      scheduleMicrotask(() {
        if (_listeners[key]?.contains(apply) ?? false) apply(early.$1);
      });
    }
    return () => _listeners[key]?.remove(apply);
  }

  @override
  void dispose() {
    _sub?.cancel();
    super.dispose();
  }
}
