// The app widget: theme, interface language and the list of pages (routes).
//
// Every page has its own web address, so the browser back button, bookmarks
// and links work on the web version:
//   /                          home
//   /level/A1                  units of a level
//   /unit/a1-u01               a unit and its lessons
//   /lesson/a1-u01-l01?s=3     a lesson, opened at section 3
//   /lesson/a1-u01-l01/words   "Memorize words" games
//   /sign-in, /sign-up         student accounts (?from= returns there)
//   /account                   the student's account page
//   /access                    how to pay (bank transfer) + "I've paid"
//   /privacy, /terms           legal texts; /consent asks to accept new ones
//   /enrol, /contact           become a student; contact the tutor
//   /join/K7M2QX               follow a live lesson
//   /invite/K7M2QX             a tutor's (or a group's) invitation
//   /tasks                     student: homework given and sent
//   /tutor                     Tutor area (sign-in required)
//   /tutor/students            students, groups, access and payments
//   /tutor/inbox               homework to check
//   /tutor/lesson/<id>         lesson editor
//   /tutor/unit/<id>           unit editor

import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import 'config/app_config.dart';
import 'data/auth_service.dart';
import 'data/live_service.dart';
import 'l10n/app_localizations.dart';
import 'screens/grammar_screen.dart';
import 'screens/practice_screen.dart';
import 'screens/account/access_screen.dart';
import 'screens/account/account_screen.dart';
import 'screens/account/auth_screen.dart';
import 'screens/account/legal_screens.dart';
import 'screens/contact_enrol.dart';
import 'screens/invite_screen.dart';
import 'screens/join_screen.dart';
import 'screens/home_screen.dart';
import 'screens/lesson_screen.dart';
import 'screens/level_screen.dart';
import 'screens/memorize_screen.dart';
import 'screens/tasks_screen.dart';
import 'screens/tutor/tutor_area.dart' deferred as tutor;
import 'screens/unit_screen.dart';
import 'state/app_state.dart';
import 'theme/app_theme.dart';
import 'utils/page_history.dart';
import 'widgets/board.dart';
import 'widgets/deferred_screen.dart';
import 'widgets/live_sync.dart';

class LmsApp extends StatefulWidget {
  const LmsApp({super.key});
  @override
  State<LmsApp> createState() => _LmsAppState();
}

/// Lets services show a message without a BuildContext.
final scaffoldMessengerKey = GlobalKey<ScaffoldMessengerState>();

class _LmsAppState extends State<LmsApp> {
  late final GoRouter _router = _buildRouter(context.read<AuthService>());
  late final LiveService _live = context.read<LiveService>();
  // Built once: building a theme is not free and it only depends on the config.
  late final ThemeData _light = AppTheme.build(context.read<AppConfig>(), Brightness.light);
  late final ThemeData _dark = AppTheme.build(context.read<AppConfig>(), Brightness.dark);
  late final AuthService _auth = context.read<AuthService>();
  late String _account;
  String? _lastFollowed;
  bool _wasInLesson = false;

  @override
  void initState() {
    super.initState();
    _account = _accountKey();
    _live.addListener(_followLive);
    _auth.addListener(_followAccount);
    _router.routerDelegate.addListener(_remember);
    _router.routerDelegate.addListener(_shareRoute);
    // A lesson picked up again after a page reload.
    WidgetsBinding.instance.addPostFrameCallback((_) => _followLive());
  }

  @override
  void dispose() {
    _live.removeListener(_followLive);
    _auth.removeListener(_followAccount);
    _router.routerDelegate.removeListener(_remember);
    _router.routerDelegate.removeListener(_shareRoute);
    super.dispose();
  }

  void _remember() => pageHistory.opened(_router.routerDelegate.currentConfiguration.uri);

  bool get _withTutor => _auth.isTutor || (_auth.profile?.tutorUid ?? '').isNotEmpty;
  String _accountKey() => '${_auth.uid} $_withTutor';

  /// Signing in, out, or getting a tutor sets the study mode.
  void _followAccount() {
    final now = _accountKey();
    if (now == _account) return;
    _account = now;
    if (!_auth.isSignedIn) pageHistory.clear();
    if (!_live.inLesson) context.read<AppState>().setModeFor(withTutor: _withTutor);
  }

  /// Teaching live: the page the tutor opens is opened for the students too.
  /// The tutor's own pages (editor, students, account) are not shared.
  void _shareRoute() {
    if (_live.hosting == null) return;
    final uri = _router.routerDelegate.currentConfiguration.uri;
    const shared = {'', 'level', 'unit', 'lesson', 'grammar', 'practice', 'practice-level'};
    if (shared.contains(uri.pathSegments.firstOrNull ?? '')) _live.moveTo(uri.toString());
  }

  /// A student following a live lesson jumps to whatever the tutor shows.
  void _followLive() {
    if (!mounted) return;
    if (_live.inLesson != _wasInLesson) {
      _wasInLesson = _live.inLesson;
      final state = context.read<AppState>();
      _wasInLesson ? state.setMode(StudyMode.live) : state.setModeFor(withTutor: _withTutor);
    }
    final f = _live.following;
    if (_live.endedNotice) {
      _live.endedNotice = false;
      _lastFollowed = null;
      final ctx = scaffoldMessengerKey.currentContext;
      if (ctx != null) {
        scaffoldMessengerKey.currentState?.showSnackBar(SnackBar(content: Text(AppLocalizations.of(ctx).liveEnded)));
      }
    }
    if (f == null) {
      _lastFollowed = null;
      return;
    }
    if (f.route == _lastFollowed || !f.route.startsWith('/')) return;
    _lastFollowed = f.route;
    _router.go(f.route);
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    // Only these two settings rebuild the app shell, not every AppState change
    // (such as ticking a section as done).
    final themeMode = context.select<AppState, ThemeMode>((s) => s.themeMode);
    final uiLang = context.select<AppState, String>((s) => s.uiLang);
    return MaterialApp.router(
      title: cfg.appName,
      debugShowCheckedModeBanner: false,
      scaffoldMessengerKey: scaffoldMessengerKey,
      theme: _light,
      darkTheme: _dark,
      themeMode: themeMode,
      locale: Locale(uiLang),
      supportedLocales: cfg.locales,
      localizationsDelegates: const [
        AppLocalizations.delegate,
        GlobalMaterialLocalizations.delegate,
        GlobalWidgetsLocalizations.delegate,
        GlobalCupertinoLocalizations.delegate,
      ],
      routerConfig: _router,
      builder: (_, child) => BoardLayer(child: child!),
    );
  }
}

GoRouter _buildRouter(AuthService auth) {
  return GoRouter(
    refreshListenable: auth,
    redirect: (context, st) {
      final path = st.uri.path;
      final here = Uri.encodeComponent(st.uri.toString());
      // Tutor pages need a tutor sign-in.
      if (path.startsWith('/tutor') && path != '/tutor/login' && !auth.isTutor) {
        return '/tutor/login';
      }
      if (path == '/tutor/login' && auth.isTutor) return '/tutor';
      // The account page needs a sign-in; sign-in pages don't once signed in.
      if ((path == '/account' || path == '/tasks') && !auth.isSignedIn) return '/sign-in?from=$path';
      if ((path == '/sign-in' || path == '/sign-up') && auth.isSignedIn && (auth.isTutor || auth.profile != null)) {
        final from = st.uri.queryParameters['from'];
        return (from != null && from.startsWith('/') && !from.startsWith('//')) ? from : '/';
      }
      // Students who accepted older terms are asked to accept the new ones.
      final p = auth.profile;
      if (auth.isSignedIn && !auth.isTutor && p != null && !p.consentCurrent &&
          !const {'/consent', '/privacy', '/terms'}.contains(path)) {
        return '/consent?from=$here';
      }
      return null;
    },
    routes: [
      GoRoute(path: '/', builder: (_, _) => const HomeScreen()),
      GoRoute(path: '/grammar', builder: (_, s) => GrammarScreen(level: s.uri.queryParameters['level'])),
      GoRoute(path: '/grammar/:id', builder: (_, s) => GrammarTopicScreen(topicId: s.pathParameters['id']!)),
      GoRoute(
        path: '/practice/:lesson/:section',
        builder: (_, s) => LiveBlock(
          id: s.uri.path,
          child: PracticeScreen.topic(
              lessonId: s.pathParameters['lesson']!,
              sectionIndex: int.tryParse(s.pathParameters['section']!) ?? 0,
              back: s.uri.queryParameters['back']),
        ),
      ),
      GoRoute(path: '/practice-level/:level', builder: (_, s) => LiveBlock(id: s.uri.path, child: PracticeScreen.level(level: s.pathParameters['level']!))),
      GoRoute(path: '/level/:id', builder: (_, s) => LevelScreen(levelId: s.pathParameters['id']!)),
      GoRoute(path: '/unit/:id', builder: (_, s) => UnitScreen(unitId: s.pathParameters['id']!)),
      GoRoute(
        path: '/lesson/:id',
        builder: (_, s) => LessonScreen(
          lessonId: s.pathParameters['id']!,
          sectionIndex: int.tryParse(s.uri.queryParameters['s'] ?? '') ?? 0,
        ),
        routes: [
          GoRoute(path: 'words', builder: (_, s) => LiveBlock(id: 'words/${s.pathParameters['id']}', child: MemorizeScreen(lessonId: s.pathParameters['id']!))),
        ],
      ),
      GoRoute(path: '/sign-in', builder: (_, s) => AuthScreen(signUp: false, from: s.uri.queryParameters['from'])),
      GoRoute(path: '/sign-up', builder: (_, s) => AuthScreen(signUp: true, from: s.uri.queryParameters['from'])),
      GoRoute(path: '/account', builder: (_, _) => const AccountScreen()),
      GoRoute(path: '/access', builder: (_, _) => const AccessScreen()),
      GoRoute(path: '/privacy', builder: (_, _) => const LegalScreen(which: 'privacy')),
      GoRoute(path: '/terms', builder: (_, _) => const LegalScreen(which: 'terms')),
      GoRoute(path: '/consent', builder: (_, s) => ConsentScreen(from: s.uri.queryParameters['from'])),
      GoRoute(path: '/enrol', builder: (_, _) => const EnrolScreen()),
      GoRoute(path: '/contact', builder: (_, _) => const ContactScreen()),
      GoRoute(path: '/join/:code', builder: (_, s) => JoinScreen(code: s.pathParameters['code']!)),
      GoRoute(path: '/invite/:code', builder: (_, s) => InviteScreen(key: ValueKey(s.uri.path), code: s.pathParameters['code']!)),
      GoRoute(path: '/tasks', builder: (_, _) => const TasksScreen()),
      GoRoute(path: '/tutor/inbox', builder: (_, _) => DeferredScreen(load: tutor.loadLibrary, builder: () => tutor.InboxScreen())),
      GoRoute(path: '/tutor/login', builder: (_, _) => DeferredScreen(load: tutor.loadLibrary, builder: () => tutor.TutorLoginScreen())),
      GoRoute(path: '/tutor/students', builder: (_, s) => DeferredScreen(load: tutor.loadLibrary, builder: () => tutor.StudentsScreen(tab: s.uri.queryParameters['tab']))),
      GoRoute(path: '/tutor', builder: (_, _) => DeferredScreen(load: tutor.loadLibrary, builder: () => tutor.TutorHomeScreen())),
      GoRoute(
        path: '/tutor/lesson/:id',
        builder: (_, s) => DeferredScreen(
          load: tutor.loadLibrary,
          builder: () => tutor.LessonEditorScreen(
            lessonId: s.pathParameters['id']!,
            newInUnit: s.uri.queryParameters['unit'],
          ),
        ),
      ),
      GoRoute(
        path: '/tutor/unit/:id',
        builder: (_, s) => DeferredScreen(
          load: tutor.loadLibrary,
          builder: () => tutor.UnitEditorScreen(unitId: s.pathParameters['id']!, level: s.uri.queryParameters['level']),
        ),
      ),
    ],
  );
}
