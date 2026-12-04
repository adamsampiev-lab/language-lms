// The app widget: theme, interface language and the list of pages (routes).
//
// Every page has its own web address, so the browser back button, bookmarks
// and links work on the web version:
//   /                          home
//   /level/A1                  units of a level
//   /unit/a1-u01               a unit and its lessons
//   /lesson/a1-u01-l01?s=3     a lesson, opened at section 3
//   /lesson/a1-u01-l01/words   "Memorize words" games
//   /tutor                     Tutor area (sign-in required)
//   /tutor/lesson/<id>         lesson editor
//   /tutor/unit/<id>           unit editor

import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import 'config/app_config.dart';
import 'data/auth_service.dart';
import 'l10n/app_localizations.dart';
import 'screens/home_screen.dart';
import 'screens/lesson_screen.dart';
import 'screens/level_screen.dart';
import 'screens/memorize_screen.dart';
import 'screens/tutor/lesson_editor_screen.dart';
import 'screens/tutor/tutor_home_screen.dart';
import 'screens/tutor/tutor_login_screen.dart';
import 'screens/tutor/unit_editor_screen.dart';
import 'screens/unit_screen.dart';
import 'state/app_state.dart';
import 'theme/app_theme.dart';

class LmsApp extends StatefulWidget {
  const LmsApp({super.key});
  @override
  State<LmsApp> createState() => _LmsAppState();
}

class _LmsAppState extends State<LmsApp> {
  late final GoRouter _router = _buildRouter(context.read<AuthService>());

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final state = context.watch<AppState>();
    return MaterialApp.router(
      title: cfg.appName,
      debugShowCheckedModeBanner: false,
      theme: AppTheme.build(cfg, Brightness.light),
      darkTheme: AppTheme.build(cfg, Brightness.dark),
      themeMode: state.themeMode,
      locale: state.locale,
      supportedLocales: cfg.locales,
      localizationsDelegates: const [
        AppLocalizations.delegate,
        GlobalMaterialLocalizations.delegate,
        GlobalWidgetsLocalizations.delegate,
        GlobalCupertinoLocalizations.delegate,
      ],
      routerConfig: _router,
    );
  }
}

GoRouter _buildRouter(AuthService auth) {
  return GoRouter(
    refreshListenable: auth,
    // Tutor pages need a tutor sign-in; everything else is open.
    redirect: (context, st) {
      final path = st.uri.path;
      if (path.startsWith('/tutor') && path != '/tutor/login' && !auth.isTutor) {
        return '/tutor/login';
      }
      if (path == '/tutor/login' && auth.isTutor) return '/tutor';
      return null;
    },
    routes: [
      GoRoute(path: '/', builder: (_, _) => const HomeScreen()),
      GoRoute(path: '/level/:id', builder: (_, s) => LevelScreen(levelId: s.pathParameters['id']!)),
      GoRoute(path: '/unit/:id', builder: (_, s) => UnitScreen(unitId: s.pathParameters['id']!)),
      GoRoute(
        path: '/lesson/:id',
        builder: (_, s) => LessonScreen(
          lessonId: s.pathParameters['id']!,
          sectionIndex: int.tryParse(s.uri.queryParameters['s'] ?? '') ?? 0,
        ),
        routes: [
          GoRoute(path: 'words', builder: (_, s) => MemorizeScreen(lessonId: s.pathParameters['id']!)),
        ],
      ),
      GoRoute(path: '/tutor/login', builder: (_, _) => const TutorLoginScreen()),
      GoRoute(path: '/tutor', builder: (_, _) => const TutorHomeScreen()),
      GoRoute(
        path: '/tutor/lesson/:id',
        builder: (_, s) => LessonEditorScreen(
          lessonId: s.pathParameters['id']!,
          newInUnit: s.uri.queryParameters['unit'],
        ),
      ),
      GoRoute(
        path: '/tutor/unit/:id',
        builder: (_, s) => UnitEditorScreen(unitId: s.pathParameters['id']!, level: s.uri.queryParameters['level']),
      ),
    ],
  );
}
