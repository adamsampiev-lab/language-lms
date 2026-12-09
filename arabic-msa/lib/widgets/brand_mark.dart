// The app's logo mark, shown in the top bar and on the home hero.
//
// CUSTOMISE PER TUTOR: replace this widget with the tutor's logo (an image
// in assets, or a CustomPainter like the tea glass in Çay & Türkçe).

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../theme/app_theme.dart';

class BrandMark extends StatelessWidget {
  final double size;
  const BrandMark({super.key, this.size = 32});

  @override
  Widget build(BuildContext context) {
    final name = context.read<AppConfig>().appName;
    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(color: context.c.accent, borderRadius: BorderRadius.circular(size / 4)),
      alignment: Alignment.center,
      child: Text(
        name.isEmpty ? '?' : name.characters.first.toUpperCase(),
        style: TextStyle(color: context.c.onAccent, fontWeight: FontWeight.w700, fontSize: size * 0.5),
      ),
    );
  }
}

/// Large illustration for the right side of the home hero.
class BrandHeroArt extends StatelessWidget {
  final double size;
  const BrandHeroArt({super.key, this.size = 140});

  @override
  Widget build(BuildContext context) => BrandMark(size: size);
}
