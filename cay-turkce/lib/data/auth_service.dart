// Accounts: students and the tutor.
//
// Students sign up with name, email and password and must accept the terms
// and the privacy notice (KVKK + GDPR) and confirm they are 18 or older.
// A new account gets a free trial (features.freeTrialDays in the config).
// After that, access runs until "accessUntil", which only the tutor can set
// (manual bank transfer / EFT: the student pays, the tutor switches access on).
//
// The tutor signs in with the same form. A user is a tutor if a document
// tutors/{uid} exists in Firestore. That document is created by hand in the
// Firebase console, so nobody can make themselves a tutor from the app.
// firestore.rules enforces all of this on the server too.
//
// Two implementations:
//   FirebaseAuthService – Firebase Authentication + Firestore users/{uid}
//   DemoAuthService     – everything kept on this device, for demo mode

import 'dart:convert';
import 'dart:math';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../config/app_config.dart';

/// Version of the terms + privacy notice the student accepted. Bump it when
/// the texts change, and the app asks everyone to accept again.
const consentVersion = '2026-12-04';

class StudentProfile {
  final String uid;
  final String name;
  final String email;
  final DateTime? createdAt;
  final DateTime? accessUntil;
  final DateTime? paymentNoticeAt;
  final String paymentNote;
  final String consentVersionAccepted;
  final String tutorNote;

  const StudentProfile({
    required this.uid,
    required this.name,
    required this.email,
    this.createdAt,
    this.accessUntil,
    this.paymentNoticeAt,
    this.paymentNote = '',
    this.consentVersionAccepted = '',
    this.tutorNote = '',
  });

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
        tutorNote: (m['tutorNote'] ?? '') as String,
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

abstract class AuthService extends ChangeNotifier {
  bool get isSignedIn;
  bool get isTutor;
  String? get email;
  String? get uid;

  /// The signed-in student's profile (null for none / tutor without one).
  StudentProfile? get profile;

  Future<void> init();

  Future<void> signUp({required String name, required String email, required String password});
  Future<void> signIn({required String email, required String password});

  /// Signs in and checks the account is a tutor; throws not-a-tutor if not.
  Future<void> signInTutor({required String email, required String password});
  Future<void> signOut();
  Future<void> sendPasswordReset(String email);

  Future<void> acceptCurrentConsent();
  Future<void> updateName(String name);
  Future<void> sendPaymentNotice(String note);

  /// Deletes the account and its data (GDPR art. 17). [password] is needed
  /// when the sign-in is old.
  Future<void> deleteAccount({String? password});

  /// True for the demo: the tutor form asks only for a password.
  bool get needsEmail;

  // ----- tutor: students -----
  Stream<List<StudentProfile>> students();
  Future<void> setAccessUntil(String uid, DateTime? until);
  Future<void> setTutorNote(String uid, String note);

  /// Is this account a tutor? (for the Students page)
  Future<bool> isTutorAccount(String uid);
  Future<void> makeTutor(StudentProfile s);
  Future<void> removeTutor(String uid);

  static AuthService create(AppConfig config) =>
      config.usesFirebase ? FirebaseAuthService(config) : DemoAuthService(config);
}

// =====================================================================
// Firebase
// =====================================================================
class FirebaseAuthService extends AuthService {
  final AppConfig config;
  FirebaseAuthService(this.config);
  final _auth = FirebaseAuth.instance;
  final _db = FirebaseFirestore.instance;
  bool _tutor = false;
  StudentProfile? _profile;
  Object? _profileSub;

  @override
  bool get isSignedIn => _auth.currentUser != null;
  @override
  bool get isTutor => _tutor;
  @override
  String? get email => _auth.currentUser?.email;
  @override
  String? get uid => _auth.currentUser?.uid;
  @override
  StudentProfile? get profile => _profile;
  @override
  bool get needsEmail => true;

  DocumentReference<Map<String, dynamic>> _userDoc(String uid) => _db.doc('users/$uid');

  @override
  Future<void> init() async {
    await _refresh(_auth.currentUser);
    _auth.authStateChanges().listen((u) async {
      await _refresh(u);
      notifyListeners();
    });
  }

  Future<void> _refresh(User? u) async {
    (_profileSub as dynamic)?.cancel();
    _profileSub = null;
    if (u == null) {
      _tutor = false;
      _profile = null;
      return;
    }
    try {
      _tutor = (await _db.doc('tutors/${u.uid}').get()).exists;
      // The server rules read the trial length and the account requirement
      // from settings/app, so keep it in line with app_config.json.
      if (_tutor) {
        _db.doc('settings/app').set({
          'requireAccount': config.requireAccount,
          'freeTrialDays': config.freeTrialDays,
        }, SetOptions(merge: true)).ignore();
      }
    } catch (_) {
      _tutor = false;
    }
    try {
      final d = await _userDoc(u.uid).get();
      _profile = d.exists ? StudentProfile.fromMap(u.uid, d.data()!) : null;
    } catch (_) {
      _profile = null;
    }
    // Live updates, so access turns on the moment the tutor switches it.
    _profileSub = _userDoc(u.uid).snapshots().listen((d) {
      _profile = d.exists ? StudentProfile.fromMap(u.uid, d.data()!) : null;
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
  Future<void> signUp({required String name, required String email, required String password}) async {
    try {
      final cred = await _auth.createUserWithEmailAndPassword(email: email, password: password);
      await _userDoc(cred.user!.uid).set({
        'name': name,
        'email': cred.user!.email ?? email, // as Firebase stores it (the rules compare)
        'createdAt': FieldValue.serverTimestamp(),
        'consent': {'version': consentVersion, 'at': FieldValue.serverTimestamp(), 'terms': true, 'privacy': true, 'adult': true},
      });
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
    if (!_tutor) {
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
  Future<void> acceptCurrentConsent() => _userDoc(uid!).update({
        'consent': {'version': consentVersion, 'at': FieldValue.serverTimestamp(), 'terms': true, 'privacy': true, 'adult': true},
      });

  @override
  Future<void> updateName(String name) => _userDoc(uid!).update({'name': name});

  @override
  Future<void> sendPaymentNotice(String note) => _userDoc(uid!).update({
        'paymentNotice': {'at': FieldValue.serverTimestamp(), 'note': note},
      });

  @override
  Future<void> deleteAccount({String? password}) async {
    final u = _auth.currentUser;
    if (u == null) return;
    try {
      if (password != null && u.email != null) {
        await u.reauthenticateWithCredential(EmailAuthProvider.credential(email: u.email!, password: password));
      }
      await _userDoc(u.uid).delete();
      await u.delete();
      await _refresh(null);
      notifyListeners();
    } on FirebaseAuthException catch (e) {
      throw _map(e);
    }
  }

  @override
  Stream<List<StudentProfile>> students() => _db
      .collection('users')
      .orderBy('createdAt', descending: true)
      .snapshots()
      .map((s) => [for (final d in s.docs) StudentProfile.fromMap(d.id, d.data())]);

  @override
  Future<void> setAccessUntil(String uid, DateTime? until) =>
      _userDoc(uid).update({'accessUntil': until == null ? FieldValue.delete() : Timestamp.fromDate(until)});

  @override
  Future<void> setTutorNote(String uid, String note) => _userDoc(uid).update({'tutorNote': note});

  @override
  Future<bool> isTutorAccount(String uid) async => (await _db.doc('tutors/$uid').get()).exists;

  @override
  Future<void> makeTutor(StudentProfile s) =>
      _db.doc('tutors/${s.uid}').set({'name': s.name, 'email': s.email, 'addedAt': FieldValue.serverTimestamp()});

  @override
  Future<void> removeTutor(String uid) => _db.doc('tutors/$uid').delete();
}

// =====================================================================
// Demo mode: accounts stored on this device only
// =====================================================================
class DemoAuthService extends AuthService {
  final AppConfig config;
  DemoAuthService(this.config);

  static const _usersKey = 'demo_users_v1'; // {uid: {..profile.., password}}
  static const _currentKey = 'demo_current_uid';
  static const _tutorKey = 'demo_tutor_signed_in';

  Map<String, Map<String, dynamic>> _users = {};
  String? _uid;
  bool _tutor = false;

  @override
  bool get isSignedIn => _uid != null || _tutor;
  @override
  bool get isTutor => _tutor;
  @override
  String? get email => _tutor ? 'demo tutor' : (_uid == null ? null : _users[_uid]?['email'] as String?);
  @override
  String? get uid => _uid;
  @override
  StudentProfile? get profile => _uid == null || _users[_uid] == null ? null : StudentProfile.fromMap(_uid!, _users[_uid]!);
  @override
  bool get needsEmail => false;

  @override
  Future<void> init() async {
    final p = await SharedPreferences.getInstance();
    final raw = p.getString(_usersKey);
    if (raw != null) {
      _users = (jsonDecode(raw) as Map).map((k, v) => MapEntry(k as String, Map<String, dynamic>.from(v as Map)));
    }
    _uid = p.getString(_currentKey);
    if (_uid != null && !_users.containsKey(_uid)) _uid = null;
    _tutor = p.getBool(_tutorKey) ?? false;
  }

  Future<void> _save() async {
    final p = await SharedPreferences.getInstance();
    await p.setString(_usersKey, jsonEncode(_users));
    _uid == null ? await p.remove(_currentKey) : await p.setString(_currentKey, _uid!);
    await p.setBool(_tutorKey, _tutor);
    notifyListeners();
  }

  String? _uidByEmail(String email) {
    for (final e in _users.entries) {
      if ((e.value['email'] as String).toLowerCase() == email.toLowerCase()) return e.key;
    }
    return null;
  }

  @override
  Future<void> signUp({required String name, required String email, required String password}) async {
    if (!email.contains('@')) throw AuthFailure('invalid-email');
    if (password.length < 6) throw AuthFailure('weak-password');
    if (_uidByEmail(email) != null) throw AuthFailure('email-in-use');
    final id = 'demo-${DateTime.now().millisecondsSinceEpoch.toRadixString(36)}${Random().nextInt(1 << 30).toRadixString(36)}';
    _users[id] = {
      'name': name,
      'email': email,
      'password': password, // demo only: never do this with real accounts
      'createdAt': DateTime.now().toIso8601String(),
      'consent': {'version': consentVersion},
    };
    _uid = id;
    _tutor = false;
    await _save();
  }

  @override
  Future<void> signIn({required String email, required String password}) async {
    final id = _uidByEmail(email);
    if (id == null || _users[id]!['password'] != password) throw AuthFailure('wrong-password');
    _uid = id;
    _tutor = false;
    await _save();
  }

  @override
  Future<void> signInTutor({required String email, required String password}) async {
    if (password != config.demoTutorPassword) throw AuthFailure('wrong-password');
    _tutor = true;
    _uid = null;
    await _save();
  }

  @override
  Future<void> signOut() async {
    _uid = null;
    _tutor = false;
    await _save();
  }

  @override
  Future<void> sendPasswordReset(String email) async {}

  @override
  Future<void> acceptCurrentConsent() async {
    _users[_uid!]!['consent'] = {'version': consentVersion};
    await _save();
  }

  @override
  Future<void> updateName(String name) async {
    _users[_uid!]!['name'] = name;
    await _save();
  }

  @override
  Future<void> sendPaymentNotice(String note) async {
    _users[_uid!]!['paymentNotice'] = {'at': DateTime.now().toIso8601String(), 'note': note};
    await _save();
  }

  @override
  Future<void> deleteAccount({String? password}) async {
    _users.remove(_uid);
    _uid = null;
    await _save();
  }

  @override
  Stream<List<StudentProfile>> students() async* {
    List<StudentProfile> list() => [for (final e in _users.entries) StudentProfile.fromMap(e.key, e.value)]
      ..sort((a, b) => (b.createdAt ?? DateTime(0)).compareTo(a.createdAt ?? DateTime(0)));
    yield list();
    // Re-emit whenever something changes on this device.
    while (true) {
      await Future<void>.delayed(const Duration(milliseconds: 700));
      yield list();
    }
  }

  @override
  Future<void> setAccessUntil(String uid, DateTime? until) async {
    if (until == null) {
      _users[uid]?.remove('accessUntil');
    } else {
      _users[uid]?['accessUntil'] = until.toIso8601String();
    }
    await _save();
  }

  @override
  Future<void> setTutorNote(String uid, String note) async {
    _users[uid]?['tutorNote'] = note;
    await _save();
  }

  final Set<String> _demoTutors = {};

  @override
  Future<bool> isTutorAccount(String uid) async => _demoTutors.contains(uid);

  @override
  Future<void> makeTutor(StudentProfile s) async => _demoTutors.add(s.uid);

  @override
  Future<void> removeTutor(String uid) async => _demoTutors.remove(uid);
}
