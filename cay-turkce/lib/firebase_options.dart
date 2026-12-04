// Firebase keys for Çay & Türkçe (project "cay-turkce").
//
// These web keys are not secret: they only say which project the app talks
// to. What users may read or change is decided by firestore.rules and
// storage.rules on the server.
//
// Android / iOS apps are not registered yet. When they are, run
//   dart pub global activate flutterfire_cli
//   flutterfire configure --project=cay-turkce
// which rewrites this file with all platforms.

import 'package:firebase_core/firebase_core.dart' show FirebaseOptions;
import 'package:flutter/foundation.dart' show kIsWeb;

class DefaultFirebaseOptions {
  static FirebaseOptions get currentPlatform {
    if (kIsWeb) return web;
    throw UnsupportedError(
      'Firebase is only set up for the web version so far. Run '
      '`flutterfire configure --project=cay-turkce` to add Android / iOS.',
    );
  }

  static const FirebaseOptions web = FirebaseOptions(
    apiKey: 'AIzaSyA4ybUZbP5pP3xcIcK0b2f8IJ0hxMVGrFw',
    appId: '1:707785422037:web:8ce0ace1ae8df78d769e5c',
    messagingSenderId: '707785422037',
    projectId: 'cay-turkce',
    authDomain: 'cay-turkce.firebaseapp.com',
    storageBucket: 'cay-turkce.firebasestorage.app',
  );
}
