// Shown instead of a lesson when the student may not open it yet.
//
// Only active when the config has requireAccount (always on with Firebase,
// unless switched off). The tutor always gets in. The server rules
// (firestore.rules) apply the same check, so this is about a friendly
// message, not security.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../data/auth_service.dart';
import '../l10n/app_localizations.dart';
import '../theme/app_theme.dart';
import 'common.dart';

/// Returns a blocking card, or null when the lesson may be opened.
Widget? accessBlock(BuildContext context) {
  final cfg = context.read<AppConfig>();
  final auth = context.watch<AuthService>();
  if (!cfg.requireAccount || auth.isTutor) return null;
  if (!auth.isSignedIn) return const _Locked(signedIn: false);
  final p = auth.profile;
  if (p != null && p.hasAccess(cfg.freeTrialDays)) return null;
  return const _Locked(signedIn: true);
}

class _Locked extends StatelessWidget {
  final bool signedIn;
  const _Locked({required this.signedIn});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final l = AppLocalizations.of(context);
    final from = Uri.encodeComponent(GoRouterState.of(context).uri.toString());
    return PageBody(
      maxWidth: 640,
      child: Panel(
        padding: const EdgeInsets.all(28),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Icon(signedIn ? Icons.hourglass_bottom : Icons.lock_outline, color: context.c.accent, size: 32),
          const SizedBox(height: 14),
          Text(signedIn ? l.accessEnded : l.accessLocked, style: Theme.of(context).textTheme.headlineSmall),
          const SizedBox(height: 8),
          Text(signedIn ? l.accessEndedBody : l.accessLockedBody(cfg.freeTrialDays),
              style: TextStyle(color: context.c.muted, height: 1.45)),
          const SizedBox(height: 20),
          Wrap(spacing: 10, runSpacing: 10, children: [
            if (signedIn)
              FilledButton(onPressed: () => context.go('/access'), child: Text(l.howToPay))
            else ...[
              FilledButton(onPressed: () => context.go('/sign-up?from=$from'), child: Text(l.signUp)),
              OutlinedButton(onPressed: () => context.go('/sign-in?from=$from'), child: Text(l.signIn)),
            ],
          ]),
        ]),
      ),
    );
  }
}
