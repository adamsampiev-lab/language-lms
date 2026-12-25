// The Back button of the top bar, the same on every page.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../data/content_repository.dart';
import '../l10n/app_localizations.dart';
import '../theme/app_theme.dart';
import '../utils/page_history.dart';

String? _backPath(BuildContext context) {
  final repo = context.read<ContentRepository>();
  return pageHistory.back(
    unitOfLesson: (id) => repo.units.where((u) => u.lessonIds.contains(id)).firstOrNull?.id,
    levelOfUnit: (id) => repo.unitById(id)?.level,
  );
}

/// Opens the page the person came from, or the page above this one.
void goBack(BuildContext context) => context.go(_backPath(context) ?? '/');

class BackArrow extends StatelessWidget {
  /// Used instead of [goBack], e.g. to ask about unsaved changes first.
  final VoidCallback? onBack;

  /// Shown on Home, where there is nothing to go back to.
  final Widget? otherwise;
  const BackArrow({super.key, this.onBack, this.otherwise});

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: pageHistory,
      builder: (context, _) {
        if (_backPath(context) == null) return otherwise ?? const SizedBox.shrink();
        return IconButton(
          tooltip: AppLocalizations.of(context).back,
          icon: Icon(Icons.arrow_back, color: context.c.ink),
          onPressed: onBack ?? () => goBack(context),
        );
      },
    );
  }
}
