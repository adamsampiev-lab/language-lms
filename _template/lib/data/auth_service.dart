// Sign-in for the Tutor area.
//
// Demo mode: one password from app_config.json ("demoTutorPassword").
// Firebase mode: email + password (Firebase Authentication). A signed-in user
// counts as a tutor only if a document tutors/{uid} exists in Firestore. That
// document is created by hand in the Firebase console at hand-over, so nobody
// can make themselves a tutor from the app. The same check is in
// firestore.rules and storage.rules, so the server enforces it too.
//
// Student accounts (sign-up, free week, EFT access switch) come in a later step.

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../config/app_config.dart';

abstract class AuthService extends ChangeNotifier {
  bool get isTutor;
  String? get email;

  Future<void> init();

  /// Throws an [AuthFailure] with a user-friendly message on failure.
  Future<void> signInTutor({required String email, required String password});
  Future<void> signOut();

  /// True if the login form needs an email field (Firebase), false for demo.
  bool get needsEmail;

  static AuthService create(AppConfig config) =>
      config.usesFirebase ? FirebaseAuthService() : DemoAuthService(config);
}

class AuthFailure implements Exception {
  final String message;
  AuthFailure(this.message);
  @override
  String toString() => message;
}

class DemoAuthService extends AuthService {
  final AppConfig config;
  DemoAuthService(this.config);

  static const _key = 'demo_tutor_signed_in';
  bool _tutor = false;

  @override
  bool get isTutor => _tutor;
  @override
  String? get email => _tutor ? 'demo tutor' : null;
  @override
  bool get needsEmail => false;

  @override
  Future<void> init() async {
    _tutor = (await SharedPreferences.getInstance()).getBool(_key) ?? false;
  }

  @override
  Future<void> signInTutor({required String email, required String password}) async {
    if (password != config.demoTutorPassword) throw AuthFailure('wrong-password');
    _tutor = true;
    await (await SharedPreferences.getInstance()).setBool(_key, true);
    notifyListeners();
  }

  @override
  Future<void> signOut() async {
    _tutor = false;
    await (await SharedPreferences.getInstance()).remove(_key);
    notifyListeners();
  }
}

class FirebaseAuthService extends AuthService {
  final _auth = FirebaseAuth.instance;
  bool _tutor = false;

  @override
  bool get isTutor => _tutor;
  @override
  String? get email => _auth.currentUser?.email;
  @override
  bool get needsEmail => true;

  @override
  Future<void> init() async {
    _auth.authStateChanges().listen((user) async {
      _tutor = user != null && await _checkTutor(user.uid);
      notifyListeners();
    });
    final u = _auth.currentUser;
    _tutor = u != null && await _checkTutor(u.uid);
  }

  Future<bool> _checkTutor(String uid) async {
    try {
      return (await FirebaseFirestore.instance.doc('tutors/$uid').get()).exists;
    } catch (_) {
      return false;
    }
  }

  @override
  Future<void> signInTutor({required String email, required String password}) async {
    try {
      final cred = await _auth.signInWithEmailAndPassword(email: email, password: password);
      _tutor = await _checkTutor(cred.user!.uid);
      if (!_tutor) {
        await _auth.signOut();
        throw AuthFailure('not-a-tutor');
      }
      notifyListeners();
    } on FirebaseAuthException catch (e) {
      throw AuthFailure(e.code);
    }
  }

  @override
  Future<void> signOut() => _auth.signOut();
}
