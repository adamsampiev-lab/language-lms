// Entry point.
//
// 1. Reads assets/config/app_config.json (name, levels, colours, backend ...).
// 2. Starts Firebase if the config says "backend": "firebase".
// 3. Loads saved preferences and the account, then shows the app. The lesson
//    list arrives a moment later (ContentRepository.ready).

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:firebase_storage/firebase_storage.dart';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'app.dart';
import 'config/app_config.dart';
import 'data/auth_service.dart';
import 'data/content_repository.dart';
import 'data/doc_store.dart';
import 'data/firestore_content_repository.dart';
import 'data/live_service.dart';
import 'data/local_content_repository.dart';
import 'data/tutoring_service.dart';
import 'data/voice.dart';
import 'firebase_options.dart';
import 'state/app_state.dart';
import 'widgets/board.dart';
import 'widgets/broken_part.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  ErrorWidget.builder = (details) => BrokenPart(error: details.exception);

  // Config and saved preferences load together; Firebase starts as soon as
  // the config says so.
  final config = await AppConfig.load();
  final stateFuture = AppState.load(config);
  if (config.usesFirebase) {
    await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
    // Test builds (--dart-define=EMULATORS=true) use the local Firebase
    // emulators, never the real accounts and lessons.
    if (const bool.fromEnvironment('EMULATORS')) {
      FirebaseFirestore.instance.useFirestoreEmulator('localhost', 8080);
      await FirebaseAuth.instance.useAuthEmulator('localhost', 9099);
      await FirebaseStorage.instance.useStorageEmulator('localhost', 9199);
    }
  }

  final ContentRepository content =
      config.usesFirebase ? FirestoreContentRepository(config) : LocalContentRepository(config);
  final store = DocStore.create(config);
  final auth = AuthService.create(config, store);
  final results = await Future.wait<Object?>([stateFuture, content.init(), auth.init()]);
  final state = results[0] as AppState;
  state.setModeFor(tutor: auth.isTutor);
  final live = LiveService(store, auth, await SharedPreferences.getInstance());

  runApp(
    MultiProvider(
      providers: [
        Provider<AppConfig>.value(value: config),
        ChangeNotifierProvider<AppState>.value(value: state),
        ChangeNotifierProvider<ContentRepository>.value(value: content),
        ChangeNotifierProvider<AuthService>.value(value: auth),
        ChangeNotifierProvider<LiveService>.value(value: live),
        ChangeNotifierProvider<TutoringService>(create: (_) => TutoringService(store, auth, state), lazy: false),
        ChangeNotifierProvider<VoiceClips>(create: (_) => VoiceClips(config)),
        ChangeNotifierProvider<BoardController>(create: (_) => BoardController()),
      ],
      child: const LmsApp(),
    ),
  );
}
