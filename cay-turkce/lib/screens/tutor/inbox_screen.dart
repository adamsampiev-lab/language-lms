// Tutor: homework that students sent. New works wait here with a badge; the
// tutor opens one, writes a comment and a grade and presses "Checked".

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../data/tutoring_service.dart';
import '../../l10n/app_localizations.dart';
import '../../sections/homework_section.dart';
import '../../theme/app_theme.dart';
import '../../widgets/common.dart';
import '../account/account_common.dart';
import 'tutor_shell.dart';

class InboxScreen extends StatefulWidget {
  const InboxScreen({super.key});
  @override
  State<InboxScreen> createState() => _InboxScreenState();
}

class _InboxScreenState extends State<InboxScreen> {
  late final Stream<List<Submission>> _checked = context.read<TutoringService>().checked();
  bool _showChecked = false;

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final fresh = context.watch<TutoringService>().submissions;

    Widget list(List<Submission> works, String empty) => Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          if (works.isEmpty) Text(empty, style: TextStyle(color: context.c.muted)),
          for (final s in works) ...[WorkCard(s, key: ValueKey(s.id)), const SizedBox(height: 10)],
        ]);

    return TutorShell(
      title: l.inbox,
      onBack: () => context.go('/tutor'),
      maxWidth: 760,
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Wrap(spacing: 8, children: [
          ChoiceChip(
            label: CountLabel(l.inboxNew, fresh.length),
            selected: !_showChecked,
            onSelected: (_) => setState(() => _showChecked = false),
          ),
          ChoiceChip(label: Text(l.workChecked), selected: _showChecked, onSelected: (_) => setState(() => _showChecked = true)),
        ]),
        const SizedBox(height: 16),
        // Stays subscribed while the other tab is open.
        StreamBuilder<List<Submission>>(
          stream: _checked,
          builder: (context, snap) => _showChecked ? list(snap.data ?? const [], l.inboxNoneChecked) : list(fresh, l.inboxEmpty),
        ),
      ]),
    );
  }
}

/// One work: a line that opens to the full work and the tutor's answer.
class WorkCard extends StatefulWidget {
  final Submission s;
  const WorkCard(this.s, {super.key});
  @override
  State<WorkCard> createState() => _WorkCardState();
}

class _WorkCardState extends State<WorkCard> {
  bool _open = false, _busy = false;
  late final _comment = TextEditingController(text: widget.s.comment);
  late final _grade = TextEditingController(text: widget.s.grade);

  @override
  void dispose() {
    _comment.dispose();
    _grade.dispose();
    super.dispose();
  }

  Future<void> _check() async {
    final l = AppLocalizations.of(context);
    final messenger = ScaffoldMessenger.of(context);
    setState(() => _busy = true);
    try {
      await context.read<TutoringService>().check(widget.s, comment: _comment.text.trim(), grade: _grade.text.trim());
      // The card has already moved to the other tab.
      messenger.showSnackBar(SnackBar(content: Text(l.workCheckedToast(widget.s.studentName))));
    } catch (e) {
      messenger.showSnackBar(SnackBar(content: Text(l.saveFailed('$e'))));
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final s = widget.s;
    return Panel(
      padding: const EdgeInsets.all(16),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        InkWell(
          onTap: () => setState(() => _open = !_open),
          child: Row(children: [
            Expanded(
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(s.studentName, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w700)),
                Text([s.title, if (s.at != null) formatDate(context, s.at!)].join(' · '), style: TextStyle(color: c.muted)),
              ]),
            ),
            if (s.checked && s.grade.isNotEmpty)
              Padding(
                padding: const EdgeInsets.only(right: 8),
                child: Text(s.grade, style: TextStyle(color: c.good, fontWeight: FontWeight.w800, fontSize: 18)),
              ),
            Icon(_open ? Icons.expand_less : Icons.expand_more, color: c.muted),
          ]),
        ),
        if (_open) ...[
          const Divider(height: 28),
          SubmissionView(
            s,
            answer: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              TextField(
                controller: _comment,
                minLines: 2,
                maxLines: 8,
                maxLength: 4000,
                decoration: InputDecoration(labelText: l.tutorComment, counterText: ''),
              ),
              const SizedBox(height: 10),
              Wrap(spacing: 10, runSpacing: 10, crossAxisAlignment: WrapCrossAlignment.center, children: [
                SizedBox(
                  width: 130,
                  child: TextField(
                    controller: _grade,
                    maxLength: 20,
                    decoration: InputDecoration(labelText: l.grade, counterText: '', isDense: true),
                  ),
                ),
                for (final g in const ['5', '4', '3'])
                  ActionChip(label: Text(g), onPressed: () => setState(() => _grade.text = g)),
                FilledButton.icon(
                  icon: const Icon(Icons.check, size: 18),
                  label: Text(s.checked ? l.save : l.workChecked),
                  onPressed: _busy ? null : _check,
                ),
              ]),
            ]),
          ),
        ],
      ]),
    );
  }
}
