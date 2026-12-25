// Home: welcome hero, "continue" button, level cards and class links.

import 'dart:math';

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';

import '../config/app_config.dart';
import '../data/auth_service.dart';
import '../data/content_repository.dart';
import '../data/live_service.dart';
import '../data/tutoring_service.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../widgets/app_shell.dart';
import '../widgets/board.dart';
import '../widgets/brand_mark.dart';
import '../widgets/common.dart';
import '../widgets/live_start.dart';
import 'grammar_screen.dart';
import 'contact_enrol.dart';
import 'join_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});
  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  // When the app opens, the welcome part is drawn first and everything under
  // it one frame later: on a slow phone the page appears sooner.
  static bool _all = false;

  @override
  void initState() {
    super.initState();
    if (!_all) {
      WidgetsBinding.instance.addPostFrameCallback((_) {
        _all = true;
        if (mounted) setState(() {});
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final repo = context.watch<ContentRepository>();
    final state = context.watch<AppState>();
    final auth = context.watch<AuthService>();
    final l = AppLocalizations.of(context);
    final lang = state.uiLang;

    final firstLevelWithUnits =
        cfg.levels.where((lv) => !repo.ready || repo.unitsOfLevel(lv.id).isNotEmpty).firstOrNull;

    return AppShell(
      child: PageBody(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            _Hero(firstLevel: firstLevelWithUnits),
            if (_all) ...[
              const _MyWork(),
              if ((auth.isTutor || (auth.profile?.tutorUid ?? '').isNotEmpty) && cfg.classLinks.values.any((v) => v.isNotEmpty)) ...[
                const SizedBox(height: 20),
                Wrap(spacing: 10, runSpacing: 10, children: [
                  for (final e in cfg.classLinks.entries)
                    if (e.value.isNotEmpty)
                      OutlinedButton.icon(
                        icon: const Icon(Icons.videocam_outlined, size: 18),
                        label: Text('${l.joinClass} · ${_toolName(e.key)}'),
                        onPressed: () => launchUrl(Uri.parse(e.value)),
                      ),
                ]),
              ],
              if (cfg.liveClassMode && context.watch<LiveService>().following == null && !auth.isTutor &&
                  (auth.isSignedIn || !cfg.requireAccount)) ...[
                const SizedBox(height: 20),
                const JoinCodeBox(),
              ],
              const SizedBox(height: 36),
              Row(children: [
                Expanded(child: Text(l.chooseLevel, style: Theme.of(context).textTheme.headlineSmall)),
                Text(tx(cfg.levelSystemName, lang), style: TextStyle(color: context.c.muted, fontSize: 13)),
              ]),
              const SizedBox(height: 14),
              LayoutBuilder(builder: (context, box) {
                // 5 cards in a row on desktop, 3 on tablets, 2 on phones.
                final cols = box.maxWidth >= 1000 ? 5 : box.maxWidth >= 640 ? 3 : 2;
                const gap = 14.0;
                final w = (box.maxWidth - gap * (cols - 1)) / cols;
                return Wrap(
                  spacing: gap,
                  runSpacing: gap,
                  children: [
                    for (final lv in cfg.levels)
                      SizedBox(width: w, child: _LevelCard(level: lv, units: repo.ready ? repo.unitsOfLevel(lv.id) : null)),
                  ],
                );
              }),
              const SizedBox(height: 20),
              const _GrammarCard(),
              const SizedBox(height: 14),
              const _BoardCard(),
              const SizedBox(height: 48),
              const ContactSection(),
              const SizedBox(height: 40),
              const SiteFooter(),
            ],
          ],
        ),
      ),
    );
  }

  static String _toolName(String key) => switch (key) {
        'zoom' => 'Zoom',
        'meet' => 'Google Meet',
        _ => key,
      };
}

class _Hero extends StatelessWidget {
  final LevelDef? firstLevel;
  const _Hero({required this.firstLevel});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final state = context.watch<AppState>();
    final repo = context.read<ContentRepository>();
    final l = AppLocalizations.of(context);
    final lang = state.uiLang;
    final wide = !Breakpoints.isPhone(context);

    final text = Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Eyebrow(tx(cfg.heroEyebrow, lang)),
        const SizedBox(height: 10),
        Text(tx(cfg.heroHeadline, lang),
            style: (wide ? Theme.of(context).textTheme.displaySmall : Theme.of(context).textTheme.headlineMedium)
                ?.copyWith(height: 1.1)),
        const SizedBox(height: 14),
        Text(tx(cfg.heroBody, lang), style: TextStyle(color: context.c.muted, fontSize: 16, height: 1.5)),
        const SizedBox(height: 22),
        Wrap(spacing: 10, runSpacing: 10, children: [
          CachedFuture<Lesson?>(
            keyValue: '${state.lastLessonId}#${repo.revision}',
            create: () => _continueLesson(repo, state),
            builder: (context, snap) {
              final lesson = snap.data;
              if (lesson == null) {
                return FilledButton(
                  onPressed: firstLevel == null ? null : () => context.go('/level/${firstLevel!.id}'),
                  child: Text(l.startLearning),
                );
              }
              return FilledButton(
                onPressed: () => context.go('/lesson/${lesson.id}'),
                child: Text(l.continueLesson('${l.lessonN(lesson.number)} · ${tx(lesson.title, cfg.targetLanguageCode)}'),
                    overflow: TextOverflow.ellipsis),
              );
            },
          ),
          if (!context.watch<AuthService>().isSignedIn)
            OutlinedButton.icon(
              icon: const Icon(Icons.school_outlined, size: 18),
              onPressed: () => context.go('/enrol'),
              label: Text(l.becomeStudent),
            )
          else if (firstLevel != null)
            OutlinedButton(
              onPressed: () => context.go('/level/${firstLevel!.id}'),
              child: Text(l.browseLevel(firstLevel!.id)),
            ),
        ]),
      ],
    );

    final image = _heroImage(cfg);
    if (image != null) return _PhotoHero(image: image, text: text, wide: wide);

    return Panel(
      padding: EdgeInsets.zero,
      child: wide
          ? IntrinsicHeight(
              child: Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                Expanded(flex: 6, child: Padding(padding: const EdgeInsets.fromLTRB(32, 40, 16, 36), child: text)),
                Expanded(flex: 4, child: _AngledBlock()),
              ]),
            )
          : Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              SizedBox(height: 120, child: _AngledBlock()),
              Padding(padding: const EdgeInsets.all(20), child: text),
            ]),
    );
  }

  /// The configured photo. In demo mode "?hero=assets/hero/x.jpg" in the
  /// address tries another one without rebuilding (used for mock-ups).
  static (String, String, String)? _heroImage(AppConfig cfg) {
    final q = cfg.usesFirebase ? null : Uri.base.queryParameters['hero'];
    if (q != null) return q == 'none' ? null : (q, '', '');
    if (cfg.heroImage.isEmpty) return null;
    return (cfg.heroImage, cfg.heroImageCredit, cfg.heroImageCreditUrl);
  }

  /// The last lesson opened, or else the first lesson of the first unit.
  static Future<Lesson?> _continueLesson(ContentRepository repo, AppState state) async {
    final last = state.lastLessonId;
    if (last != null) {
      final l = await repo.lesson(last);
      if (l != null && l.published) return l;
    }
    if (repo.units.isEmpty) return null;
    final lessons = await repo.lessonsOfUnit(repo.units.first.id);
    return lessons.firstOrNull;
  }
}

/// Home hero with a photo behind it. A soft scrim in the page colour sits
/// under the text (left on wide screens, bottom on phones and tablets), so the Lale
/// colours stay readable in light and dark mode. The photo credit, which
/// Creative Commons licences require, sits in the corner.
class _PhotoHero extends StatelessWidget {
  final (String, String, String) image; // asset, credit, credit link
  final Widget text;
  final bool wide;
  /// Widest text beside the photo, and the card width that has room for both.
  static const _textWidth = 560.0, _besideFrom = 860.0;

  const _PhotoHero({required this.image, required this.text, required this.wide});

  @override
  Widget build(BuildContext context) {
    final c = context.c;
    final (asset, credit, creditUrl) = image;
    final creditTag = credit.isEmpty
        ? null
        : PositionedDirectional(
            end: 10,
            bottom: 6,
            child: InkWell(
              onTap: creditUrl.isEmpty ? null : () => launchUrl(Uri.parse(creditUrl)),
              child: Container(
                padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
                decoration: BoxDecoration(color: Colors.black.withValues(alpha: 0.45), borderRadius: BorderRadius.circular(4)),
                child: Text(credit, style: const TextStyle(color: Colors.white, fontSize: 10.5)),
              ),
            ),
          );
    final frame = BoxDecoration(color: c.surface, border: Border.all(color: c.line), borderRadius: BorderRadius.circular(16));

    return LayoutBuilder(builder: (context, box) {
      // Phone and tablet: the photo on top, fading into the card, text below.
      if (box.maxWidth < _besideFrom) {
        return ClipRRect(
          borderRadius: BorderRadius.circular(16),
          child: DecoratedBox(
            decoration: frame,
            child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              SizedBox(
                height: wide ? 260 : 210,
                child: Stack(fit: StackFit.expand, children: [
                  Image.asset(asset, fit: BoxFit.cover),
                  DecoratedBox(
                    decoration: BoxDecoration(
                      gradient: LinearGradient(
                        begin: Alignment.topCenter,
                        end: Alignment.bottomCenter,
                        colors: [c.surface.withValues(alpha: 0.0), c.surface],
                        stops: const [0.6, 1.0],
                      ),
                    ),
                  ),
                  ?creditTag,
                ]),
              ),
              Padding(padding: wide ? const EdgeInsets.fromLTRB(36, 8, 36, 36) : const EdgeInsets.fromLTRB(20, 6, 20, 24), child: text),
            ]),
          ),
        );
      }

      // Wide: the photo fills the card. The scrim in the card colour is solid
      // under the whole text and fades out beside it.
      final scrim = LinearGradient(
        begin: AlignmentDirectional.centerStart,
        end: AlignmentDirectional.centerEnd,
        colors: [c.surface, c.surface.withValues(alpha: 0.94), c.surface.withValues(alpha: 0.0)],
        stops: [0.0, _textWidth / box.maxWidth, min(1, (_textWidth + 300) / box.maxWidth)],
      );
      return ClipRRect(
        borderRadius: BorderRadius.circular(16),
        child: DecoratedBox(
          decoration: frame.copyWith(
            image: DecorationImage(image: AssetImage(asset), fit: BoxFit.cover, alignment: Alignment.centerRight),
          ),
          child: Stack(children: [
            Positioned.fill(child: DecoratedBox(decoration: BoxDecoration(gradient: scrim))),
            ConstrainedBox(
              constraints: const BoxConstraints(minHeight: 400),
              child: Row(children: [
                Flexible(
                  child: ConstrainedBox(
                    constraints: const BoxConstraints(maxWidth: _textWidth),
                    child: Padding(padding: const EdgeInsets.fromLTRB(36, 48, 24, 48), child: text),
                  ),
                ),
              ]),
            ),
            ?creditTag,
          ]),
        ),
      );
    });
  }
}

/// The dark angled block from the brand design, with the logo art on it.
class _AngledBlock extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    final rtl = Directionality.of(context) == TextDirection.rtl;
    return ClipPath(
      clipper: _AngleClipper(rtl: rtl),
      child: Container(
        color: context.c.heroBlock,
        alignment: Alignment.center,
        padding: const EdgeInsets.only(left: 40),
        child: const BrandHeroArt(size: 120),
      ),
    );
  }
}

class _AngleClipper extends CustomClipper<Path> {
  final bool rtl;
  _AngleClipper({required this.rtl});

  @override
  Path getClip(Size s) {
    final cut = s.width * 0.32;
    final p = rtl
        ? (Path()
          ..moveTo(0, 0)
          ..lineTo(s.width - cut, 0)
          ..lineTo(s.width, s.height)
          ..lineTo(0, s.height))
        : (Path()
          ..moveTo(cut, 0)
          ..lineTo(s.width, 0)
          ..lineTo(s.width, s.height)
          ..lineTo(0, s.height));
    return p..close();
  }

  @override
  bool shouldReclip(_AngleClipper old) => old.rtl != rtl;
}

/// What waits for the signed-in person: the tutor starts a lesson, checks
/// homework and (the admin) answers requests; the student sees their tasks.
class _MyWork extends StatelessWidget {
  const _MyWork();

  @override
  Widget build(BuildContext context) {
    final auth = context.watch<AuthService>();
    final t = context.watch<TutoringService>();
    final cfg = context.read<AppConfig>();
    final l = AppLocalizations.of(context);
    final hasTutor = auth.profile?.tutorUid.isNotEmpty ?? false;
    if (!auth.isTutor && !hasTutor && t.submissions.isEmpty) return const SizedBox.shrink();

    final cards = auth.isTutor
        ? [
            _WorkCard(Icons.inbox_outlined, l.inbox, l.inboxSub, t.submissions.length, '/tutor/inbox'),
            _WorkCard(
              Icons.people_outline,
              l.students,
              t.tutorRequests > 0 ? l.requestsWaiting(t.tutorRequests) : l.studentsSub,
              t.tutorRequests,
              t.tutorRequests > 0 ? '/tutor/students?tab=requests' : '/tutor/students',
            ),
          ]
        : [_WorkCard(Icons.assignment_outlined, l.myTasks, l.myTasksSub, t.openWork, '/tasks')];

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      const SizedBox(height: 20),
      if (auth.isTutor && cfg.liveClassMode && !context.watch<LiveService>().inLesson) ...[
        const LiveStartPanel(),
        const SizedBox(height: 14),
      ],
      LayoutBuilder(builder: (context, box) {
        final cols = box.maxWidth >= 640 ? cards.length : 1;
        final w = (box.maxWidth - 14 * (cols - 1)) / cols;
        return Wrap(spacing: 14, runSpacing: 14, children: [for (final x in cards) SizedBox(width: w, child: x)]);
      }),
    ]);
  }
}

class _WorkCard extends StatelessWidget {
  final IconData icon;
  final String title, sub, path;
  final int count;
  const _WorkCard(this.icon, this.title, this.sub, this.count, this.path);

  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return Panel(
      borderColor: count > 0 ? c.accent : null,
      onTap: () => context.go(path),
      padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
      child: Row(children: [
        Icon(icon, color: c.accent, size: 28),
        const SizedBox(width: 14),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(title, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w700)),
            Text(sub, style: TextStyle(color: c.muted, fontSize: 13)),
          ]),
        ),
        CountBadge(count),
        const SizedBox(width: 8),
        Icon(Icons.arrow_forward, size: 18, color: c.muted),
      ]),
    );
  }
}

/// Opens an empty whiteboard that belongs to no lesson.
class _BoardCard extends StatelessWidget {
  const _BoardCard();

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    return Panel(
      onTap: () => context.read<BoardController>().open('free', l.boardFree),
      padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
      child: Row(children: [
        Container(
          width: 48,
          height: 48,
          decoration: BoxDecoration(color: c.accentSoft, borderRadius: BorderRadius.circular(12)),
          child: Icon(Icons.draw_outlined, color: c.accent, size: 28),
        ),
        const SizedBox(width: 16),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(l.board, style: Theme.of(context).textTheme.titleLarge?.copyWith(fontWeight: FontWeight.w800)),
            const SizedBox(height: 2),
            Text(l.boardSub, style: TextStyle(color: c.muted)),
          ]),
        ),
        Icon(Icons.arrow_forward, color: c.accent),
      ]),
    );
  }
}

/// Home entry to the Grammar tab: every grammar topic, every level.
class _GrammarCard extends StatelessWidget {
  const _GrammarCard();

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    final c = context.c;
    final repo = context.watch<ContentRepository>();
    final levels = [for (final lv in cfg.levels) if (!repo.ready || repo.unitsOfLevel(lv.id).isNotEmpty) lv.id];
    return Panel(
      borderColor: c.accent,
      onTap: () => context.go('/grammar'),
      padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
      child: Row(children: [
        Container(
          width: 48,
          height: 48,
          decoration: BoxDecoration(color: c.accent, borderRadius: BorderRadius.circular(12)),
          child: Icon(Icons.menu_book_rounded, color: c.onAccent, size: 28),
        ),
        const SizedBox(width: 16),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(l.grammarTab, style: Theme.of(context).textTheme.titleLarge?.copyWith(fontWeight: FontWeight.w800)),
            const SizedBox(height: 2),
            Text(l.grammarTabSubtitle, style: TextStyle(color: c.muted)),
            if (levels.isNotEmpty) ...[
              const SizedBox(height: 8),
              Wrap(spacing: 6, runSpacing: 6, children: [for (final id in levels) LevelBadge(id)]),
            ],
          ]),
        ),
        Icon(Icons.arrow_forward, color: c.accent),
      ]),
    );
  }
}

class _LevelCard extends StatelessWidget {
  final LevelDef level;
  final List<Unit>? units; // null while they load
  const _LevelCard({required this.level, required this.units});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final count = units?.length;
    final ready = count != 0;
    final c = context.c;
    return Panel(
      color: ready ? c.surface : c.surface2,
      borderColor: ready ? c.accent : c.line,
      onTap: ready ? () => context.go('/level/${level.id}') : null,
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(level.id,
            style: Theme.of(context).textTheme.headlineSmall?.copyWith(color: ready ? c.ink : c.muted)),
        const SizedBox(height: 2),
        Text(tx(level.name, lang), style: TextStyle(color: ready ? c.ink : c.muted)),
        const SizedBox(height: 18),
        Text(count == null ? '…' : ready ? '${l.unitsReady(count)} →' : l.comingSoon,
            style: TextStyle(
                fontSize: 13, fontWeight: FontWeight.w600, color: ready ? c.accent : c.muted)),
      ]),
    );
  }
}
