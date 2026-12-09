// Showing text in the language being taught.
//
// Two jobs for languages written with optional vowel marks (Arabic, Persian,
// Hebrew…):
//
// * Lesson text is stored ONCE, fully vowelled. When the student (or the
//   tutor) switches the marks off, [stripMarks] removes them on the fly, so
//   the vowelled and unvowelled versions can never disagree.
// * Right-to-left languages get their own text direction, so an Arabic line
//   reads correctly even inside the English or Russian interface.
//
// Use [TargetText] (instead of a plain Text) wherever lesson text in the
// language taught is shown, and [TranslitText] under it for beginners.

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../state/app_state.dart';
import '../l10n/app_localizations.dart';
import 'localized.dart';

/// Arabic vowel and reading marks: tanween, fatha, damma, kasra, shadda,
/// sukun, small marks (U+064B–U+065F), dagger alif (U+0670) and Qur'anic
/// annotation signs (U+06D6–U+06ED). Hamza is a letter and stays.
final _arabicMarks = RegExp('[ً-ٰٟۖ-ۭ]');

/// Hebrew points (niqqud and cantillation), for a possible Hebrew app.
final _hebrewMarks = RegExp('[֑-ׇ]');

/// Removes optional vowel marks. Safe for any language: text without such
/// marks comes back unchanged.
String stripMarks(String s) => s.replaceAll(_arabicMarks, '').replaceAll(_hebrewMarks, '');

/// Languages written right-to-left.
bool isRtlLanguage(String code) => const {'ar', 'fa', 'he', 'ur'}.contains(code);

/// The text in the language taught, with marks removed when switched off.
/// Use for strings (button labels, game cards) where a widget won't do.
String targetString(BuildContext context, dynamic value) {
  final cfg = context.read<AppConfig>();
  final showMarks = context.select<AppState, bool>((s) => s.showMarks);
  final t = tx(value, cfg.targetLanguageCode);
  return showMarks ? t : stripMarks(t);
}

/// A line of text in the language taught.
///
/// [value] is either a localized map from the content (the target-language
/// key is picked) or a plain String. The font, size scale and direction come
/// from app_config.json ("targetFont", "targetFontScale").
class TargetText extends StatelessWidget {
  final dynamic value;
  final TextStyle? style;
  final TextAlign? textAlign;
  final bool selectable;

  /// true: line up with the interface's start edge (left in English), as
  /// headings do. false (default): start on the text's own side (right for
  /// Arabic), as running text and word lists do.
  final bool alignToUi;

  const TargetText(this.value,
      {super.key, this.style, this.textAlign, this.selectable = false, this.alignToUi = false});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final text = targetString(context, value);
    final base = style ?? DefaultTextStyle.of(context).style;
    final s = targetStyle(cfg, base);
    final dir = isRtlLanguage(cfg.targetLanguageCode) ? TextDirection.rtl : null;
    final uiDir = Directionality.of(context);
    final align = textAlign ??
        (alignToUi && dir != null && dir != uiDir
            ? (uiDir == TextDirection.ltr ? TextAlign.left : TextAlign.right)
            : null);
    // With its own text direction an Arabic line starts on the right edge
    // and keeps punctuation in place, even inside the English interface.
    return selectable
        ? SelectableText(text, style: s, textAlign: align, textDirection: dir)
        : Text(text, style: s, textAlign: align, textDirection: dir);
  }
}

/// Applies the target-language font and size scale to [base].
TextStyle targetStyle(AppConfig cfg, TextStyle base) {
  if (cfg.targetFont.isEmpty && cfg.targetFontScale == 1) return base;
  return base.copyWith(
    fontFamily: cfg.targetFont.isEmpty ? null : cfg.targetFont,
    fontSize: (base.fontSize ?? 14) * cfg.targetFontScale,
    height: base.height ?? 1.6, // room for stacked vowel marks
  );
}

/// Transliteration for beginners, in the script of the interface language.
///
/// Content stores it as `"tl": {"en": "ahlan", "ru": "ахлян"}`. Nothing is
/// shown when the interface is in the language taught, when the student has
/// switched transliteration off, or when the item has none (higher levels
/// simply leave it out).
/// Lets a section hide its transliteration so the student can try to read
/// the Arabic first; [TranslitText] then shows a "tap to see" stub per item.
class TranslitScope extends InheritedWidget {
  final bool hidden;
  const TranslitScope({super.key, required this.hidden, required super.child});

  static bool hiddenOf(BuildContext context) =>
      context.dependOnInheritedWidgetOfExactType<TranslitScope>()?.hidden ?? false;

  @override
  bool updateShouldNotify(TranslitScope old) => old.hidden != hidden;
}

class TranslitText extends StatefulWidget {
  final dynamic item; // the content map that may hold "tl"
  final TextStyle? style;
  final TextAlign? textAlign;

  const TranslitText(this.item, {super.key, this.style, this.textAlign});

  static String of(BuildContext context, dynamic item) {
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final on = context.select<AppState, bool>((s) => s.showTranslit);
    if (!on || lang == cfg.targetLanguageCode || item is! Map) return '';
    return txExact(item['tl'], lang);
  }

  @override
  State<TranslitText> createState() => _TranslitTextState();
}

class _TranslitTextState extends State<TranslitText> {
  bool _revealed = false;
  bool _wasHidden = false;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    final hidden = TranslitScope.hiddenOf(context);
    if (hidden && !_wasHidden) _revealed = false; // hide all again
    _wasHidden = hidden;
  }

  @override
  Widget build(BuildContext context) {
    final t = TranslitText.of(context, widget.item);
    if (t.isEmpty) return const SizedBox.shrink();
    final style = widget.style ??
        TextStyle(fontSize: 13, fontStyle: FontStyle.italic, color: Theme.of(context).hintColor);
    if (TranslitScope.hiddenOf(context) && !_revealed) {
      final hint = Theme.of(context).hintColor;
      return Align(
        alignment: widget.textAlign == TextAlign.center ? Alignment.center : AlignmentDirectional.centerStart,
        child: Tooltip(
          message: AppLocalizations.of(context).tapToReveal,
          child: InkWell(
            borderRadius: BorderRadius.circular(6),
            onTap: () => setState(() => _revealed = true),
            child: Container(
              margin: const EdgeInsets.only(top: 3),
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 2),
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(6),
                border: Border.all(color: hint.withValues(alpha: 0.5)),
              ),
              child: Icon(Icons.visibility_outlined, size: 14, color: hint),
            ),
          ),
        ),
      );
    }
    return Text(t, textAlign: widget.textAlign, style: style);
  }
}

/// Hebrew, Arabic, Syriac, Thaana… (U+0590–U+08FF) and Arabic presentation
/// forms.
final _rtlChars = RegExp('[֐-ࣿיִ-﷿ﹰ-﻿]');

/// True when [s] contains right-to-left script.
bool hasRtl(String s) => _rtlChars.hasMatch(s);

/// For strings that may be in either language (quiz options, model answers,
/// word chips): gets the target font, direction and the marks switch only
/// when the text actually contains right-to-left script.
class AutoText extends StatelessWidget {
  final String text;
  final TextStyle? style;
  final TextAlign? textAlign;
  final bool selectable;
  final bool alignToUi; // see TargetText.alignToUi; on for headings

  const AutoText(this.text,
      {super.key, this.style, this.textAlign, this.selectable = false, this.alignToUi = true});

  @override
  Widget build(BuildContext context) {
    if (!hasRtl(text)) {
      return selectable ? SelectableText(text, style: style, textAlign: textAlign) : Text(text, style: style, textAlign: textAlign);
    }
    return TargetText(text, style: style, textAlign: textAlign, selectable: selectable, alignToUi: alignToUi);
  }
}
