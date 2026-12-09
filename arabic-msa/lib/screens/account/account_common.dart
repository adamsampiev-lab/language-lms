// Small helpers shared by the account, access and tutor student screens.

import 'package:flutter/material.dart';
import 'package:intl/intl.dart';
import 'package:provider/provider.dart';

import '../../data/auth_service.dart';
import '../../l10n/app_localizations.dart';
import '../../state/app_state.dart';

/// Turns an AuthFailure code into a translated sentence.
String authErrorText(AppLocalizations l, Object e) {
  final code = e is AuthFailure ? e.code : 'unknown';
  return switch (code) {
    'wrong-password' => l.wrongPassword,
    'email-in-use' => l.errEmailInUse,
    'weak-password' => l.errWeakPassword,
    'invalid-email' => l.errInvalidEmail,
    'not-a-tutor' => l.notATutor,
    'requires-recent-login' => l.errRecentLogin,
    'network' => l.errNetwork,
    _ => l.errUnknown,
  };
}

/// A date in the interface language, e.g. "4 Ara 2026" / "Dec 4, 2026".
String formatDate(BuildContext context, DateTime d) =>
    DateFormat.yMMMd(context.read<AppState>().uiLang).format(d.toLocal());

/// Narrow centred column used by the account screens.
class NarrowPage extends StatelessWidget {
  final List<Widget> children;
  final double maxWidth;
  const NarrowPage({super.key, required this.children, this.maxWidth = 560});

  @override
  Widget build(BuildContext context) => Align(
        alignment: Alignment.topCenter,
        child: ConstrainedBox(
          constraints: BoxConstraints(maxWidth: maxWidth),
          child: Padding(
            padding: const EdgeInsets.fromLTRB(16, 28, 16, 48),
            child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: children),
          ),
        ),
      );
}
