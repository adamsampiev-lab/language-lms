// Shown in place of a part of the page that can't be drawn (Flutter's own
// is a grey box without a word).

import 'package:flutter/material.dart';

import '../l10n/app_localizations.dart';

class BrokenPart extends StatelessWidget {
  final Object error;
  const BrokenPart({super.key, required this.error});

  @override
  Widget build(BuildContext context) {
    final l = Localizations.of<AppLocalizations>(context, AppLocalizations);
    var detail = '$error'.split('\n').first;
    if (detail.length > 200) detail = '${detail.substring(0, 200)}…';
    return Directionality(
      textDirection: Directionality.maybeOf(context) ?? TextDirection.ltr,
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Text(
          '${l?.partBroken ?? 'This part can\'t be shown.'}\n\n$detail',
          style: const TextStyle(color: Color(0xFF8A8078), fontSize: 14, height: 1.45, decoration: TextDecoration.none),
        ),
      ),
    );
  }
}
