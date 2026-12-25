// Shows a screen from a deferred library once the library has loaded.

import 'package:flutter/material.dart';

import 'app_shell.dart';
import 'offline_notice.dart';

/// A deferred library: loaded once, tried again after a failure.
class DeferredPart {
  /// The deferred import's `loadLibrary`.
  final Future<void> Function() _load;
  DeferredPart(this._load);

  bool _loaded = false;
  bool get loaded => _loaded;

  Future<void>? _running;
  Future<void> load() => _running ??= _load().then((_) => _loaded = true).whenComplete(() => _running = null);
}

class DeferredScreen extends StatefulWidget {
  final DeferredPart part;
  final Widget Function() builder;
  const DeferredScreen(this.part, this.builder, {super.key});

  @override
  State<DeferredScreen> createState() => _DeferredScreenState();
}

class _DeferredScreenState extends State<DeferredScreen> {
  bool _failed = false;

  @override
  void initState() {
    super.initState();
    if (!widget.part.loaded) _load();
  }

  Future<void> _load() async {
    var failed = false;
    try {
      await widget.part.load();
    } catch (e) {
      debugPrint('page: $e');
      failed = true;
    }
    if (mounted) setState(() => _failed = failed);
  }

  @override
  Widget build(BuildContext context) {
    if (widget.part.loaded) return widget.builder();
    return AppShell(
      child: Padding(
        padding: const EdgeInsets.all(40),
        child: _failed ? OfflineNotice(onRetry: _load) : const Center(child: CircularProgressIndicator()),
      ),
    );
  }
}
