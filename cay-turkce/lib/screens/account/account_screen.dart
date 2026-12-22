// The student's account page: access status, name, data copy (GDPR art. 15
// and 20), delete account (art. 17), sign out, links to the legal texts.

import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/auth_service.dart';
import '../../data/tutoring_service.dart';
import '../../l10n/app_localizations.dart';
import '../../state/app_state.dart';
import '../../theme/app_theme.dart';
import '../../widgets/app_shell.dart';
import '../../widgets/common.dart';
import '../invite_screen.dart' show TutorCodeBox;
import 'account_common.dart';

class AccountScreen extends StatelessWidget {
  const AccountScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    final auth = context.watch<AuthService>();
    final p = auth.profile;

    if (!auth.isSignedIn) {
      // The router normally sends signed-out users to sign-in first.
      return AppShell(child: NarrowPage(children: [Text(l.notFound)]));
    }

    final h = Theme.of(context).textTheme.titleLarge;
    return AppShell(
      child: NarrowPage(children: [
        Text(l.account, style: Theme.of(context).textTheme.headlineMedium),
        const SizedBox(height: 4),
        Text(l.signedInAs(auth.email ?? ''), style: TextStyle(color: context.c.muted)),
        const SizedBox(height: 22),
        if (p != null) ...[
          Panel(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(l.yourAccess, style: h),
              const SizedBox(height: 8),
              Text(_statusText(context, p, cfg.freeTrialDays), style: const TextStyle(fontSize: 17)),
              const SizedBox(height: 14),
              OutlinedButton(onPressed: () => context.go('/access'), child: Text(l.howToPay)),
            ]),
          ),
          const SizedBox(height: 14),
          Panel(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(l.myTutor, style: h),
              const SizedBox(height: 6),
              if (p.tutorUid.isEmpty) ...[
                Text(l.haveTutorHelp, style: TextStyle(color: context.c.muted)),
                const SizedBox(height: 12),
                const TutorCodeBox(),
              ] else ...[
                Text(l.haveTutorNow(context.select<TutoringService, String>((t) => t.card?.name ?? '')),
                    style: const TextStyle(fontSize: 17)),
                for (final g in context.watch<TutoringService>().groups)
                  Padding(padding: const EdgeInsets.only(top: 6), child: Tag(l.liveForGroup(g.name))),
                ExpansionTile(
                  tilePadding: EdgeInsets.zero,
                  shape: const Border(),
                  title: Text(l.otherTutorCode, style: TextStyle(color: context.c.muted, fontSize: 14)),
                  children: const [Padding(padding: EdgeInsets.symmetric(vertical: 8), child: TutorCodeBox())],
                ),
              ],
              const Divider(height: 30),
              Row(children: [
                Expanded(
                  child: Text(p.tutorRequest ? l.tutorRequestSent : l.tutorRequestHelp, style: TextStyle(color: context.c.muted)),
                ),
                const SizedBox(width: 10),
                TextButton(
                  onPressed: () => context.read<AuthService>().requestTutor(!p.tutorRequest),
                  child: Text(p.tutorRequest ? l.cancelRequest : l.iAmTutor),
                ),
              ]),
            ]),
          ),
          const SizedBox(height: 14),
          Panel(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(l.yourName, style: h),
              const SizedBox(height: 6),
              Row(children: [
                Expanded(child: Text(p.name, style: const TextStyle(fontSize: 17))),
                TextButton(onPressed: () => _changeName(context, p.name), child: Text(l.changeName)),
              ]),
            ]),
          ),
          const SizedBox(height: 14),
          Panel(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(l.yourData, style: h),
              const SizedBox(height: 6),
              Text(l.downloadDataHelp, style: TextStyle(color: context.c.muted)),
              const SizedBox(height: 10),
              OutlinedButton(onPressed: () => _showData(context, p), child: Text(l.downloadData)),
              const SizedBox(height: 16),
              Text(l.deleteAccountHelp, style: TextStyle(color: context.c.muted)),
              const SizedBox(height: 10),
              OutlinedButton(
                style: OutlinedButton.styleFrom(foregroundColor: context.c.bad),
                onPressed: () => _delete(context),
                child: Text(l.deleteAccount),
              ),
            ]),
          ),
          const SizedBox(height: 14),
        ],
        Wrap(spacing: 8, runSpacing: 8, children: [
          FilledButton.tonal(
            onPressed: () async {
              await context.read<AuthService>().signOut();
              if (context.mounted) context.go('/');
            },
            child: Text(l.signOut),
          ),
          TextButton(onPressed: () => context.push('/privacy'), child: Text(l.privacyNotice)),
          TextButton(onPressed: () => context.push('/terms'), child: Text(l.termsOfUse)),
        ]),
      ]),
    );
  }

  static String _statusText(BuildContext context, StudentProfile p, int trialDays) {
    final l = AppLocalizations.of(context);
    if (p.paid()) return l.statusPaid(formatDate(context, p.accessUntil!));
    if (p.inTrial(trialDays)) return l.statusTrial(p.daysLeft(trialDays));
    return l.statusNone;
  }

  Future<void> _changeName(BuildContext context, String current) async {
    final l = AppLocalizations.of(context);
    final c = TextEditingController(text: current);
    final name = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(l.changeName),
        content: TextField(controller: c, autofocus: true, decoration: InputDecoration(labelText: l.yourName)),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: Text(l.cancel)),
          FilledButton(onPressed: () => Navigator.pop(ctx, c.text.trim()), child: Text(l.save)),
        ],
      ),
    );
    if (name == null || name.isEmpty || !context.mounted) return;
    await context.read<AuthService>().updateName(name);
    if (context.mounted) toast(context, l.saved);
  }

  void _showData(BuildContext context, StudentProfile p) {
    final l = AppLocalizations.of(context);
    final text = const JsonEncoder.withIndent('  ').convert({
      ...p.toExport(),
      'progress': context.read<AppState>().doneSections.toList(),
      'homework': [
        for (final s in context.read<TutoringService>().submissions)
          {
            'title': s.title,
            'sentAt': s.at?.toIso8601String(),
            'items': [for (final i in s.items) i.toMap()],
            'written': s.written,
            'comment': s.comment,
            'grade': s.grade,
          },
      ],
    });
    showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(l.yourData),
        content: SingleChildScrollView(child: SelectableText(text, style: const TextStyle(fontFamily: 'monospace', fontSize: 13))),
        actions: [
          TextButton(
            onPressed: () {
              Clipboard.setData(ClipboardData(text: text));
              toast(context, l.copied);
            },
            child: Text(l.copy),
          ),
          FilledButton(onPressed: () => Navigator.pop(ctx), child: Text(l.close)),
        ],
      ),
    );
  }

  Future<void> _delete(BuildContext context) async {
    final l = AppLocalizations.of(context);
    final auth = context.read<AuthService>();
    final pw = TextEditingController();
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(l.deleteAccount),
        content: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(auth.needsEmail ? l.deleteAccountConfirm : l.deleteAccountConfirmDemo),
          if (auth.needsEmail) ...[
            const SizedBox(height: 12),
            TextField(controller: pw, obscureText: true, autofocus: true, decoration: InputDecoration(labelText: l.password)),
          ],
        ]),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(l.cancel)),
          FilledButton(
            style: FilledButton.styleFrom(backgroundColor: ctx.c.bad),
            onPressed: () => Navigator.pop(ctx, true),
            child: Text(l.delete),
          ),
        ],
      ),
    );
    if (ok != true || !context.mounted) return;
    try {
      await auth.deleteAccount(password: auth.needsEmail ? pw.text : null);
      if (!context.mounted) return;
      toast(context, l.accountDeleted);
      context.go('/');
    } catch (e) {
      if (context.mounted) toast(context, authErrorText(l, e));
    }
  }
}
