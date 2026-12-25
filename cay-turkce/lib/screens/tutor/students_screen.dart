// Tutor: the student list. A tutor sees only their own students; the admin
// sees everyone, answers "I'm a tutor" requests and moves students between
// tutors. On top is the tutor's personal invitation; "Groups" holds the
// tutor's groups.
//
// Each card shows who is in their trial, who has paid until
// when, and who says they paid ("I've paid" notice). One tap gives 1/3/6
// months of access (counted from today, or from the current end date if
// access is still running); "Turn off access" removes it.

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/auth_service.dart';
import '../../data/content_repository.dart';
import '../../data/tutoring_service.dart';
import '../../l10n/app_localizations.dart';
import '../../theme/app_theme.dart';
import '../../widgets/common.dart';
import '../account/account_common.dart';
import 'groups_panel.dart';
import 'tutor_shell.dart';

enum _Filter { all, requests, notices, noAccess, active, groups }

class StudentsScreen extends StatefulWidget {
  /// Opens on a tab: "requests" or "groups" (?tab= in the address).
  final String? tab;
  const StudentsScreen({super.key, this.tab});
  @override
  State<StudentsScreen> createState() => _StudentsScreenState();
}

class _StudentsScreenState extends State<StudentsScreen> {
  late final Stream<List<StudentProfile>> _stream = context.read<AuthService>().students();
  String _q = '';
  late _Filter _filter = _Filter.values.asNameMap()[widget.tab] ?? _Filter.all;
  late final Stream<List<TutorInfo>> _tutors =
      context.read<AuthService>().isAdmin ? context.read<AuthService>().tutors() : const Stream.empty();

  /// A notice counts while it is newer than the current paid period's start
  /// (approximated: no paid access yet, or the notice came after it ended).
  static bool _openNotice(StudentProfile s) =>
      s.paymentNoticeAt != null && !s.paid();

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    return TutorShell(
      title: l.students,
      maxWidth: 900,
      child: StreamBuilder<List<StudentProfile>>(
        stream: _stream,
        builder: (context, snap) {
          if (snap.hasError) return Text('${l.errUnknown}\n${snap.error}');
          if (!snap.hasData) return const LinearProgressIndicator();
          final q = _q.toLowerCase();
          final all = snap.data!;
          final list = all.where((s) {
            if (q.isNotEmpty && !s.name.toLowerCase().contains(q) && !s.email.toLowerCase().contains(q)) return false;
            return switch (_filter) {
              _Filter.all => true,
              _Filter.notices => _openNotice(s),
              _Filter.noAccess => !s.hasAccess(cfg.freeTrialDays),
              _Filter.active => s.hasAccess(cfg.freeTrialDays),
              _Filter.requests => s.tutorRequest,
              _Filter.groups => false,
            };
          }).toList();
          final notices = all.where(_openNotice).length;
          final requests = all.where((s) => s.tutorRequest).length;
          final auth = context.read<AuthService>();
          final own = [for (final s in all) if (s.tutorUid == auth.uid) s];
          return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            const PersonalInvitePanel(),
            const SizedBox(height: 18),
            TextField(
              decoration: InputDecoration(prefixIcon: const Icon(Icons.search), labelText: l.searchStudents),
              onChanged: (v) => setState(() => _q = v),
            ),
            const SizedBox(height: 12),
            Wrap(spacing: 8, runSpacing: 8, children: [
              for (final (f, label) in [
                (_Filter.all, Text('${l.filterAll} (${all.length})')),
                if (auth.isAdmin) (_Filter.requests, CountLabel(l.filterRequests, requests)),
                (_Filter.notices, CountLabel(l.filterPaymentNotices, notices)),
                (_Filter.noAccess, Text(l.filterNoAccess)),
                (_Filter.active, Text(l.filterActive)),
                (_Filter.groups, Text(l.groups)),
              ])
                ChoiceChip(label: label, selected: _filter == f, onSelected: (_) => setState(() => _filter = f)),
            ]),
            const SizedBox(height: 16),
            if (_filter == _Filter.groups)
              GroupsPanel(students: own)
            else ...[
              if (list.isEmpty)
                Text(_filter == _Filter.requests ? l.requestsEmpty : l.studentsEmpty, style: TextStyle(color: context.c.muted)),
              StreamBuilder<List<TutorInfo>>(
                stream: _tutors,
                builder: (context, snap) => Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                  for (final s in list) ...[
                    _filter == _Filter.requests
                        ? _RequestCard(s, key: ValueKey('r${s.uid}'))
                        : _StudentCard(s, tutors: snap.data ?? const [], key: ValueKey(s.uid)),
                    const SizedBox(height: 10),
                  ],
                ]),
              ),
            ],
          ]);
        },
      ),
    );
  }
}

/// Admin: someone asks to become a tutor.
class _RequestCard extends StatelessWidget {
  final StudentProfile s;
  const _RequestCard(this.s, {super.key});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final auth = context.read<AuthService>();
    Future<void> run(Future<void> Function() job, String message) async {
      final messenger = ScaffoldMessenger.of(context);
      try {
        await job();
        messenger.showSnackBar(SnackBar(content: Text(message)));
      } catch (e) {
        messenger.showSnackBar(SnackBar(content: Text('${l.errUnknown} ($e)')));
      }
    }

    return Panel(
      padding: const EdgeInsets.all(16),
      borderColor: context.c.accent,
      child: Wrap(alignment: WrapAlignment.spaceBetween, crossAxisAlignment: WrapCrossAlignment.center, spacing: 16, runSpacing: 10, children: [
        Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(s.label, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w600)),
          Text(s.email, style: TextStyle(color: context.c.muted)),
          const SizedBox(height: 4),
          Text(l.wantsToTeach, style: TextStyle(color: context.c.accent, fontWeight: FontWeight.w600)),
        ]),
        Wrap(spacing: 8, runSpacing: 8, children: [
          TextButton(onPressed: () => run(() => auth.declineTutor(s.uid), l.requestDeclined), child: Text(l.decline)),
          FilledButton(onPressed: () => run(() => auth.makeTutor(s), l.tutorAdded), child: Text(l.makeTutor)),
        ]),
      ]),
    );
  }
}

class _StudentCard extends StatefulWidget {
  final StudentProfile s;

  /// Admin only: all tutors, to choose this student's.
  final List<TutorInfo> tutors;
  const _StudentCard(this.s, {super.key, required this.tutors});
  @override
  State<_StudentCard> createState() => _StudentCardState();
}

class _StudentCardState extends State<_StudentCard> {
  bool _open = false;

  bool get _isTutor => widget.tutors.any((t) => t.uid == widget.s.uid);

  Future<void> _move(String tutorUid) async {
    final l = AppLocalizations.of(context);
    try {
      await context.read<AuthService>().moveStudent(widget.s.uid, tutorUid);
      if (mounted) toast(context, l.saved);
    } catch (e) {
      if (mounted) toast(context, '${l.errUnknown} ($e)');
    }
  }

  Future<void> _toggleTutor() async {
    final l = AppLocalizations.of(context);
    final auth = context.read<AuthService>();
    final make = !_isTutor;
    try {
      make ? await auth.makeTutor(widget.s) : await auth.removeTutor(widget.s.uid);
      if (mounted) toast(context, make ? l.tutorAdded : l.tutorRemoved);
    } catch (e) {
      if (mounted) toast(context, '${l.errUnknown} ($e)');
    }
  }

  Future<void> _setUntil(DateTime? until) async {
    final l = AppLocalizations.of(context);
    try {
      await context.read<AuthService>().setAccessUntil(widget.s.uid, until);
      if (mounted) toast(context, l.accessUpdated);
    } catch (e) {
      if (mounted) toast(context, '${l.errUnknown} ($e)');
    }
  }

  void _addMonths(int months) {
    final now = DateTime.now();
    final cur = widget.s.accessUntil;
    final from = (cur != null && cur.isAfter(now)) ? cur : now;
    // End of that day, so "until 4 March" includes 4 March.
    _setUntil(DateTime(from.year, from.month + months, from.day, 23, 59));
  }

  Future<void> _pickDate() async {
    final now = DateTime.now();
    final d = await showDatePicker(
      context: context,
      firstDate: now,
      lastDate: DateTime(now.year + 3),
      initialDate: widget.s.accessUntil?.isAfter(now) == true ? widget.s.accessUntil! : now.add(const Duration(days: 30)),
    );
    if (d != null) _setUntil(DateTime(d.year, d.month, d.day, 23, 59));
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    final s = widget.s;
    final trial = cfg.freeTrialDays;
    final admin = context.read<AuthService>().isAdmin;
    final tutorName = widget.tutors.where((t) => t.uid == s.tutorUid).firstOrNull?.label;

    final (status, color) = s.paid()
        ? ('${l.statusPaidShort} · ${formatDate(context, s.accessUntil!)}', context.c.good)
        : s.inTrial(trial)
            ? ('${l.statusTrialShort} · ${l.daysLeftShort(s.daysLeft(trial))}', context.c.accent)
            : (l.statusNoneShort, context.c.muted);

    return Panel(
      padding: const EdgeInsets.all(16),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        InkWell(
          onTap: () => setState(() => _open = !_open),
          child: Row(children: [
            Expanded(
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(s.name.isEmpty ? s.email : s.name, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w600)),
                Text(s.email, style: TextStyle(color: context.c.muted)),
                if (admin)
                  Text(_isTutor ? l.roleTutor : '${l.studentsTutor}: ${tutorName ?? l.noTutor}',
                      style: TextStyle(color: tutorName == null && !_isTutor ? context.c.accent : context.c.muted, fontSize: 13)),
              ]),
            ),
            Column(crossAxisAlignment: CrossAxisAlignment.end, children: [
              Text(status, style: TextStyle(color: color, fontWeight: FontWeight.w600)),
              if (s.paymentNoticeAt != null && !s.paid())
                Text('💸 ${l.saysPaidOn(formatDate(context, s.paymentNoticeAt!))}',
                    style: TextStyle(color: context.c.accent, fontSize: 13)),
            ]),
            Icon(_open ? Icons.expand_less : Icons.expand_more, color: context.c.muted),
          ]),
        ),
        if (_open) ...[
          const SizedBox(height: 12),
          if (s.createdAt != null)
            Text(l.joinedOn(formatDate(context, s.createdAt!)), style: TextStyle(color: context.c.muted, fontSize: 13)),
          if (s.paymentNote.isNotEmpty) ...[
            const SizedBox(height: 6),
            Text('“${s.paymentNote}”'),
          ],
          const SizedBox(height: 12),
          Wrap(spacing: 8, runSpacing: 8, children: [
            for (final m in cfg.payment.accessMonthsOptions)
              FilledButton.tonal(onPressed: () => _addMonths(m), child: Text(l.giveMonths(m))),
            OutlinedButton.icon(onPressed: _pickDate, icon: const Icon(Icons.event, size: 18), label: Text(l.pickEndDate)),
            if (s.accessUntil != null)
              TextButton(
                style: TextButton.styleFrom(foregroundColor: context.c.bad),
                onPressed: () => _setUntil(null),
                child: Text(l.turnOffAccess),
              ),
          ]),
          const SizedBox(height: 12),
          StudentWork(s),
          if (admin) ...[
            const SizedBox(height: 12),
            if (!_isTutor)
              Row(children: [
                Icon(Icons.swap_horiz, size: 18, color: context.c.muted),
                const SizedBox(width: 8),
                Text('${l.studentsTutor}:'),
                const SizedBox(width: 10),
                Expanded(
                  child: DropdownButton<String>(
                    isExpanded: true,
                    value: tutorName == null ? '' : s.tutorUid,
                    items: [
                      DropdownMenuItem(value: '', child: Text(l.noTutor)),
                      for (final t in widget.tutors) DropdownMenuItem(value: t.uid, child: Text(t.label)),
                    ],
                    onChanged: (v) => v == null || v == s.tutorUid ? null : _move(v),
                  ),
                ),
              ]),
            // The admin's own role can't be switched here.
            if (s.uid != context.read<AuthService>().uid)
              Row(children: [
                Icon(Icons.verified_user_outlined, size: 18, color: _isTutor ? context.c.accent : context.c.muted),
                const SizedBox(width: 8),
                Expanded(child: Text(_isTutor ? l.isTutorNow : l.makeTutorHelp, style: TextStyle(color: context.c.muted, fontSize: 13))),
                TextButton(
                  style: _isTutor ? TextButton.styleFrom(foregroundColor: context.c.bad) : null,
                  onPressed: _toggleTutor,
                  child: Text(_isTutor ? l.removeTutor : l.makeTutor),
                ),
              ]),
          ],
          const SizedBox(height: 12),
          _PrivateNote(s),
        ],
      ]),
    );
  }
}

/// The tutor's own note about a student (studentNotes/, closed to them).
class _PrivateNote extends StatefulWidget {
  final StudentProfile s;
  const _PrivateNote(this.s);
  @override
  State<_PrivateNote> createState() => _PrivateNoteState();
}

class _PrivateNoteState extends State<_PrivateNote> {
  late final _t = context.read<TutoringService>();
  final _note = TextEditingController();
  bool _loaded = false, _failed = false;

  @override
  void initState() {
    super.initState();
    _load();
  }

  @override
  void dispose() {
    _note.dispose();
    super.dispose();
  }

  Future<void> _load() async {
    setState(() => _failed = false);
    try {
      final text = await _t.noteAbout(widget.s);
      if (!mounted) return;
      _note.text = text;
      setState(() => _loaded = true);
    } catch (_) {
      if (mounted) setState(() => _failed = true);
    }
  }

  Future<void> _save() async {
    final l = AppLocalizations.of(context);
    try {
      await _t.saveNote(widget.s, _note.text.trim());
      if (mounted) toast(context, l.saved);
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    if (_failed) {
      return Row(children: [
        Expanded(child: Text(l.noteLoadFailed, style: TextStyle(color: context.c.bad))),
        TextButton(onPressed: _load, child: Text(l.retry)),
      ]);
    }
    // Not editable before it is loaded: saving would replace the old note.
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      TextField(
        controller: _note,
        enabled: _loaded,
        minLines: 2,
        maxLines: 6,
        maxLength: 4000,
        decoration: InputDecoration(labelText: l.privateNoteHint, counterText: ''),
      ),
      const SizedBox(height: 8),
      Align(
        alignment: AlignmentDirectional.centerEnd,
        child: TextButton(onPressed: _loaded ? _save : null, child: Text(l.save)),
      ),
    ]);
  }
}

/// On an open student card: finished sections, tasks and sent homework.
class StudentWork extends StatefulWidget {
  final StudentProfile s;
  const StudentWork(this.s, {super.key});
  @override
  State<StudentWork> createState() => _StudentWorkState();
}

class _StudentWorkState extends State<StudentWork> {
  late final TutoringService _t = context.read<TutoringService>();
  late final Future<Progress?> _progress = _t.progressOf(widget.s.uid);
  late final Stream<List<Assignment>> _tasks = _t.assignmentsOf(widget.s.uid);
  late final Stream<List<Submission>> _works = _t.submissionsOf(widget.s.uid);

  /// "A1 · Unit 1 · Lesson 2" for a lesson id.
  String _lessonName(BuildContext context, String id) {
    final l = AppLocalizations.of(context);
    final unit = context.read<ContentRepository>().units.where((u) => u.lessonIds.contains(id)).firstOrNull;
    if (unit == null) return id;
    return '${unit.level} · ${l.unitN(unit.number)} · ${l.lessonN(unit.lessonIds.indexOf(id) + 1)}';
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    const bold = TextStyle(fontWeight: FontWeight.w700);
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(color: c.surface2, borderRadius: BorderRadius.circular(12)),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Text(l.studentProgress, style: bold),
        const SizedBox(height: 4),
        FutureBuilder<Progress?>(
          future: _progress,
          builder: (context, snap) {
            final p = snap.data;
            if (p == null || p.done.isEmpty) return Text(l.progressNone, style: TextStyle(color: c.muted));
            final lessons = {for (final d in p.done) d.split('#').first};
            return Text([
              l.progressLine(p.done.length, lessons.length),
              if (p.last.isNotEmpty) l.progressLast(_lessonName(context, p.last)),
              if (p.updatedAt != null) formatDate(context, p.updatedAt!),
            ].join(' · '));
          },
        ),
        const SizedBox(height: 12),
        Text(l.tasks, style: bold),
        const SizedBox(height: 4),
        StreamBuilder<List<Submission>>(
          stream: _works,
          builder: (context, works) => StreamBuilder<List<Assignment>>(
            stream: _tasks,
            builder: (context, tasks) {
              final sent = works.data ?? const <Submission>[];
              final given = tasks.data ?? const <Assignment>[];
              if (sent.isEmpty && given.isEmpty) return Text(l.tasksNone, style: TextStyle(color: c.muted));
              bool answered(Assignment a) => sent.any((s) =>
                  s.lessonId == a.lessonId && s.section == a.section && (s.at == null || a.createdAt == null || s.at!.isAfter(a.createdAt!)));
              return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                for (final a in given)
                  if (!answered(a))
                    Row(children: [
                      Icon(Icons.radio_button_unchecked, size: 16, color: c.muted),
                      const SizedBox(width: 8),
                      Expanded(child: Text([a.title, if (a.due != null) l.dueOn(formatDate(context, a.due!))].join(' · '))),
                      IconButton(
                        tooltip: l.delete,
                        icon: const Icon(Icons.close, size: 16),
                        onPressed: () => _t.removeAssignment(a.id),
                      ),
                    ]),
                for (final s in sent.take(10))
                  Padding(
                    padding: const EdgeInsets.symmetric(vertical: 5),
                    child: Row(children: [
                      Icon(s.checked ? Icons.check_circle : Icons.mark_email_unread_outlined, size: 16, color: s.checked ? c.good : c.accent),
                      const SizedBox(width: 8),
                      Expanded(child: Text('${s.title} · ${s.checked ? (s.grade.isEmpty ? l.workChecked : l.workCheckedGrade(s.grade)) : l.inboxNew}')),
                    ]),
                  ),
              ]);
            },
          ),
        ),
      ]),
    );
  }
}
