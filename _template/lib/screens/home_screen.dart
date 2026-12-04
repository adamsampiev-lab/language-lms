// Home: welcome hero, "continue" button, level cards and class links.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';

import '../config/app_config.dart';
import '../data/auth_service.dart';
import '../data/content_repository.dart';
import '../data/live_service.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../widgets/app_shell.dart';
import '../widgets/brand_mark.dart';
import '../widgets/common.dart';
import 'join_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final repo = context.watch<ContentRepository>();
    final state = context.watch<AppState>();
    final l = AppLocalizations.of(context);
    final lang = state.uiLang;

    final firstLevelWithUnits =
        cfg.levels.where((lv) => repo.unitsOfLevel(lv.id).isNotEmpty).firstOrNull;

    return AppShell(
      child: PageBody(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            _Hero(firstLevel: firstLevelWithUnits),
            if (state.isLive && cfg.classLinks.values.any((v) => v.isNotEmpty)) ...[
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
            if (state.isLive && cfg.liveClassMode && context.watch<LiveService>().following == null &&
                !context.watch<AuthService>().isTutor) ...[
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
                    SizedBox(width: w, child: _LevelCard(level: lv, units: repo.unitsOfLevel(lv.id))),
                ],
              );
            }),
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
          FutureBuilder<Lesson?>(
            future: _continueLesson(repo, state),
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
          if (firstLevel != null)
            OutlinedButton(
              onPressed: () => context.go('/level/${firstLevel!.id}'),
              child: Text(l.browseLevel(firstLevel!.id)),
            ),
        ]),
      ],
    );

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

class _LevelCard extends StatelessWidget {
  final LevelDef level;
  final List<Unit> units;
  const _LevelCard({required this.level, required this.units});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final lang = context.watch<AppState>().uiLang;
    final ready = units.isNotEmpty;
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
        Text(ready ? '${l.unitsReady(units.length)} →' : l.comingSoon,
            style: TextStyle(
                fontSize: 13, fontWeight: FontWeight.w600, color: ready ? c.accent : c.muted)),
      ]),
    );
  }
}
