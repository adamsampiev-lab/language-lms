// Homework of a lesson.
//
// Student: tick each task, add a note, write the answer. "Send to my tutor"
// puts it in the tutor's inbox; the status, grade and comment show up here
// and under "My tasks". "Other ways" shares the same text through Telegram,
// WhatsApp or the clipboard. What is typed is kept on the device until sent.
//
// Tutor: the task, and a box to give it to one student, several or a group.

import 'dart:async';
import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../config/app_config.dart';
import '../data/auth_service.dart';
import '../data/tutoring_service.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../screens/account/account_common.dart' show formatDate;
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../utils/share.dart';
import '../widgets/common.dart';
import '../widgets/letter_text_field.dart';

class HomeworkSection extends StatelessWidget {
  final Lesson lesson;
  final Section section;
  final int sectionIndex, visibleIndex;
  const HomeworkSection({super.key, required this.lesson, required this.section, required this.sectionIndex, required this.visibleIndex});

  @override
  Widget build(BuildContext context) {
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final auth = context.watch<AuthService>();
    final target = context.read<AppConfig>().targetLanguageCode;
    // Each line of the task is its own item to tick.
    final items = [
      for (final line in tx(section.data['task'], lang).split('\n'))
        if (line.trim().isNotEmpty) line.trim(),
    ];
    final title = '${l.lessonN(lesson.number)} · ${tx(lesson.title, target)}';

    if (auth.isTutor) {
      return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        for (final t in items)
          Padding(padding: const EdgeInsets.only(bottom: 8), child: Text(t, style: const TextStyle(fontSize: 16, height: 1.5))),
        const SizedBox(height: 16),
        _AssignBox(lesson: lesson, sectionIndex: sectionIndex, title: title, items: items),
      ]);
    }
    return _StudentWork(
      key: ValueKey('${auth.uid}'),
      lesson: lesson,
      sectionIndex: sectionIndex,
      visibleIndex: visibleIndex,
      title: title,
      items: items,
    );
  }
}

// ------------------------------------------------------------------ student
class _StudentWork extends StatefulWidget {
  final Lesson lesson;
  final int sectionIndex, visibleIndex;
  final String title;
  final List<String> items;
  const _StudentWork(
      {super.key, required this.lesson, required this.sectionIndex, required this.visibleIndex, required this.title, required this.items});
  @override
  State<_StudentWork> createState() => _StudentWorkState();
}

class _StudentWorkState extends State<_StudentWork> {
  final _prefs = SharedPreferencesAsync();
  late final String _draftKey =
      'homework:${context.read<AuthService>().uid ?? ''}:${widget.lesson.id}#${widget.sectionIndex}';
  late final List<bool> _done = List.filled(widget.items.length, false);
  late final List<TextEditingController> _notes = [for (final _ in widget.items) TextEditingController()];
  final _written = TextEditingController();
  bool _busy = false, _again = false, _others = false;
  Timer? _save;

  @override
  void initState() {
    super.initState();
    _prefs.getString(_draftKey).then((raw) {
      if (raw == null || !mounted) return;
      final m = jsonDecode(raw) as Map;
      setState(() {
        final done = m['done'] as List, notes = m['notes'] as List;
        for (var i = 0; i < widget.items.length && i < done.length; i++) {
          _done[i] = done[i] == true;
          _notes[i].text = '${notes[i]}';
        }
        _written.text = '${m['written'] ?? ''}';
      });
    }).catchError((_) {});
  }

  @override
  void dispose() {
    if (_save?.isActive ?? false) {
      _save!.cancel();
      _writeDraft();
    }
    for (final c in [..._notes, _written]) {
      c.dispose();
    }
    super.dispose();
  }

  void _writeDraft() => _prefs
      .setString(
          _draftKey,
          jsonEncode({
            'done': _done,
            'notes': [for (final n in _notes) n.text],
            'written': _written.text,
          }))
      .ignore();

  void _changed() {
    _save?.cancel();
    _save = Timer(const Duration(milliseconds: 600), _writeDraft);
  }

  bool get _empty => !_done.contains(true) && _written.text.trim().isEmpty && _notes.every((n) => n.text.trim().isEmpty);

  Future<void> _send() async {
    final l = AppLocalizations.of(context);
    if (_empty) return toast(context, l.homeworkEmpty);
    setState(() => _busy = true);
    try {
      await context.read<TutoringService>().submit(
        lessonId: widget.lesson.id,
        section: widget.sectionIndex,
        title: widget.title,
        items: [
          for (final (i, t) in widget.items.indexed) WorkItem(t, done: _done[i], note: _notes[i].text.trim()),
        ],
        written: _written.text.trim(),
      );
      if (!mounted) return;
      _again = false;
      toast(context, l.homeworkSent);
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  /// The homework as a message, for Telegram, WhatsApp or the clipboard.
  String _asText(AppLocalizations l) => [
        '${l.homework}: ${widget.title}',
        for (final (i, t) in widget.items.indexed) ...[
          '${_done[i] ? '✅' : '▫️'} $t',
          if (_notes[i].text.trim().isNotEmpty) '   ${_notes[i].text.trim()}',
        ],
        if (_written.text.trim().isNotEmpty) '\n${_written.text.trim()}',
      ].join('\n');

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final tutoring = context.watch<TutoringService>();
    final hasTutor = context.watch<AuthService>().profile?.tutorUid.isNotEmpty ?? false;
    final sent = tutoring.submissions
        .where((s) => s.lessonId == widget.lesson.id && s.section == widget.sectionIndex)
        .firstOrNull;
    final link = appLink(context, '/lesson/${widget.lesson.id}?s=${widget.visibleIndex}');

    if (sent != null && !_again) {
      return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        SubmissionView(sent),
        const SizedBox(height: 14),
        Align(
          alignment: AlignmentDirectional.centerStart,
          child: OutlinedButton(onPressed: () => setState(() => _again = true), child: Text(l.homeworkSendAgain)),
        ),
      ]);
    }

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (final (i, t) in widget.items.indexed) ...[
        CheckboxListTile(
          contentPadding: EdgeInsets.zero,
          controlAffinity: ListTileControlAffinity.leading,
          activeColor: c.accent,
          value: _done[i],
          onChanged: (v) {
            setState(() => _done[i] = v == true);
            _changed();
          },
          title: Text(t, style: const TextStyle(fontSize: 16, height: 1.5)),
        ),
        Padding(
          padding: const EdgeInsetsDirectional.only(start: 40, bottom: 10),
          child: TextField(
            controller: _notes[i],
            onChanged: (_) => _changed(),
            decoration: InputDecoration(isDense: true, hintText: l.homeworkNote),
          ),
        ),
      ],
      const SizedBox(height: 8),
      Text(l.homeworkAnswer, style: const TextStyle(fontWeight: FontWeight.w700)),
      const SizedBox(height: 8),
      LetterTextField(controller: _written, hintText: l.writeHere, minLines: 4, maxLines: 14, onChanged: (_) => _changed()),
      const SizedBox(height: 18),
      Wrap(spacing: 10, runSpacing: 10, crossAxisAlignment: WrapCrossAlignment.center, children: [
        if (hasTutor)
          FilledButton.icon(
            icon: const Icon(Icons.send, size: 18),
            label: Text(l.homeworkSend),
            onPressed: _busy ? null : _send,
          ),
        TextButton.icon(
          icon: Icon(_others || !hasTutor ? Icons.expand_less : Icons.expand_more, size: 18),
          label: Text(l.homeworkOtherWays),
          onPressed: hasTutor ? () => setState(() => _others = !_others) : null,
        ),
      ]),
      if (_others || !hasTutor) ...[
        const SizedBox(height: 10),
        // Rebuilt while typing, so the message is always the current text.
        ListenableBuilder(
          listenable: Listenable.merge([_written, ..._notes]),
          builder: (_, _) => ShareButtons(
            text: _asText(l),
            link: link,
            telegram: tutoring.card?.telegram ?? '',
            whatsapp: tutoring.card?.whatsapp ?? '',
          ),
        ),
      ],
      if (!hasTutor) ...[
        const SizedBox(height: 10),
        Text(l.homeworkNoTutor, style: TextStyle(color: c.muted, fontSize: 13)),
      ],
    ]);
  }
}

/// A sent work: what the student did, and the tutor's answer.
class SubmissionView extends StatelessWidget {
  final Submission s;

  /// The tutor's own form replaces the answer part.
  final Widget? answer;
  const SubmissionView(this.s, {super.key, this.answer});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Wrap(spacing: 10, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
        WorkStatus(checked: s.checked, grade: s.grade),
        if (s.at != null) Text(l.homeworkSentOn(formatDate(context, s.at!)), style: TextStyle(color: c.muted, fontSize: 13)),
      ]),
      const SizedBox(height: 14),
      for (final i in s.items)
        Padding(
          padding: const EdgeInsets.only(bottom: 10),
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Icon(i.done ? Icons.check_box : Icons.check_box_outline_blank, size: 20, color: i.done ? c.good : c.muted),
            const SizedBox(width: 8),
            Expanded(
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(i.text, style: const TextStyle(height: 1.45)),
                if (i.note.isNotEmpty) Text(i.note, style: TextStyle(color: c.muted, fontStyle: FontStyle.italic)),
              ]),
            ),
          ]),
        ),
      if (s.written.isNotEmpty)
        Container(
          padding: const EdgeInsets.all(14),
          decoration: BoxDecoration(color: c.surface2, borderRadius: BorderRadius.circular(12)),
          child: SelectableText(s.written, style: const TextStyle(fontSize: 16, height: 1.5)),
        ),
      if (answer != null) ...[
        const SizedBox(height: 16),
        answer!,
      ] else if (s.checked && s.comment.isNotEmpty) ...[
        const SizedBox(height: 12),
        Container(
          padding: const EdgeInsets.all(14),
          decoration: BoxDecoration(color: c.accentSoft, borderRadius: BorderRadius.circular(12)),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(l.tutorComment, style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700, color: c.accent)),
            const SizedBox(height: 4),
            SelectableText(s.comment, style: const TextStyle(fontSize: 16, height: 1.45)),
          ]),
        ),
      ],
    ]);
  }
}

/// "Waiting for your tutor" (to the tutor: "Waiting for your check") or
/// "Checked · 5".
class WorkStatus extends StatelessWidget {
  final bool checked;
  final String grade;
  const WorkStatus({super.key, required this.checked, required this.grade});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final color = checked ? context.c.good : context.c.accent;
    return Row(mainAxisSize: MainAxisSize.min, children: [
      Icon(checked ? Icons.verified_outlined : Icons.hourglass_empty, size: 18, color: color),
      const SizedBox(width: 6),
      Text(checked ? (grade.isEmpty ? l.workChecked : l.workCheckedGrade(grade)) : context.select<AuthService, bool>((a) => a.isTutor) ? l.workToCheck : l.workWaiting,
          style: TextStyle(color: color, fontWeight: FontWeight.w700)),
    ]);
  }
}

// -------------------------------------------------------------------- tutor
class _AssignBox extends StatefulWidget {
  final Lesson lesson;
  final int sectionIndex;
  final String title;
  final List<String> items;
  const _AssignBox({required this.lesson, required this.sectionIndex, required this.title, required this.items});
  @override
  State<_AssignBox> createState() => _AssignBoxState();
}

class _AssignBoxState extends State<_AssignBox> {
  late final Stream<List<StudentProfile>> _students = _own(context.read<AuthService>());
  final _note = TextEditingController();
  final Set<String> _picked = {};
  String _group = '';
  DateTime? _due;
  bool _busy = false;

  /// The admin can see everyone, but gives tasks to their own students.
  static Stream<List<StudentProfile>> _own(AuthService auth) =>
      auth.students().map((all) => [for (final s in all) if (s.tutorUid == auth.uid) s]);

  @override
  void dispose() {
    _note.dispose();
    super.dispose();
  }

  Future<void> _assign(List<StudentProfile> to) async {
    final l = AppLocalizations.of(context);
    setState(() => _busy = true);
    try {
      await context.read<TutoringService>().assign(
            to: to,
            lessonId: widget.lesson.id,
            section: widget.sectionIndex,
            title: widget.title,
            items: widget.items,
            note: _note.text.trim(),
            due: _due,
          );
      if (!mounted) return;
      toast(context, l.assignDone(to.length));
      _note.clear();
      setState(() {
        _picked.clear();
        _group = '';
        _due = null;
      });
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final groups = context.watch<TutoringService>().groups;
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(color: c.surface2, borderRadius: BorderRadius.circular(12)),
      child: StreamBuilder<List<StudentProfile>>(
        stream: _students,
        builder: (context, snap) {
          final all = snap.data ?? const <StudentProfile>[];
          final to = [for (final s in all) if (_group.isEmpty ? _picked.contains(s.uid) : s.groups.contains(_group)) s];
          return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            Text(l.assignTitle, style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
            const SizedBox(height: 10),
            if (snap.hasData && all.isEmpty)
              Text(l.assignNoStudents, style: TextStyle(color: c.muted))
            else ...[
              if (groups.isNotEmpty) ...[
                Text(l.groups, style: TextStyle(color: c.muted, fontSize: 13)),
                const SizedBox(height: 6),
                Wrap(spacing: 8, runSpacing: 8, children: [
                  for (final g in groups)
                    ChoiceChip(
                      backgroundColor: c.surface,
                      avatar: const Icon(Icons.groups_outlined, size: 18),
                      label: Text('${g.name} (${all.where((s) => s.groups.contains(g.id)).length})'),
                      selected: _group == g.id,
                      onSelected: (on) => setState(() {
                        _group = on ? g.id : '';
                        _picked.clear();
                      }),
                    ),
                ]),
                const SizedBox(height: 12),
              ],
              Text(l.students, style: TextStyle(color: c.muted, fontSize: 13)),
              const SizedBox(height: 6),
              Wrap(spacing: 8, runSpacing: 8, children: [
                for (final s in all)
                  FilterChip(
                    backgroundColor: c.surface,
                    label: Text(s.label),
                    selected: _picked.contains(s.uid),
                    onSelected: (on) => setState(() {
                      _group = '';
                      on ? _picked.add(s.uid) : _picked.remove(s.uid);
                    }),
                  ),
              ]),
              const SizedBox(height: 12),
              TextField(controller: _note, maxLines: 3, minLines: 1, decoration: InputDecoration(labelText: l.assignNote)),
              const SizedBox(height: 12),
              Wrap(spacing: 10, runSpacing: 10, crossAxisAlignment: WrapCrossAlignment.center, children: [
                FilledButton.icon(
                  icon: const Icon(Icons.assignment_turned_in_outlined, size: 18),
                  label: Text(to.isEmpty ? l.assign : l.assignTo(to.length)),
                  onPressed: _busy || to.isEmpty ? null : () => _assign(to),
                ),
                OutlinedButton.icon(
                  icon: const Icon(Icons.event, size: 18),
                  label: Text(_due == null ? l.assignDue : l.dueOn(formatDate(context, _due!))),
                  onPressed: () async {
                    final now = DateTime.now();
                    final d = await showDatePicker(
                        context: context, firstDate: now, lastDate: DateTime(now.year + 1, now.month, now.day), initialDate: now.add(const Duration(days: 7)));
                    if (d != null && mounted) setState(() => _due = DateTime(d.year, d.month, d.day, 23, 59));
                  },
                ),
              ]),
            ],
          ]);
        },
      ),
    );
  }
}
