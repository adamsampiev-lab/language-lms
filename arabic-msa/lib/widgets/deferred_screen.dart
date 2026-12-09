// Shows a screen from a deferred library once the library has loaded.

import 'package:flutter/material.dart';

import '../l10n/app_localizations.dart';
import 'app_shell.dart';

class DeferredScreen extends StatefulWidget {
  /// The deferred import's `loadLibrary`.
  final Future<void> Function() load;
  final Widget Function() builder;
  const DeferredScreen({super.key, required this.load, required this.builder});

  @override
  State<DeferredScreen> createState() => _DeferredScreenState();
}

class _DeferredScreenState extends State<DeferredScreen> {
  late final Future<void> _loaded = widget.load();

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<void>(
      future: _loaded,
      builder: (context, snap) {
        if (snap.connectionState == ConnectionState.done && !snap.hasError) return widget.builder();
        if (snap.hasError) {
          return AppShell(child: Center(child: Padding(padding: const EdgeInsets.all(40), child: Text(AppLocalizations.of(context).errUnknown))));
        }
        return const AppShell(child: Center(child: Padding(padding: EdgeInsets.all(40), child: CircularProgressIndicator())));
      },
    );
  }
}
