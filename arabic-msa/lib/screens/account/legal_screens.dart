// Privacy notice, terms of use, and the "we updated our terms" screen.
//
// The texts live in assets/config/legal.json (EN/TR drafts, placeholders
// {appName} {tutorName} {contact} {version}). Have a lawyer check them
// before launch, and bump consentVersion in auth_service.dart whenever they
// change: everyone is then asked to accept again.

import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart' show rootBundle;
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

Map<String, dynamic>? _legalCache;

Future<String> legalText(AppConfig cfg, String which, String lang) async {
  _legalCache ??= jsonDecode(await rootBundle.loadString('assets/config/legal.json')) as Map<String, dynamic>;
  return tx(_legalCache![which], lang)
      .replaceAll('{appName}', cfg.appName)
      .replaceAll('{tutorName}', cfg.tutorName.isEmpty ? cfg.appName : cfg.tutorName)
      .replaceAll('{contact}', cfg.privacyContact.isEmpty ? '—' : cfg.privacyContact)
      .replaceAll('{version}', consentVersion);
}

class LegalScreen extends StatelessWidget {
  final String which; // "privacy" | "terms"
  const LegalScreen({super.key, required this.which});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    return AppShell(
      child: NarrowPage(maxWidth: 720, children: [
        Tag(l.legalDraftNote),
        const SizedBox(height: 14),
        FutureBuilder<String>(
          future: legalText(cfg, which, lang),
          builder: (context, snap) => snap.hasData ? LegalText(snap.data!) : const LinearProgressIndicator(),
        ),
      ]),
    );
  }
}

/// Renders the tiny markup used in legal.json: "# " / "## " headings,
/// "- " bullets, everything else paragraphs.
class LegalText extends StatelessWidget {
  final String text;
  const LegalText(this.text, {super.key});

  @override
  Widget build(BuildContext context) {
    final t = Theme.of(context).textTheme;
    final body = TextStyle(fontSize: 15.5, height: 1.55, color: context.c.ink);
    return SelectionArea(
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        for (final line in text.split('\n'))
          if (line.startsWith('# '))
            Padding(padding: const EdgeInsets.only(bottom: 10), child: Text(line.substring(2), style: t.headlineMedium))
          else if (line.startsWith('## '))
            Padding(padding: const EdgeInsets.only(top: 18, bottom: 6), child: Text(line.substring(3), style: t.titleLarge))
          else if (line.startsWith('- '))
            Padding(
              padding: const EdgeInsetsDirectional.only(start: 8, bottom: 4),
              child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text('•  ', style: body),
                Expanded(child: Text(line.substring(2), style: body)),
              ]),
            )
          else if (line.trim().isNotEmpty)
            Padding(padding: const EdgeInsets.only(bottom: 8), child: Text(line, style: body)),
      ]),
    );
  }
}

/// Shown after sign-in when the student accepted an older version of the
/// texts. The router sends them here until they accept.
class ConsentScreen extends StatefulWidget {
  final String? from;
  const ConsentScreen({super.key, this.from});
  @override
  State<ConsentScreen> createState() => _ConsentScreenState();
}

class _ConsentScreenState extends State<ConsentScreen> {
  bool _terms = false, _privacy = false, _busy = false;

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    Widget tick(bool v, ValueChanged<bool> set, String label, String link) => Row(children: [
          Checkbox(value: v, onChanged: (x) => setState(() => set(x ?? false))),
          Expanded(child: Text(label)),
          TextButton(onPressed: () => context.push(link), child: Text(l.read)),
        ]);
    return AppShell(
      child: NarrowPage(maxWidth: 520, children: [
        Panel(
          padding: const EdgeInsets.all(28),
          child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            Text(l.consentUpdatedTitle, style: Theme.of(context).textTheme.headlineSmall),
            const SizedBox(height: 8),
            Text(l.consentUpdatedBody, style: TextStyle(color: context.c.muted)),
            const SizedBox(height: 14),
            tick(_terms, (v) => _terms = v, l.consentTerms, '/terms'),
            tick(_privacy, (v) => _privacy = v, l.consentPrivacy, '/privacy'),
            const SizedBox(height: 16),
            FilledButton(
              onPressed: (_terms && _privacy && !_busy)
                  ? () async {
                      setState(() => _busy = true);
                      await context.read<AuthService>().acceptCurrentConsent();
                      if (!context.mounted) return;
                      final f = widget.from;
                      context.go(f != null && f.startsWith('/') && !f.startsWith('//') ? f : '/');
                    }
                  : null,
              child: Text(l.acceptAndContinue),
            ),
            const SizedBox(height: 6),
            TextButton(
              onPressed: () async {
                await context.read<AuthService>().signOut();
                if (context.mounted) context.go('/');
              },
              child: Text(l.signOut),
            ),
          ]),
        ),
      ]),
    );
  }
}
