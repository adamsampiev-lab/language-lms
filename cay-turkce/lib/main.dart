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

  final config = await AppConfig.load();
  if (config.usesFirebase) {
    await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
  }

  final ContentRepository content =
      config.usesFirebase ? FirestoreContentRepository(config) : LocalContentRepository(config);
  final auth = AuthService.create(config);
  final state = await AppState.load(config);
  await Future.wait([content.init(), auth.init()]);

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
