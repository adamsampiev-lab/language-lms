// Frame for Tutor-area pages: a simple top bar with the page title and
// actions, and a centred, width-limited body.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../l10n/app_localizations.dart';
import '../../state/app_state.dart';
import '../../theme/app_theme.dart';
import '../../widgets/brand_mark.dart';
import '../../widgets/common.dart';

class TutorShell extends StatelessWidget {
  final String title;
  final List<Widget> actions;
  final Widget child;
  final VoidCallback? onBack;
  final double maxWidth;

  const TutorShell({
    super.key,
    required this.title,
    required this.child,
    this.actions = const [],
    this.onBack,
    this.maxWidth = 1120,
  });

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final state = context.watch<AppState>();
    final l = AppLocalizations.of(context);
    final phone = Breakpoints.isPhone(context);
    return Scaffold(
      appBar: AppBar(
        titleSpacing: phone ? 4 : 16,
        leading: onBack == null
            ? Padding(padding: const EdgeInsets.all(12), child: const BrandMark(size: 28))
            : IconButton(icon: const Icon(Icons.arrow_back), onPressed: onBack),
        title: Text(title, overflow: TextOverflow.ellipsis, style: Theme.of(context).textTheme.titleLarge?.copyWith(fontSize: 19)),
        bottom: PreferredSize(
          preferredSize: const Size.fromHeight(1),
          child: Container(height: 1, color: context.c.line),
        ),
        actions: [
          ...actions,
          if (cfg.uiLanguages.length > 1)
            PopupMenuButton<String>(
              tooltip: l.language,
              icon: const Icon(Icons.translate),
              onSelected: state.setUiLang,
              itemBuilder: (_) => [
                for (final u in cfg.uiLanguages) CheckedPopupMenuItem(value: u.code, checked: u.code == state.uiLang, child: Text(u.label)),
              ],
            ),
          const SizedBox(width: 8),
        ],
      ),
      body: SingleChildScrollView(child: PageBody(maxWidth: maxWidth, child: child)),
    );
  }
}

/// Go to the student view of the app.
void openStudentView(BuildContext context) => context.go('/');
