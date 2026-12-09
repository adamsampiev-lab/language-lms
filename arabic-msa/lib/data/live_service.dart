// Live-class sync: the tutor's screen leads, students' screens follow.
//
// The tutor opens a lesson in live-class mode and taps "Start live class".
// The app makes a short code (e.g. "K7M2QX") and keeps one small record up
// to date: which lesson and which section the tutor is showing. Students
// type the code (or open /join/K7M2QX) and their app jumps along with the
// tutor. Video and voice stay in Zoom / Meet; this only syncs the lesson.
//
//   Firebase: Firestore liveSessions/{code}
//             { tutorUid, lessonId, sectionIndex, active, updatedAt }
//   Demo:     the browser's local storage, so it works between two tabs of
//             the same browser (open the app twice to try it).

import 'dart:async';
import 'dart:convert';
import 'dart:math';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../config/app_config.dart';

class LiveSession {
  final String code;
  final String lessonId;
  final int sectionIndex;
  final bool active;

  /// Zoom / Google Meet link of the call, shown to students as "Join video call".
  final String meetingUrl;

  const LiveSession(this.code, this.lessonId, this.sectionIndex, {this.active = true, this.meetingUrl = ''});

  factory LiveSession.fromMap(String code, Map<String, dynamic> m) => LiveSession(
        code,
        (m['lessonId'] ?? '') as String,
        (m['sectionIndex'] ?? 0) as int,
        active: (m['active'] ?? false) as bool,
        meetingUrl: (m['meetingUrl'] ?? '') as String,
      );
}

abstract class LiveService extends ChangeNotifier {
  /// The class this device is teaching (tutor), or null.
  LiveSession? get hosting;

  /// The class this device is following (student), or null.
  LiveSession? get following;

  /// Set when the class this device followed was ended by the tutor; the
  /// shell shows a message once and clears it.
  bool endedNotice = false;

  Future<String> start(String lessonId, int sectionIndex, {String meetingUrl = ''});
  Future<void> moveTo(String lessonId, int sectionIndex);
  Future<void> end();

  /// Returns false if there is no active class with this code.
  Future<bool> join(String code);
  void leave();

  /// Letters and digits that can't be confused (no O/0, I/1).
  static String newCode() {
    const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
    final r = Random.secure();
    return List.generate(6, (_) => chars[r.nextInt(chars.length)]).join();
  }

  static String normalize(String code) => code.trim().toUpperCase().replaceAll(RegExp(r'[^A-Z0-9]'), '');

  static LiveService create(AppConfig config) => config.usesFirebase ? FirebaseLiveService() : DemoLiveService();
}

class FirebaseLiveService extends LiveService {
  final _db = FirebaseFirestore.instance;
  LiveSession? _hosting, _following;
  StreamSubscription? _sub;

  @override
  LiveSession? get hosting => _hosting;
  @override
  LiveSession? get following => _following;

  DocumentReference<Map<String, dynamic>> _doc(String code) => _db.doc('liveSessions/$code');

  @override
  Future<String> start(String lessonId, int sectionIndex, {String meetingUrl = ''}) async {
    final code = LiveService.newCode();
    await _doc(code).set({
      'tutorUid': FirebaseAuth.instance.currentUser!.uid,
      'lessonId': lessonId,
      'sectionIndex': sectionIndex,
      'active': true,
      'meetingUrl': meetingUrl,
      'updatedAt': FieldValue.serverTimestamp(),
    });
    _hosting = LiveSession(code, lessonId, sectionIndex, meetingUrl: meetingUrl);
    notifyListeners();
    return code;
  }

  @override
  Future<void> moveTo(String lessonId, int sectionIndex) async {
    final h = _hosting;
    if (h == null || (h.lessonId == lessonId && h.sectionIndex == sectionIndex)) return;
    _hosting = LiveSession(h.code, lessonId, sectionIndex, meetingUrl: h.meetingUrl);
    await _doc(h.code).update({'lessonId': lessonId, 'sectionIndex': sectionIndex, 'updatedAt': FieldValue.serverTimestamp()});
  }

  @override
  Future<void> end() async {
    final h = _hosting;
    _hosting = null;
    notifyListeners();
    if (h != null) await _doc(h.code).update({'active': false, 'updatedAt': FieldValue.serverTimestamp()});
  }

  @override
  Future<bool> join(String code) async {
    code = LiveService.normalize(code);
    if (code.isEmpty) return false;
    final DocumentSnapshot<Map<String, dynamic>> d;
    try {
      d = await _doc(code).get();
    } catch (_) {
      return false;
    }
    if (!d.exists || d.data()?['active'] != true) return false;
    await _sub?.cancel();
    _following = LiveSession.fromMap(code, d.data()!);
    _sub = _doc(code).snapshots().listen((s) {
      final next = s.exists ? LiveSession.fromMap(code, s.data()!) : null;
      if (next == null || !next.active) {
        _stopFollowing(ended: true);
        return;
      }
      _following = next;
      notifyListeners();
    }, onError: (_) => _stopFollowing(ended: true));
    notifyListeners();
    return true;
  }

  void _stopFollowing({required bool ended}) {
    _sub?.cancel();
    _sub = null;
    _following = null;
    endedNotice = ended;
    notifyListeners();
  }

  @override
  void leave() => _stopFollowing(ended: false);
}

/// Demo mode: sessions live in the browser's local storage, read fresh on
/// every poll so a second tab sees the tutor's tab move.
class DemoLiveService extends LiveService {
  static const _key = 'demo_live_sessions_v1';
  final _prefs = SharedPreferencesAsync();
  LiveSession? _hosting, _following;
  Timer? _poll;

  @override
  LiveSession? get hosting => _hosting;
  @override
  LiveSession? get following => _following;

  Future<Map<String, dynamic>> _all() async {
    final raw = await _prefs.getString(_key);
    return raw == null ? {} : Map<String, dynamic>.from(jsonDecode(raw) as Map);
  }

  Future<void> _put(LiveSession s) async {
    final all = await _all();
    all[s.code] = {'lessonId': s.lessonId, 'sectionIndex': s.sectionIndex, 'active': s.active, 'meetingUrl': s.meetingUrl};
    await _prefs.setString(_key, jsonEncode(all));
  }

  @override
  Future<String> start(String lessonId, int sectionIndex, {String meetingUrl = ''}) async {
    final s = LiveSession(LiveService.newCode(), lessonId, sectionIndex, meetingUrl: meetingUrl);
    await _put(s);
    _hosting = s;
    notifyListeners();
    return s.code;
  }

  @override
  Future<void> moveTo(String lessonId, int sectionIndex) async {
    final h = _hosting;
    if (h == null || (h.lessonId == lessonId && h.sectionIndex == sectionIndex)) return;
    _hosting = LiveSession(h.code, lessonId, sectionIndex, meetingUrl: h.meetingUrl);
    await _put(_hosting!);
  }

  @override
  Future<void> end() async {
    final h = _hosting;
    _hosting = null;
    notifyListeners();
    if (h != null) await _put(LiveSession(h.code, h.lessonId, h.sectionIndex, active: false, meetingUrl: h.meetingUrl));
  }

  Future<LiveSession?> _read(String code) async {
    final m = (await _all())[code];
    return m == null ? null : LiveSession.fromMap(code, Map<String, dynamic>.from(m as Map));
  }

  @override
  Future<bool> join(String code) async {
    code = LiveService.normalize(code);
    final s = await _read(code);
    if (s == null || !s.active) return false;
    _following = s;
    _poll?.cancel();
    _poll = Timer.periodic(const Duration(milliseconds: 800), (_) async {
      final next = await _read(code);
      if (_following == null) return;
      if (next == null || !next.active) {
        _stopFollowing(ended: true);
      } else if (next.lessonId != _following!.lessonId || next.sectionIndex != _following!.sectionIndex) {
        _following = next;
        notifyListeners();
      }
    });
    notifyListeners();
    return true;
  }

  void _stopFollowing({required bool ended}) {
    _poll?.cancel();
    _poll = null;
    _following = null;
    endedNotice = ended;
    notifyListeners();
  }

  @override
  void leave() => _stopFollowing(ended: false);
}
