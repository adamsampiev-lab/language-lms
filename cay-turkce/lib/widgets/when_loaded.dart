// Pages that need the list of units wait for it here. The app itself starts
// without waiting, so the home page is on screen sooner.

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../data/content_repository.dart';
import '../utils/online.dart';
import 'app_shell.dart';
import 'offline_notice.dart';

class WhenLoaded extends StatelessWidget {
  final Widget child;
  const WhenLoaded({super.key, required this.child});

  @override
  Widget build(BuildContext context) {
    if (context.select<ContentRepository, bool>((r) => r.ready)) return child;
    return AppShell(
      child: Padding(
        padding: const EdgeInsets.all(40),
        child: isOnline ? const Center(child: CircularProgressIndicator()) : const OfflineNotice(),
      ),
    );
  }
}
