// A unit: title, goals ("I can ..."), its lessons and the cast.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../data/content_repository.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../widgets/app_shell.dart';
import '../widgets/common.dart';
import '../widgets/offline_notice.dart';

class UnitScreen extends StatelessWidget {
  final String unitId;
  const UnitScreen({super.key, required this.unitId});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final repo = context.watch<ContentRepository>();
    final state = context.watch<AppState>();
    final l = AppLocalizations.of(context);
    final lang = state.uiLang;
    final target = cfg.targetLanguageCode;
    final unit = repo.unitById(unitId);

    if (unit == null) {
      return AppShell(child: PageBody(child: Text(l.notFound)));
    }

    final header = Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Eyebrow('${unit.level} · ${l.unitN(unit.number)}'),
      const SizedBox(height: 8),
      Text(tx(unit.title, target), style: Theme.of(context).textTheme.displaySmall),
      if (lang != target && txExact(unit.title, lang).isNotEmpty) ...[
        const SizedBox(height: 4),
        Text(txExact(unit.title, lang), style: TextStyle(fontSize: 18, color: context.c.muted)),
      ],
      const SizedBox(height: 14),
      Text(tx(unit.summary, lang), style: const TextStyle(fontSize: 16, height: 1.5)),
    ]);

    final goals = unit.canDo.isEmpty
        ? null
        : Panel(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(l.afterThisUnit, style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.w700)),
              const SizedBox(height: 8),
              for (final g in unit.canDo)
                Padding(
                  padding: const EdgeInsets.symmetric(vertical: 4),
                  child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Icon(Icons.radio_button_checked, size: 20, color: context.c.accent),
                    const SizedBox(width: 10),
                    Expanded(child: Text(tx(g, lang), style: const TextStyle(height: 1.4))),
                  ]),
                ),
            ]),
          );

    final wide = Breakpoints.isDesktop(context);
    return AppShell(
      child: PageBody(
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Breadcrumbs([
            (l.home, () => context.go('/')),
            (unit.level, () => context.go('/level/${unit.level}')),
            (l.unitN(unit.number), null),
          ]),
          const SizedBox(height: 18),
          if (wide && goals != null)
            Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Expanded(flex: 3, child: header),
              const SizedBox(width: 32),
              Expanded(flex: 2, child: goals),
            ])
          else ...[
            header,
            if (goals != null) ...[const SizedBox(height: 20), goals],
          ],
          const SizedBox(height: 36),
          Text(l.lessons, style: Theme.of(context).textTheme.headlineSmall),
          const SizedBox(height: 14),
          CachedFuture<List<Lesson>>(
            keyValue: '${unit.id}#${repo.revision}',
            create: () => repo.lessonsOfUnit(unit.id),
            builder: (context, snap) {
              if (snap.error is ContentOffline) return const OfflineNotice();
              if (!snap.hasData) return const Center(child: CircularProgressIndicator());
              final lessons = snap.data!;
              if (lessons.isEmpty) return Text(l.noLessonsYet, style: TextStyle(color: context.c.muted));
              return Column(children: [
                for (final lesson in lessons)
                  Padding(
                    padding: const EdgeInsets.only(bottom: 12),
                    child: _LessonRow(lesson: lesson),
                  ),
              ]);
            },
          ),
          CachedFuture<List<CastMember>>(
            keyValue: '${unit.id}#${repo.revision}',
            create: () => repo.castOfUnit(unit.id),
            builder: (context, snap) => _Cast(snap.data ?? const []),
          ),
        ]),
      ),
    );
  }
}

/// "Meet the cast": the people in this unit's dialogues.
class _Cast extends StatelessWidget {
  final List<CastMember> people;
  const _Cast(this.people);

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final lang = context.select<AppState, String>((s) => s.uiLang);
    if (people.isEmpty) return const SizedBox.shrink();
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      const SizedBox(height: 28),
      Text(l.meetTheCast, style: Theme.of(context).textTheme.headlineSmall),
      const SizedBox(height: 14),
      Wrap(spacing: 12, runSpacing: 12, children: [
        for (final m in people)
          SizedBox(
            width: 260,
            child: Panel(
              padding: const EdgeInsets.all(14),
              child: Row(children: [
                SpeakerAvatar(name: m.name, id: m.id),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Text(m.name, style: const TextStyle(fontWeight: FontWeight.w700)),
                    Text(tx(m.role, lang), style: TextStyle(color: context.c.muted, fontSize: 13)),
                  ]),
                ),
              ]),
            ),
          ),
      ]),
    ]);
  }
}

class _LessonRow extends StatelessWidget {
  final Lesson lesson;
  const _LessonRow({required this.lesson});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final state = context.watch<AppState>();
    final l = AppLocalizations.of(context);
    final lang = state.uiLang;
    final target = cfg.targetLanguageCode;
    final phone = Breakpoints.isPhone(context);
    final total = lesson.sections.length;
    final done = state.doneCount(lesson.id);

    final meta = Text(
      [if (lesson.minutes != null) l.minutes(lesson.minutes!), '${l.open} →'].join(' · '),
      style: TextStyle(color: context.c.accent, fontWeight: FontWeight.w700),
    );

    return Panel(
      onTap: () => context.go('/lesson/${lesson.id}'),
      child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        SizedBox(
          width: phone ? 36 : 64,
          child: Text('${lesson.number}',
              textAlign: TextAlign.center,
              style: Theme.of(context).textTheme.headlineMedium?.copyWith(color: context.c.accent)),
        ),
        const SizedBox(width: 12),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(tx(lesson.title, target), style: Theme.of(context).textTheme.titleLarge?.copyWith(fontSize: 19)),
            if (lang != target && txExact(lesson.title, lang).isNotEmpty)
              Text(txExact(lesson.title, lang), style: TextStyle(color: context.c.muted)),
            const SizedBox(height: 8),
            Wrap(spacing: 6, runSpacing: 6, children: [for (final g in lesson.grammarFocus) Tag(g)]),
            if (done > 0) ...[
              const SizedBox(height: 10),
              ClipRRect(
                borderRadius: BorderRadius.circular(99),
                child: LinearProgressIndicator(
                  value: total == 0 ? 0 : done / total,
                  minHeight: 6,
                  backgroundColor: context.c.surface2,
                  color: context.c.accent,
                ),
              ),
            ],
            if (phone) ...[const SizedBox(height: 10), meta],
          ]),
        ),
        if (!phone) ...[const SizedBox(width: 12), meta],
      ]),
    );
  }
}

/// Round coloured initial for a dialogue speaker. Colour is stable per id.
class SpeakerAvatar extends StatelessWidget {
  final String name;
  final String id;
  final double size;
  const SpeakerAvatar({super.key, required this.name, required this.id, this.size = 36});

  static const _palette = [
    Color(0xFFA3262A), Color(0xFF2F5D7C), Color(0xFF5B6B2F), Color(0xFF8A5A2B), Color(0xFF6B4E8A), Color(0xFF3C6E62),
  ];

  @override
  Widget build(BuildContext context) {
    final color = _palette[id.codeUnits.fold<int>(0, (a, b) => a + b) % _palette.length];
    return CircleAvatar(
      radius: size / 2,
      backgroundColor: color,
      child: Text(name.isEmpty ? '?' : name.characters.first.toUpperCase(),
          style: TextStyle(color: Colors.white, fontWeight: FontWeight.w700, fontSize: size * 0.42)),
    );
  }
}
