// A level (e.g. A1): the list of its units.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../data/content_repository.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../utils/target_text.dart';
import '../widgets/app_shell.dart';
import '../widgets/common.dart';

class LevelScreen extends StatelessWidget {
  final String levelId;
  const LevelScreen({super.key, required this.levelId});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final repo = context.watch<ContentRepository>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final level = cfg.levelById(levelId);
    final units = repo.unitsOfLevel(levelId);
    final target = cfg.targetLanguageCode;

    return AppShell(
      child: PageBody(
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Breadcrumbs([(l.home, () => context.go('/')), (levelId, null)]),
          const SizedBox(height: 18),
          Text('$levelId · ${tx(level?.name, lang)}', style: Theme.of(context).textTheme.displaySmall),
          const SizedBox(height: 24),
          if (units.isEmpty) Text(l.noLessonsYet, style: TextStyle(color: context.c.muted)),
          LayoutBuilder(builder: (context, box) {
            final cols = box.maxWidth >= 900 ? 2 : 1;
            const gap = 14.0;
            final w = (box.maxWidth - gap * (cols - 1)) / cols;
            return Wrap(spacing: gap, runSpacing: gap, children: [
              for (final u in units)
                SizedBox(
                  width: w,
                  child: Panel(
                    onTap: () => context.go('/unit/${u.id}'),
                    child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      Eyebrow('$levelId · ${l.unitN(u.number)}'),
                      const SizedBox(height: 6),
                      AutoText(tx(u.title, target), style: Theme.of(context).textTheme.titleLarge),
                      if (txExact(u.title, lang).isNotEmpty && lang != target)
                        Text(txExact(u.title, lang), style: TextStyle(color: context.c.muted)),
                      const SizedBox(height: 10),
                      Text(tx(u.summary, lang), style: TextStyle(color: context.c.muted, height: 1.4)),
                      const SizedBox(height: 12),
                      Text('${u.lessonIds.length} ${l.lessons.toLowerCase()} →',
                          style: TextStyle(color: context.c.accent, fontWeight: FontWeight.w600)),
                    ]),
                  ),
                ),
            ]);
          }),
        ]),
      ),
    );
  }
}
