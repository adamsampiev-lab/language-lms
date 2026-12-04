// Tutor area home: every level and unit with its lessons, and buttons to
// add or edit lessons and units.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/auth_service.dart';
import '../../data/content_repository.dart';
import '../../data/local_content_repository.dart';
import '../../l10n/app_localizations.dart';
import '../../models/content.dart';
import '../../state/app_state.dart';
import '../../theme/app_theme.dart';
import '../../utils/localized.dart';
import '../../widgets/common.dart';
import 'tutor_shell.dart';

class TutorHomeScreen extends StatelessWidget {
  const TutorHomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final repo = context.watch<ContentRepository>();
    final auth = context.watch<AuthService>();
    final lang = context.watch<AppState>().uiLang;
    final l = AppLocalizations.of(context);

    return TutorShell(
      title: l.tutorArea,
      actions: [
        TextButton.icon(
          onPressed: () => openStudentView(context),
          icon: const Icon(Icons.visibility_outlined, size: 18),
          label: Text(Breakpoints.isPhone(context) ? '' : l.preview),
        ),
        IconButton(
          tooltip: l.signOut,
          icon: const Icon(Icons.logout),
          onPressed: () async {
            await auth.signOut();
            if (context.mounted) context.go('/');
          },
        ),
      ],
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        if (repo is LocalContentRepository)
          Container(
            margin: const EdgeInsets.only(bottom: 20),
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(color: context.c.accentSoft, borderRadius: BorderRadius.circular(12)),
            child: Wrap(crossAxisAlignment: WrapCrossAlignment.center, spacing: 12, runSpacing: 8, children: [
              Text(l.demoModeNote),
              TextButton(
                onPressed: () async {
                  final ok = await confirmDialog(context, l.resetDemoConfirm, l.resetDemo);
                  if (ok) await repo.resetDemo();
                },
                child: Text(l.resetDemo),
              ),
            ]),
          ),
        for (final level in cfg.levels) ...[
          Row(children: [
            Expanded(
              child: Text('${level.id} · ${tx(level.name, lang)}', style: Theme.of(context).textTheme.headlineSmall),
            ),
            OutlinedButton.icon(
              icon: const Icon(Icons.add, size: 18),
              label: Text(l.newUnit),
              onPressed: () => context.go('/tutor/unit/new?level=${Uri.encodeComponent(level.id)}'),
            ),
          ]),
          const SizedBox(height: 12),
          for (final unit in repo.unitsOfLevel(level.id)) ...[
            _UnitCard(unit: unit),
            const SizedBox(height: 12),
          ],
          const SizedBox(height: 22),
        ],
      ]),
    );
  }
}

class _UnitCard extends StatelessWidget {
  final Unit unit;
  const _UnitCard({required this.unit});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final repo = context.watch<ContentRepository>();
    final l = AppLocalizations.of(context);
    final target = cfg.targetLanguageCode;

    return Panel(
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Row(children: [
          Expanded(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Eyebrow('${unit.level} · ${l.unitN(unit.number)}'),
              Text(tx(unit.title, target), style: Theme.of(context).textTheme.titleLarge),
            ]),
          ),
          IconButton(
            tooltip: l.editUnit,
            icon: const Icon(Icons.edit_outlined),
            onPressed: () => context.go('/tutor/unit/${unit.id}'),
          ),
        ]),
        const SizedBox(height: 8),
        FutureBuilder<List<Lesson>>(
          future: repo.lessonsOfUnit(unit.id, includeDrafts: true),
          builder: (context, snap) {
            final lessons = snap.data ?? const <Lesson>[];
            return Column(children: [
              for (final lesson in lessons)
                ListTile(
                  contentPadding: EdgeInsets.zero,
                  leading: CircleAvatar(
                    backgroundColor: context.c.surface2,
                    child: Text('${lesson.number}', style: TextStyle(color: context.c.accent, fontWeight: FontWeight.w700)),
                  ),
                  title: Text(tx(lesson.title, target), style: const TextStyle(fontWeight: FontWeight.w600)),
                  subtitle: Text(
                    '${lesson.published ? l.published : l.draft} · ${lesson.sections.length} ${l.sections.toLowerCase()}'
                    '${lesson.handouts.isEmpty ? '' : ' · ${lesson.handouts.length} ${l.handouts.toLowerCase()}'}',
                    style: TextStyle(color: lesson.published ? context.c.muted : context.c.accent),
                  ),
                  trailing: const Icon(Icons.chevron_right),
                  onTap: () => context.go('/tutor/lesson/${lesson.id}'),
                ),
            ]);
          },
        ),
        Align(
          alignment: AlignmentDirectional.centerStart,
          child: TextButton.icon(
            icon: const Icon(Icons.add, size: 18),
            label: Text(l.newLesson),
            onPressed: () => context.go('/tutor/lesson/new?unit=${unit.id}'),
          ),
        ),
      ]),
    );
  }
}

/// Yes/no dialog. Returns true when the user confirms.
Future<bool> confirmDialog(BuildContext context, String message, String confirmLabel) async {
  final l = AppLocalizations.of(context);
  final r = await showDialog<bool>(
    context: context,
    builder: (ctx) => AlertDialog(
      content: Text(message),
      actions: [
        TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(l.cancel)),
        FilledButton(onPressed: () => Navigator.pop(ctx, true), child: Text(confirmLabel)),
      ],
    ),
  );
  return r ?? false;
}
