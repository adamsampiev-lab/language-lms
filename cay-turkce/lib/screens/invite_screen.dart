// A tutor's invitation: /invite/K7M2QX. The student signs up or signs in and
// taps "Enrol"; a group's invitation also puts them in the group.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../data/auth_service.dart';
import '../data/live_service.dart';
import '../data/tutoring_service.dart';
import '../l10n/app_localizations.dart';
import '../theme/app_theme.dart';
import '../widgets/app_shell.dart';
import '../widgets/common.dart';

class InviteScreen extends StatefulWidget {
  final String code;
  const InviteScreen({super.key, required this.code});
  @override
  State<InviteScreen> createState() => _InviteScreenState();
}

class _InviteScreenState extends State<InviteScreen> {
  late final Future<Invite?> _invite = context.read<TutoringService>().invite(widget.code);
  bool _busy = false;

  Future<void> _enrol(Invite i) async {
    final l = AppLocalizations.of(context);
    setState(() => _busy = true);
    try {
      await context.read<TutoringService>().accept(i);
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final auth = context.watch<AuthService>();
    final c = context.c;
    return AppShell(
      child: PageBody(
        maxWidth: 560,
        child: FutureBuilder<Invite?>(
          future: _invite,
          builder: (context, snap) {
            if (snap.connectionState != ConnectionState.done) return const Center(child: CircularProgressIndicator());
            final i = snap.data;
            if (i == null) {
              return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(l.inviteNotFound, style: Theme.of(context).textTheme.titleLarge),
                const SizedBox(height: 16),
                const TutorCodeBox(),
                const SizedBox(height: 12),
                TextButton(onPressed: () => context.go('/'), child: Text('← ${l.home}')),
              ]);
            }
            final p = auth.profile;
            final enrolled = p != null && p.tutorUid == i.tutorUid && (i.groupId.isEmpty || p.groups.contains(i.groupId));
            final from = Uri.encodeComponent('/invite/${i.code}');
            return Panel(
              padding: const EdgeInsets.all(28),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Icon(enrolled ? Icons.check_circle_outline : Icons.school_outlined, size: 36, color: enrolled ? c.good : c.accent),
                const SizedBox(height: 12),
                Text(enrolled ? l.inviteDone(i.tutorName) : l.inviteTitle(i.tutorName), style: Theme.of(context).textTheme.headlineSmall),
                if (i.groupName.isNotEmpty) ...[const SizedBox(height: 6), Tag(l.liveForGroup(i.groupName))],
                const SizedBox(height: 10),
                Text(enrolled ? l.inviteDoneBody : l.inviteBody(context.read<AppConfig>().appName), style: TextStyle(color: c.muted, height: 1.45)),
                const SizedBox(height: 20),
                if (auth.isTutor)
                  Text(l.inviteIsTutor, style: TextStyle(color: c.muted))
                else if (enrolled)
                  FilledButton(onPressed: () => context.go('/'), child: Text(l.startLearning))
                else if (p == null)
                  Wrap(spacing: 10, runSpacing: 10, children: [
                    FilledButton(onPressed: () => context.go('/sign-up?from=$from'), child: Text(l.signUp)),
                    OutlinedButton(onPressed: () => context.go('/sign-in?from=$from'), child: Text(l.signIn)),
                  ])
                else ...[
                  if (p.tutorUid.isNotEmpty && p.tutorUid != i.tutorUid) ...[
                    Text(l.inviteSwitch, style: TextStyle(color: c.bad)),
                    const SizedBox(height: 12),
                  ],
                  FilledButton(onPressed: _busy ? null : () => _enrol(i), child: Text(l.enrolWithTutor)),
                ],
              ]),
            );
          },
        ),
      ),
    );
  }
}

/// "I have a tutor: enter the code" (account page).
class TutorCodeBox extends StatefulWidget {
  const TutorCodeBox({super.key});
  @override
  State<TutorCodeBox> createState() => _TutorCodeBoxState();
}

class _TutorCodeBoxState extends State<TutorCodeBox> {
  final _c = TextEditingController();
  String? _error;

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  /// Takes the short code or the whole invitation link.
  Future<void> _open() async {
    final code = LiveService.normalize(_c.text.trim().split('/').last);
    if (code.isEmpty) return;
    final found = await context.read<TutoringService>().invite(code);
    if (!mounted) return;
    if (found == null) return setState(() => _error = AppLocalizations.of(context).inviteNotFound);
    context.go('/invite/$code');
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Expanded(
        child: TextField(
          controller: _c,
          textCapitalization: TextCapitalization.characters,
          decoration: InputDecoration(labelText: l.tutorCode, errorText: _error, isDense: true),
          onSubmitted: (_) => _open(),
        ),
      ),
      const SizedBox(width: 10),
      FilledButton(onPressed: _open, child: Text(l.next)),
    ]);
  }
}
