// Tutor: the student list. Shows who is in their trial, who has paid until
// when, and who says they paid ("I've paid" notice). One tap gives 1/3/6
// months of access (counted from today, or from the current end date if
// access is still running); "Turn off access" removes it.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/auth_service.dart';
import '../../l10n/app_localizations.dart';
import '../../theme/app_theme.dart';
import '../../widgets/common.dart';
import '../account/account_common.dart';
import 'tutor_shell.dart';

enum _Filter { all, notices, noAccess, active }

class StudentsScreen extends StatefulWidget {
  const StudentsScreen({super.key});
  @override
  State<StudentsScreen> createState() => _StudentsScreenState();
}

class _StudentsScreenState extends State<StudentsScreen> {
  late final Stream<List<StudentProfile>> _stream = context.read<AuthService>().students();
  String _q = '';
  _Filter _filter = _Filter.all;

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
      onBack: () => context.go('/tutor'),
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
            };
          }).toList();
          final notices = all.where(_openNotice).length;
          return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            TextField(
              decoration: InputDecoration(prefixIcon: const Icon(Icons.search), labelText: l.searchStudents),
              onChanged: (v) => setState(() => _q = v),
            ),
            const SizedBox(height: 12),
            Wrap(spacing: 8, runSpacing: 8, children: [
              for (final (f, label) in [
                (_Filter.all, '${l.filterAll} (${all.length})'),
                (_Filter.notices, '${l.filterPaymentNotices} ($notices)'),
                (_Filter.noAccess, l.filterNoAccess),
                (_Filter.active, l.filterActive),
              ])
                ChoiceChip(label: Text(label), selected: _filter == f, onSelected: (_) => setState(() => _filter = f)),
            ]),
            const SizedBox(height: 16),
            if (list.isEmpty) Text(l.studentsEmpty, style: TextStyle(color: context.c.muted)),
            for (final s in list) ...[_StudentCard(s), const SizedBox(height: 10)],
          ]);
        },
      ),
    );
  }
}

class _StudentCard extends StatefulWidget {
  final StudentProfile s;
  const _StudentCard(this.s);
  @override
  State<_StudentCard> createState() => _StudentCardState();
}

class _StudentCardState extends State<_StudentCard> {
  bool _open = false;
  bool? _isTutor;
  late final _note = TextEditingController(text: widget.s.tutorNote);

  @override
  void initState() {
    super.initState();
    context.read<AuthService>().isTutorAccount(widget.s.uid).then((v) {
      if (mounted) setState(() => _isTutor = v);
    }).catchError((_) {});
  }

  Future<void> _toggleTutor() async {
    final l = AppLocalizations.of(context);
    final auth = context.read<AuthService>();
    final make = _isTutor != true;
    try {
      make ? await auth.makeTutor(widget.s) : await auth.removeTutor(widget.s.uid);
      if (mounted) setState(() => _isTutor = make);
      if (mounted) toast(context, make ? l.tutorAdded : l.tutorRemoved);
    } catch (e) {
      if (mounted) toast(context, '${l.errUnknown} ($e)');
    }
  }

  @override
  void dispose() {
    _note.dispose();
    super.dispose();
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
          if (_isTutor != null)
            Row(children: [
              Icon(Icons.verified_user_outlined, size: 18, color: _isTutor! ? context.c.accent : context.c.muted),
              const SizedBox(width: 8),
              Expanded(child: Text(_isTutor! ? l.isTutorNow : l.makeTutorHelp, style: TextStyle(color: context.c.muted, fontSize: 13))),
              TextButton(
                style: _isTutor! ? TextButton.styleFrom(foregroundColor: context.c.bad) : null,
                onPressed: _toggleTutor,
                child: Text(_isTutor! ? l.removeTutor : l.makeTutor),
              ),
            ]),
          const SizedBox(height: 12),
          TextField(
            controller: _note,
            maxLines: 2,
            decoration: InputDecoration(labelText: l.privateNoteHint),
          ),
          const SizedBox(height: 8),
          Align(
            alignment: AlignmentDirectional.centerEnd,
            child: TextButton(
              onPressed: () async {
                await context.read<AuthService>().setTutorNote(s.uid, _note.text.trim());
                if (context.mounted) toast(context, l.saved);
              },
              child: Text(l.save),
            ),
          ),
        ],
      ]),
    );
  }
}
