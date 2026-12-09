// Joining a live class: /join/K7M2QX, or the code box on the home page.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../data/live_service.dart';
import '../l10n/app_localizations.dart';
import '../theme/app_theme.dart';
import '../widgets/app_shell.dart';
import '../widgets/common.dart';

class JoinScreen extends StatefulWidget {
  final String code;
  const JoinScreen({super.key, required this.code});
  @override
  State<JoinScreen> createState() => _JoinScreenState();
}

class _JoinScreenState extends State<JoinScreen> {
  bool _failed = false;

  @override
  void initState() {
    super.initState();
    // On success the app follows the tutor and navigates by itself.
    context.read<LiveService>().join(widget.code).then((ok) {
      if (!ok && mounted) setState(() => _failed = true);
    });
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return AppShell(
      child: PageBody(
        maxWidth: 560,
        child: _failed
            ? Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(l.liveNotFound, style: Theme.of(context).textTheme.titleLarge),
                const SizedBox(height: 16),
                const JoinCodeBox(),
                const SizedBox(height: 12),
                TextButton(onPressed: () => context.go('/'), child: Text('← ${l.home}')),
              ])
            : const Center(child: CircularProgressIndicator()),
      ),
    );
  }
}

/// "Join with a class code" box for the home page (live-class mode).
class JoinCodeBox extends StatefulWidget {
  const JoinCodeBox({super.key});
  @override
  State<JoinCodeBox> createState() => _JoinCodeBoxState();
}

class _JoinCodeBoxState extends State<JoinCodeBox> {
  final _c = TextEditingController();
  bool _busy = false;

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  Future<void> _join() async {
    final l = AppLocalizations.of(context);
    if (LiveService.normalize(_c.text).isEmpty) return;
    setState(() => _busy = true);
    final ok = await context.read<LiveService>().join(_c.text);
    if (!mounted) return;
    setState(() => _busy = false);
    if (!ok) toast(context, l.liveNotFound);
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final demo = !context.read<AppConfig>().usesFirebase;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(l.joinWithCode, style: const TextStyle(fontWeight: FontWeight.w600)),
      const SizedBox(height: 8),
      Row(children: [
        SizedBox(
          width: 170,
          child: TextField(
            controller: _c,
            textCapitalization: TextCapitalization.characters,
            style: const TextStyle(letterSpacing: 2, fontWeight: FontWeight.w600),
            decoration: InputDecoration(hintText: l.classCode, isDense: true),
            onSubmitted: (_) => _join(),
          ),
        ),
        const SizedBox(width: 10),
        FilledButton(onPressed: _busy ? null : _join, child: Text(l.join)),
      ]),
      if (demo) ...[
        const SizedBox(height: 6),
        Text(l.liveDemoNote, style: TextStyle(color: context.c.muted, fontSize: 12.5)),
      ],
    ]);
  }
}
