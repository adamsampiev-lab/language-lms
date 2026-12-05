// How to pay: price, bank details (EFT / havale) and an "I've paid" button.
//
// There is no card payment: the student transfers the money, taps "I've
// paid", and the tutor sees the notice on the Students page and switches
// access on. Bank details come from "payment" in app_config.json.

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/auth_service.dart';
import '../../l10n/app_localizations.dart';
import '../../state/app_state.dart';
import '../../theme/app_theme.dart';
import '../../utils/localized.dart';
import '../../widgets/app_shell.dart';
import '../../widgets/common.dart';
import 'account_common.dart';

class AccessScreen extends StatefulWidget {
  const AccessScreen({super.key});
  @override
  State<AccessScreen> createState() => _AccessScreenState();
}

class _AccessScreenState extends State<AccessScreen> {
  final _note = TextEditingController();
  bool _busy = false;

  @override
  void dispose() {
    _note.dispose();
    super.dispose();
  }

  Future<void> _sendNotice() async {
    final l = AppLocalizations.of(context);
    setState(() => _busy = true);
    try {
      await context.read<AuthService>().sendPaymentNotice(_note.text.trim());
      _note.clear();
      if (mounted) toast(context, l.paymentNoticeSent);
    } catch (e) {
      if (mounted) toast(context, l.errUnknown);
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final auth = context.watch<AuthService>();
    final pay = cfg.payment;
    final p = auth.profile;
    final hasBank = pay.iban.isNotEmpty;
    final h = Theme.of(context).textTheme.titleLarge;

    Widget detail(String label, String value, {bool copy = false}) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 6),
          child: Row(crossAxisAlignment: CrossAxisAlignment.center, children: [
            SizedBox(width: 130, child: Text(label, style: TextStyle(color: context.c.muted))),
            Expanded(child: SelectableText(value, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w600))),
            if (copy)
              IconButton(
                tooltip: l.copy,
                icon: const Icon(Icons.copy, size: 18),
                onPressed: () {
                  Clipboard.setData(ClipboardData(text: value.replaceAll(' ', '')));
                  toast(context, l.copied);
                },
              ),
          ]),
        );

    return AppShell(
      child: NarrowPage(children: [
        Text(l.getAccess, style: Theme.of(context).textTheme.headlineMedium),
        const SizedBox(height: 18),
        if (p != null) ...[
          Panel(
            color: context.c.accentSoft,
            borderColor: Colors.transparent,
            child: Text(
              p.paid()
                  ? l.statusPaid(formatDate(context, p.accessUntil!))
                  : p.inTrial(cfg.freeTrialDays)
                      ? l.statusTrial(p.daysLeft(cfg.freeTrialDays))
                      : l.statusNone,
              style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w600),
            ),
          ),
          const SizedBox(height: 14),
        ],
        Panel(
          child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            Text(l.howToPay, style: h),
            const SizedBox(height: 10),
            if (tx(pay.price, lang).isNotEmpty) detail(l.price, tx(pay.price, lang)),
            if (hasBank) ...[
              if (pay.bankName.isNotEmpty) detail(l.bankName, pay.bankName),
              if (pay.accountHolder.isNotEmpty) detail(l.accountHolder, pay.accountHolder, copy: true),
              detail(l.iban, pay.iban, copy: true),
              const SizedBox(height: 8),
              if (auth.email != null && auth.needsEmail)
                Text(l.paymentReference(auth.email!), style: TextStyle(color: context.c.ink)),
              if (tx(pay.note, lang).isNotEmpty) ...[
                const SizedBox(height: 8),
                Text(tx(pay.note, lang), style: TextStyle(color: context.c.muted, height: 1.45)),
              ],
            ] else
              Text(l.bankDetailsMissing, style: TextStyle(color: context.c.muted)),
          ]),
        ),
        const SizedBox(height: 14),
        Panel(
          child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            Text(l.iHavePaid, style: h),
            const SizedBox(height: 10),
            if (!auth.isSignedIn || p == null) ...[
              Text(l.signInToPay, style: TextStyle(color: context.c.muted)),
              const SizedBox(height: 12),
              Align(
                alignment: AlignmentDirectional.centerStart,
                child: FilledButton(onPressed: () => context.go('/sign-in?from=/access'), child: Text(l.signIn)),
              ),
            ] else ...[
              if (p.paymentNoticeAt != null) ...[
                Text(l.paymentNoticeSentAt(formatDate(context, p.paymentNoticeAt!)),
                    style: TextStyle(color: context.c.good)),
                const SizedBox(height: 10),
              ],
              TextField(controller: _note, maxLines: 2, decoration: InputDecoration(labelText: l.paymentNoteHint)),
              const SizedBox(height: 12),
              Align(
                alignment: AlignmentDirectional.centerStart,
                child: FilledButton(onPressed: _busy ? null : _sendNotice, child: Text(l.iHavePaid)),
              ),
            ],
          ]),
        ),
      ]),
    );
  }
}
