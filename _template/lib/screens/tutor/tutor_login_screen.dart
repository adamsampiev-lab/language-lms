// Tutor sign-in. Demo mode asks only for the demo password.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/auth_service.dart';
import '../../l10n/app_localizations.dart';
import '../../theme/app_theme.dart';
import '../../widgets/app_shell.dart' show AppNameText;
import '../../widgets/brand_mark.dart';
import '../../widgets/common.dart';

class TutorLoginScreen extends StatefulWidget {
  const TutorLoginScreen({super.key});
  @override
  State<TutorLoginScreen> createState() => _TutorLoginScreenState();
}

class _TutorLoginScreenState extends State<TutorLoginScreen> {
  final _email = TextEditingController();
  final _password = TextEditingController();
  String? _error;
  bool _busy = false;

  @override
  void dispose() {
    _email.dispose();
    _password.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    final auth = context.read<AuthService>();
    final l = AppLocalizations.of(context);
    setState(() {
      _busy = true;
      _error = null;
    });
    try {
      await auth.signInTutor(email: _email.text.trim(), password: _password.text);
      if (mounted) context.go('/tutor');
    } on AuthFailure catch (e) {
      setState(() => _error = e.message == 'not-a-tutor' ? l.notATutor : l.wrongPassword);
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final auth = context.read<AuthService>();
    final l = AppLocalizations.of(context);
    return Scaffold(
      body: Center(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(16),
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 420),
            child: Panel(
              padding: const EdgeInsets.all(28),
              child: AutofillGroup(
                child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                  Row(children: [
                    const BrandMark(size: 36),
                    const SizedBox(width: 10),
                    AppNameText(cfg.appName, fontSize: 20),
                  ]),
                  const SizedBox(height: 24),
                  Text(l.tutorSignIn, style: Theme.of(context).textTheme.headlineSmall),
                  const SizedBox(height: 18),
                  if (auth.needsEmail) ...[
                    TextField(
                      controller: _email,
                      keyboardType: TextInputType.emailAddress,
                      autofillHints: const [AutofillHints.email],
                      decoration: InputDecoration(labelText: l.email),
                    ),
                    const SizedBox(height: 12),
                  ],
                  TextField(
                    controller: _password,
                    obscureText: true,
                    autofillHints: const [AutofillHints.password],
                    decoration: InputDecoration(labelText: l.password),
                    onSubmitted: (_) => _submit(),
                  ),
                  if (_error != null) ...[
                    const SizedBox(height: 10),
                    Text(_error!, style: TextStyle(color: context.c.bad)),
                  ],
                  const SizedBox(height: 18),
                  FilledButton(onPressed: _busy ? null : _submit, child: Text(l.signIn)),
                  const SizedBox(height: 8),
                  TextButton(onPressed: () => context.go('/'), child: Text('← ${l.home}')),
                  if (!auth.needsEmail) ...[
                    const SizedBox(height: 12),
                    Text('${l.demoModeNote}\n${l.demoPasswordHint(cfg.demoTutorPassword)}',
                        style: TextStyle(color: context.c.muted, fontSize: 13, height: 1.4)),
                  ],
                ]),
              ),
            ),
          ),
        ),
      ),
    );
  }
}
