// Tutor area home: every level and unit with its lessons, and buttons to
// add or edit lessons and units.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/auth_service.dart';
import '../../data/content_repository.dart';
import '../../data/local_content_repository.dart';
import '../../data/tutoring_service.dart';
import '../../l10n/app_localizations.dart';
import '../../models/content.dart';
import '../../state/app_state.dart';
import '../../theme/app_theme.dart';
import '../../utils/localized.dart';
import '../../widgets/common.dart';
import 'tutor_shell.dart';

class TutorHomeScreen extends StatelessWidget {
  const TutorHomeScreen({super.key});

  /// Icon and label; on a phone only the icon, so the page title fits.
  static Widget _action(BuildContext context, IconData icon, String label, VoidCallback onPressed, {int count = 0}) {
    if (!Breakpoints.isPhone(context)) {
      return TextButton.icon(onPressed: onPressed, icon: Icon(icon, size: 18), label: CountLabel(label, count));
    }
    final c = context.c;
    return IconButton(
      tooltip: label,
      onPressed: onPressed,
      icon: Badge(
        isLabelVisible: count > 0,
        label: Text('$count'),
        backgroundColor: c.accent,
        textColor: c.onAccent,
        child: Icon(icon, color: c.accent),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final repo = context.watch<ContentRepository>();
    final auth = context.watch<AuthService>();
    final tutoring = context.watch<TutoringService>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);

    return TutorShell(
      title: l.tutorArea,
      actions: [
        _action(context, Icons.inbox_outlined, l.inbox, () => context.go('/tutor/inbox'), count: tutoring.submissions.length),
        _action(context, Icons.people_outline, l.students, () => context.go('/tutor/students'), count: tutoring.tutorRequests),
        _action(context, Icons.visibility_outlined, l.preview, () => openStudentView(context)),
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
        if (repo.canImportBundled) _ImportBox(empty: repo.units.isEmpty),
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
            if (snap.error is ContentOffline) return Text(l.offlineTitle, style: TextStyle(color: context.c.muted));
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

/// Firebase only: copies the lessons bundled with the app into the database.
/// Shown big when the database is empty, small otherwise.
class _ImportBox extends StatefulWidget {
  final bool empty;
  const _ImportBox({required this.empty});
  @override
  State<_ImportBox> createState() => _ImportBoxState();
}

class _ImportBoxState extends State<_ImportBox> {
  bool _busy = false;

  Future<void> _run() async {
    final l = AppLocalizations.of(context);
    setState(() => _busy = true);
    try {
      final n = await context.read<ContentRepository>().importBundled();
      if (mounted) toast(context, l.importDone(n));
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final button = FilledButton.tonalIcon(
      onPressed: _busy ? null : _run,
      icon: _busy
          ? const SizedBox(width: 16, height: 16, child: CircularProgressIndicator(strokeWidth: 2))
          : const Icon(Icons.download, size: 18),
      label: Text(l.importStarter),
    );
    return Container(
      margin: const EdgeInsets.only(bottom: 20),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(color: widget.empty ? context.c.accentSoft : context.c.surface2, borderRadius: BorderRadius.circular(12)),
      child: Wrap(crossAxisAlignment: WrapCrossAlignment.center, spacing: 12, runSpacing: 8, children: [
        Text(l.importStarterHelp),
        button,
      ]),
    );
  }
}
