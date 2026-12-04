// Çay & Türkçe logo: a tulip tea glass whose steam is a speech bubble.
// Drawn in code (from the design preview's SVG), so it follows the light
// and dark colours automatically and stays sharp at any size.

import 'package:flutter/material.dart';

import '../theme/app_theme.dart';

class BrandMark extends StatelessWidget {
  final double size;
  const BrandMark({super.key, this.size = 32});

  @override
  Widget build(BuildContext context) {
    final dark = Theme.of(context).brightness == Brightness.dark;
    return CustomPaint(
      size: Size.square(size),
      painter: TeaGlassPainter(
        glass: context.c.accent,
        bubble: dark ? const Color(0xFFF2EFED) : const Color(0xFFD6D1CE),
        dots: context.c.heroBlock,
      ),
    );
  }
}

/// Large version for the dark angled block on the home page.
class BrandHeroArt extends StatelessWidget {
  final double size;
  const BrandHeroArt({super.key, this.size = 140});

  @override
  Widget build(BuildContext context) => CustomPaint(
        size: Size.square(size),
        painter: TeaGlassPainter(
          glass: context.c.accent,
          bubble: const Color(0xFFD6D1CE),
          dots: context.c.heroBlock,
        ),
      );
}

class TeaGlassPainter extends CustomPainter {
  final Color glass, bubble, dots;
  TeaGlassPainter({required this.glass, required this.bubble, required this.dots});

  @override
  void paint(Canvas canvas, Size size) {
    // Artwork is on a 64 × 64 grid.
    canvas.scale(size.width / 64, size.height / 64);
    const r = Radius.circular(6);

    // Speech-bubble steam.
    final steam = Path()
      ..moveTo(34, 4)
      ..lineTo(50, 4)
      ..arcToPoint(const Offset(56, 10), radius: r)
      ..lineTo(56, 16)
      ..arcToPoint(const Offset(50, 22), radius: r)
      ..lineTo(42, 22)
      ..lineTo(37, 27)
      ..lineTo(37, 22)
      ..lineTo(34, 22)
      ..arcToPoint(const Offset(28, 16), radius: r)
      ..lineTo(28, 10)
      ..arcToPoint(const Offset(34, 4), radius: r)
      ..close();
    canvas.drawPath(steam, Paint()..color = bubble);
    final dot = Paint()..color = dots;
    for (final x in [37.0, 42.0, 47.0]) {
      canvas.drawCircle(Offset(x, 13), 1.8, dot);
    }

    // Tulip-shaped tea glass.
    final body = Path()
      ..moveTo(17, 24)
      ..lineTo(39, 24)
      ..cubicTo(39, 29, 36, 32, 36, 36)
      ..cubicTo(36, 40, 40, 43, 40, 49)
      ..cubicTo(40, 53, 37, 56, 33, 56)
      ..lineTo(23, 56)
      ..cubicTo(19, 56, 16, 53, 16, 49)
      ..cubicTo(16, 43, 20, 40, 20, 36)
      ..cubicTo(20, 32, 17, 29, 17, 24)
      ..close();
    canvas.drawPath(body, Paint()..color = glass);

    // Tea level shading.
    final shade = Path()
      ..moveTo(19, 30)
      ..lineTo(37, 30)
      ..cubicTo(36, 32, 35.5, 34, 35.5, 36)
      ..cubicTo(35.5, 39, 39.5, 42, 39.5, 48)
      ..lineTo(16.5, 48)
      ..cubicTo(16.5, 42, 20.5, 39, 20.5, 36)
      ..cubicTo(20.5, 34, 20, 32, 19, 30)
      ..close();
    canvas.drawPath(shade, Paint()..color = const Color(0x38000000));

    // Saucer.
    canvas.drawRRect(
      RRect.fromRectAndRadius(const Rect.fromLTWH(11, 57, 34, 3.5), const Radius.circular(1.75)),
      Paint()..color = bubble,
    );
  }

  @override
  bool shouldRepaint(TeaGlassPainter old) => old.glass != glass || old.bubble != bubble || old.dots != dots;
}
