// "No internet connection" in place of content that could not be loaded.
// It tries again by itself: when the browser reports a connection and every
// few seconds. ContentRepository.refresh makes the open page load again.

import 'dart:async';

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../data/content_repository.dart';
import '../l10n/app_localizations.dart';
import '../theme/app_theme.dart';
import '../utils/online.dart';
import 'common.dart';

class OfflineNotice extends StatefulWidget {
  /// What "Try again" does, if not loading the page's content again.
  final VoidCallback? onRetry;
  const OfflineNotice({super.key, this.onRetry});
  @override
  State<OfflineNotice> createState() => _OfflineNoticeState();
}

class _OfflineNoticeState extends State<OfflineNotice> {
  late final _repo = context.read<ContentRepository>();
  late final Timer _again;
  late final void Function() _stop;

  @override
  void initState() {
    super.initState();
    _stop = onBackOnline(_retry);
    _again = Timer.periodic(const Duration(seconds: 6), (_) => isOnline ? _retry() : null);
  }

  void _retry() => widget.onRetry == null ? _repo.refresh() : widget.onRetry!();

  @override
  void dispose() {
    _stop();
    _again.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Center(
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 480),
        child: Panel(
          padding: const EdgeInsets.all(28),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisSize: MainAxisSize.min, children: [
            Icon(Icons.wifi_off, color: context.c.accent, size: 32),
            const SizedBox(height: 14),
            Text(l.offlineTitle, style: Theme.of(context).textTheme.headlineSmall),
            const SizedBox(height: 8),
            Text(l.offlineBody, style: TextStyle(color: context.c.muted, height: 1.45)),
            const SizedBox(height: 20),
            FilledButton.icon(icon: const Icon(Icons.refresh, size: 18), label: Text(l.retry), onPressed: _retry),
          ]),
        ),
      ),
    );
  }
}
