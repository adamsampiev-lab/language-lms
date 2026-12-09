// Builds the Material theme from the colours and fonts in app_config.json.
//
// Widgets read the extra brand colours through `context.c` (see AppColors),
// e.g. `context.c.accent`, `context.c.surface2`.

import 'package:flutter/material.dart';

import '../config/app_config.dart';

/// Brand colours that Material's ColorScheme has no slot for.
class AppColors extends ThemeExtension<AppColors> {
  final Palette p;
  const AppColors(this.p);

  Color get bg => p.bg;
  Color get surface => p.surface;
  Color get surface2 => p.surface2;
  Color get ink => p.ink;
  Color get muted => p.muted;
  Color get line => p.line;
  Color get accent => p.accent;
  Color get onAccent => p.onAccent;
  Color get accentSoft => p.accentSoft;
  Color get heroBlock => p.heroBlock;
  Color get good => p.good;
  Color get bad => p.bad;

  @override
  AppColors copyWith() => this;

  @override
  AppColors lerp(AppColors? other, double t) => t < 0.5 ? this : (other ?? this);
}

extension AppColorsX on BuildContext {
  AppColors get c => Theme.of(this).extension<AppColors>()!;
}

class AppTheme {
  static ThemeData build(AppConfig config, Brightness brightness) {
    final p = brightness == Brightness.light ? config.light : config.dark;
    final scheme = ColorScheme(
      brightness: brightness,
      primary: p.accent,
      onPrimary: p.onAccent,
      secondary: p.heroBlock,
      onSecondary: Colors.white,
      error: p.bad,
      onError: Colors.white,
      surface: p.surface,
      onSurface: p.ink,
      surfaceContainerHighest: p.surface2,
      outline: p.line,
      outlineVariant: p.line,
    );

    // Fonts are bundled in assets/fonts and declared in pubspec.yaml.
    final body = ThemeData(brightness: brightness)
        .textTheme
        .apply(
            bodyColor: p.ink, displayColor: p.ink, fontFamily: config.bodyFont, fontFamilyFallback: config.fontFallback);
    TextStyle display(TextStyle? s) => (s ?? const TextStyle())
        .copyWith(fontFamily: config.displayFont, fontFamilyFallback: config.fontFallback, fontWeight: FontWeight.w700, color: p.ink, letterSpacing: -0.5);
    final text = body.copyWith(
      displayLarge: display(body.displayLarge),
      displayMedium: display(body.displayMedium),
      displaySmall: display(body.displaySmall),
      headlineLarge: display(body.headlineLarge),
      headlineMedium: display(body.headlineMedium),
      headlineSmall: display(body.headlineSmall),
      titleLarge: display(body.titleLarge),
    );

    const radius = BorderRadius.all(Radius.circular(14));
    return ThemeData(
      useMaterial3: true,
      colorScheme: scheme,
      brightness: brightness,
      scaffoldBackgroundColor: p.bg,
      fontFamily: config.bodyFont,
      fontFamilyFallback: config.fontFallback,
      textTheme: text,
      extensions: [AppColors(p)],
      dividerColor: p.line,
      appBarTheme: AppBarTheme(
        backgroundColor: p.surface,
        foregroundColor: p.ink,
        elevation: 0,
        scrolledUnderElevation: 0,
        surfaceTintColor: Colors.transparent,
      ),
      cardTheme: CardThemeData(
        color: p.surface,
        elevation: 0,
        margin: EdgeInsets.zero,
        shape: RoundedRectangleBorder(borderRadius: radius, side: BorderSide(color: p.line)),
      ),
      filledButtonTheme: FilledButtonThemeData(
        style: FilledButton.styleFrom(
          backgroundColor: p.accent,
          foregroundColor: p.onAccent,
          shape: const StadiumBorder(),
          padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
          textStyle: TextStyle(fontWeight: FontWeight.w600, fontFamily: config.bodyFont, fontFamilyFallback: config.fontFallback),
        ),
      ),
      outlinedButtonTheme: OutlinedButtonThemeData(
        style: OutlinedButton.styleFrom(
          foregroundColor: p.ink,
          side: BorderSide(color: p.line),
          shape: const StadiumBorder(),
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
          textStyle: TextStyle(fontWeight: FontWeight.w600, fontFamily: config.bodyFont, fontFamilyFallback: config.fontFallback),
        ),
      ),
      textButtonTheme: TextButtonThemeData(style: TextButton.styleFrom(foregroundColor: p.accent)),
      inputDecorationTheme: InputDecorationTheme(
        filled: true,
        fillColor: p.surface,
        border: OutlineInputBorder(borderRadius: radius, borderSide: BorderSide(color: p.line)),
        enabledBorder: OutlineInputBorder(borderRadius: radius, borderSide: BorderSide(color: p.line)),
        focusedBorder:
            OutlineInputBorder(borderRadius: radius, borderSide: BorderSide(color: p.accent, width: 2)),
      ),
      chipTheme: ChipThemeData(
        backgroundColor: p.surface2,
        side: BorderSide.none,
        labelStyle: TextStyle(color: p.muted, fontSize: 12, fontFamily: config.bodyFont, fontFamilyFallback: config.fontFallback),
        shape: const StadiumBorder(),
      ),
      snackBarTheme: SnackBarThemeData(
        backgroundColor: p.ink,
        contentTextStyle: TextStyle(color: p.bg, fontFamily: config.bodyFont, fontFamilyFallback: config.fontFallback),
        behavior: SnackBarBehavior.floating,
      ),
    );
  }
}
