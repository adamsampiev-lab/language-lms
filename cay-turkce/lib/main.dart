// Entry point.
//
// 1. Reads assets/config/app_config.json (name, levels, colours, backend ...).
// 2. Starts Firebase if the config says "backend": "firebase".
// 3. Loads saved preferences and the lesson list, then shows the app.

import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import 'app.dart';
import 'config/app_config.dart';
import 'data/auth_service.dart';
import 'data/content_repository.dart';
import 'data/firestore_content_repository.dart';
import 'data/live_service.dart';
import 'data/local_content_repository.dart';
import 'firebase_options.dart';
import 'state/app_state.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();

  // Config and saved preferences load together; Firebase starts as soon as
  // the config says so.
  final config = await AppConfig.load();
  final stateFuture = AppState.load(config);
  if (config.usesFirebase) {
    await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
  }

  final ContentRepository content =
      config.usesFirebase ? FirestoreContentRepository(config) : LocalContentRepository(config);
  final auth = AuthService.create(config);
  final results = await Future.wait<Object?>([stateFuture, content.init(), auth.init()]);
  final state = results[0] as AppState;

  runApp(
    MultiProvider(
      providers: [
        Provider<AppConfig>.value(value: config),
        ChangeNotifierProvider<AppState>.value(value: state),
        ChangeNotifierProvider<ContentRepository>.value(value: content),
        ChangeNotifierProvider<AuthService>.value(value: auth),
        ChangeNotifierProvider<LiveService>(create: (_) => LiveService.create(config)),
      ],
      child: const LmsApp(),
    ),
  );
}
