// Student: "My tasks" – homework the tutor gave, and everything sent to the
// tutor with its status, grade and comment.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../data/auth_service.dart';
import '../data/content_repository.dart';
import '../data/tutoring_service.dart';
import '../l10n/app_localizations.dart';
import '../sections/homework_section.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../widgets/app_shell.dart';
import '../widgets/common.dart';
import 'account/account_common.dart';

/// Opens the lesson at a section. Lessons are opened by the position in the
/// list the student sees, which depends on the mode.
Future<void> openLessonSection(BuildContext context, String lessonId, int section) async {
  final live = context.read<AppState>().isLive;
  var before = section;
  try {
    final lesson = await context.read<ContentRepository>().lesson(lessonId);
    before = lesson == null ? 0 : lesson.sections.take(section).where((s) => s.visibleIn(live: live)).length;
  } on ContentOffline {
    // The lesson page says so and loads when the connection is back.
  }
  if (context.mounted) context.go('/lesson/$lessonId?s=$before');
}

class TasksScreen extends StatelessWidget {
  const TasksScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final t = context.watch<TutoringService>();
    final hasTutor = context.watch<AuthService>().profile?.tutorUid.isNotEmpty ?? false;
    final answered = {for (final a in t.assignments) t.submissionFor(a)?.id};
    final others = [for (final s in t.submissions) if (!answered.contains(s.id)) s];

    return AppShell(
      child: PageBody(
        maxWidth: 760,
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Text(l.myTasks, style: Theme.of(context).textTheme.headlineMedium),
          const SizedBox(height: 18),
          if (t.assignments.isEmpty && others.isEmpty)
            Text(hasTutor ? l.tasksEmpty : l.homeworkNoTutor, style: TextStyle(color: c.muted)),
          for (final a in t.assignments) ...[_TaskCard(a, t.submissionFor(a)), const SizedBox(height: 12)],
          if (others.isNotEmpty) ...[
            const SizedBox(height: 10),
            Text(l.sentByMe, style: Theme.of(context).textTheme.titleLarge),
            const SizedBox(height: 10),
            for (final s in others) ...[
              Panel(
                child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                  Text(s.title, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w700)),
                  const SizedBox(height: 8),
                  SubmissionView(s),
                ]),
              ),
              const SizedBox(height: 12),
            ],
          ],
        ]),
      ),
    );
  }
}

class _TaskCard extends StatelessWidget {
  final Assignment a;
  final Submission? work;
  const _TaskCard(this.a, this.work);

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final late = work == null && a.due != null && a.due!.isBefore(DateTime.now());
    return Panel(
      borderColor: work == null ? c.accent : null,
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Text(a.title, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w700)),
        if (a.due != null)
          Text(l.dueOn(formatDate(context, a.due!)), style: TextStyle(color: late ? c.bad : c.muted, fontSize: 13)),
        if (a.note.isNotEmpty) ...[
          const SizedBox(height: 8),
          Text('${a.tutorName}: ${a.note}', style: const TextStyle(height: 1.45)),
        ],
        const SizedBox(height: 10),
        if (work != null)
          SubmissionView(work!)
        else ...[
          for (final t in a.items) Padding(padding: const EdgeInsets.only(bottom: 6), child: Text('• $t', style: const TextStyle(height: 1.45))),
          const SizedBox(height: 8),
          Align(
            alignment: AlignmentDirectional.centerStart,
            child: FilledButton(onPressed: () => openLessonSection(context, a.lessonId, a.section), child: Text(l.doTask)),
          ),
        ],
      ]),
    );
  }
}
