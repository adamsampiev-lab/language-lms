// Student sign-in and sign-up (one screen, two modes).
//
// Sign-up asks for name, email and password and three ticks: 18 or older,
// terms of use, privacy notice (KVKK / GDPR). The ticks are saved with the
// account (consent version + time) so the tutor can show consent was given.
// "?from=/lesson/…" sends the student back where they were.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/auth_service.dart';
import '../../l10n/app_localizations.dart';
import '../../theme/app_theme.dart';
import '../../widgets/app_shell.dart';
import '../../widgets/common.dart';
import 'account_common.dart';

class AuthScreen extends StatefulWidget {
  final bool signUp;
  final String? from;
  const AuthScreen({super.key, required this.signUp, this.from});

  @override
  State<AuthScreen> createState() => _AuthScreenState();
}

class _AuthScreenState extends State<AuthScreen> {
  final _name = TextEditingController();
  final _email = TextEditingController();
  final _password = TextEditingController();
  bool _adult = false, _terms = false, _privacy = false, _teach = false;
  bool _busy = false;
  String? _error, _info;

  @override
  void dispose() {
    _name.dispose();
    _email.dispose();
    _password.dispose();
    super.dispose();
  }

  String get _back {
    final f = widget.from;
    return (f != null && f.startsWith('/') && !f.startsWith('//')) ? f : '/';
  }

  Future<void> _submit() async {
    final auth = context.read<AuthService>();
    final l = AppLocalizations.of(context);
    setState(() {
      _error = null;
      _info = null;
    });
    if (widget.signUp) {
      if (_name.text.trim().isEmpty) return setState(() => _error = '${l.yourName}: ${l.required}');
      if (!(_adult && _terms && _privacy)) return setState(() => _error = l.consentRequired);
    }
    setState(() => _busy = true);
    try {
      if (widget.signUp) {
        await auth.signUp(name: _name.text.trim(), email: _email.text.trim(), password: _password.text, wantsToTeach: _teach);
      } else {
        await auth.signIn(email: _email.text.trim(), password: _password.text);
      }
      if (mounted) context.go(_back);
    } catch (e) {
      if (mounted) setState(() => _error = authErrorText(l, e));
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  Future<void> _reset() async {
    final l = AppLocalizations.of(context);
    final email = _email.text.trim();
    if (email.isEmpty) return setState(() => _error = l.enterEmailFirst);
    try {
      await context.read<AuthService>().sendPasswordReset(email);
      setState(() {
        _error = null;
        _info = l.resetSent;
      });
    } catch (e) {
      setState(() => _error = authErrorText(l, e));
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    final auth = context.read<AuthService>();
    final up = widget.signUp;
    final from = widget.from == null ? '' : '?from=${Uri.encodeComponent(widget.from!)}';

    Widget tick(bool value, ValueChanged<bool> set, String label, String? link) => Row(children: [
          Checkbox(value: value, onChanged: (v) => setState(() => set(v ?? false))),
          Expanded(child: GestureDetector(onTap: () => setState(() => set(!value)), child: Text(label))),
          if (link != null) TextButton(onPressed: () => context.push(link), child: Text(l.read)),
        ]);

    return AppShell(
      child: NarrowPage(maxWidth: 460, children: [
        Panel(
          padding: const EdgeInsets.all(28),
          child: AutofillGroup(
            child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              Text(up ? l.signUp : l.signIn, style: Theme.of(context).textTheme.headlineSmall),
              const SizedBox(height: 4),
              Text(
                up
                    ? (cfg.freeTrialDays > 0 ? l.signUpSubtitle(cfg.freeTrialDays) : l.signUpSubtitleNoTrial)
                    : l.signInSubtitle,
                style: TextStyle(color: context.c.muted),
              ),
              const SizedBox(height: 20),
              if (up) ...[
                TextField(
                  controller: _name,
                  textCapitalization: TextCapitalization.words,
                  autofillHints: const [AutofillHints.name],
                  decoration: InputDecoration(labelText: l.yourName),
                ),
                const SizedBox(height: 12),
              ],
              TextField(
                controller: _email,
                keyboardType: TextInputType.emailAddress,
                autofillHints: const [AutofillHints.email],
                decoration: InputDecoration(labelText: l.email),
              ),
              const SizedBox(height: 12),
              TextField(
                controller: _password,
                obscureText: true,
                autofillHints: [up ? AutofillHints.newPassword : AutofillHints.password],
                decoration: InputDecoration(labelText: l.password, helperText: up ? l.passwordHint : null),
                onSubmitted: up ? null : (_) => _submit(),
              ),
              if (up) ...[
                const SizedBox(height: 14),
                tick(_adult, (v) => _adult = v, l.consentAdult, null),
                tick(_terms, (v) => _terms = v, l.consentTerms, '/terms'),
                tick(_privacy, (v) => _privacy = v, l.consentPrivacy, '/privacy'),
                const Divider(height: 18),
                tick(_teach, (v) => _teach = v, l.signUpAsTutor, null),
              ],
              if (_error != null) ...[
                const SizedBox(height: 10),
                Text(_error!, style: TextStyle(color: context.c.bad)),
              ],
              if (_info != null) ...[
                const SizedBox(height: 10),
                Text(_info!, style: TextStyle(color: context.c.good)),
              ],
              const SizedBox(height: 18),
              FilledButton(onPressed: _busy ? null : _submit, child: Text(up ? l.signUp : l.signIn)),
              const SizedBox(height: 6),
              if (!up && auth.needsEmail)
                Align(
                  alignment: AlignmentDirectional.centerStart,
                  child: TextButton(onPressed: _reset, child: Text(l.forgotPassword)),
                ),
              TextButton(
                onPressed: () => context.go(up ? '/sign-in$from' : '/sign-up$from'),
                child: Text(up ? l.haveAccount : l.noAccount),
              ),
              if (!auth.needsEmail) ...[
                const SizedBox(height: 8),
                Text(l.demoAccountsNote, style: TextStyle(color: context.c.muted, fontSize: 13)),
              ],
            ]),
          ),
        ),
      ]),
    );
  }
}
