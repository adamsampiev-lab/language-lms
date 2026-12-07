// A text box with special-letter buttons underneath (e.g. ç ğ ı ö ş ü).
//
// Use it for EVERY box where students type the language being taught, so
// people without that keyboard can still write correctly. The letters come
// from "specialLetters" in app_config.json; ⇧ switches to capitals.
// Tapping a letter inserts it at the cursor (or replaces the selection).

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../l10n/app_localizations.dart';
import '../theme/app_theme.dart';
import '../utils/target_text.dart';

class LetterTextField extends StatefulWidget {
  final TextEditingController controller;
  final String? hintText;
  final String? labelText;
  final int minLines;
  final int maxLines;
  final ValueChanged<String>? onSubmitted;
  final ValueChanged<String>? onChanged;
  final bool autofocus;
  final bool enabled;

  /// Set false for boxes in other languages (e.g. English meanings).
  final bool showLetters;

  /// Show the letter bar only while this box has the cursor (used in the
  /// Tutor-area forms, which have many boxes). Student boxes always show it.
  final bool lettersOnlyWhenFocused;

  const LetterTextField({
    super.key,
    required this.controller,
    this.hintText,
    this.labelText,
    this.minLines = 1,
    this.maxLines = 1,
    this.onSubmitted,
    this.onChanged,
    this.autofocus = false,
    this.enabled = true,
    this.showLetters = true,
    this.lettersOnlyWhenFocused = false,
  });

  @override
  State<LetterTextField> createState() => _LetterTextFieldState();
}

class _LetterTextFieldState extends State<LetterTextField> {
  final _focus = FocusNode();
  bool _upper = false;

  @override
  void initState() {
    super.initState();
    if (widget.lettersOnlyWhenFocused)
      _focus.addListener(() => setState(() {}));
    // Flutter's autofocus is skipped when something else still has focus
    // (e.g. the "Next" button that just disappeared), so ask explicitly.
    if (widget.autofocus) {
      WidgetsBinding.instance.addPostFrameCallback((_) {
        if (mounted) _focus.requestFocus();
      });
    }
  }

  @override
  void dispose() {
    _focus.dispose();
    super.dispose();
  }

  void _insert(String letter) {
    final c = widget.controller;
    final sel = c.selection;
    final text = c.text;
    final start = sel.isValid ? sel.start : text.length;
    final end = sel.isValid ? sel.end : text.length;
    c.value = TextEditingValue(
      text: text.replaceRange(start, end, letter),
      selection: TextSelection.collapsed(offset: start + letter.length),
    );
    widget.onChanged?.call(c.text);
    _focus.requestFocus(); // keep typing where you were
  }

  /// Deletes the selection, or the character before the cursor (a vowel
  /// mark counts as its own character, so marks can be fixed one by one).
  void _backspace() {
    final c = widget.controller;
    final sel = c.selection;
    final text = c.text;
    var start = sel.isValid ? sel.start : text.length;
    final end = sel.isValid ? sel.end : text.length;
    if (start == end) {
      if (start == 0) return;
      start -= 1;
    }
    c.value = TextEditingValue(
      text: text.replaceRange(start, end, ''),
      selection: TextSelection.collapsed(offset: start),
    );
    widget.onChanged?.call(c.text);
    _focus.requestFocus();
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final letters = _upper ? cfg.specialLettersUpper : cfg.specialLettersLower;
    final l = AppLocalizations.of(context);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      mainAxisSize: MainAxisSize.min,
      children: [
        TextField(
          controller: widget.controller,
          // Boxes for the language taught follow its direction and font
          // (e.g. Arabic: right-to-left, Naskh). Other boxes follow the UI.
          textDirection:
              widget.showLetters && isRtlLanguage(cfg.targetLanguageCode)
              ? TextDirection.rtl
              : null,
          style: widget.showLetters
              ? targetStyle(cfg, const TextStyle(fontSize: 16))
              : null,
          focusNode: _focus,
          autofocus: widget.autofocus,
          enabled: widget.enabled,
          minLines: widget.minLines,
          maxLines: widget.maxLines,
          onSubmitted: widget.onSubmitted,
          onChanged: widget.onChanged,
          autocorrect: false,
          enableSuggestions: false,
          decoration: InputDecoration(
            hintText: widget.hintText,
            labelText: widget.labelText,
          ),
        ),
        if (widget.showLetters &&
            letters.isNotEmpty &&
            widget.enabled &&
            (!widget.lettersOnlyWhenFocused || _focus.hasFocus))
          // TextFieldTapRegion: a tap on a letter counts as a tap inside the
          // text box, so the box keeps the cursor.
          TextFieldTapRegion(
            child: Padding(
              padding: const EdgeInsets.only(top: 8),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Wrap(
                    spacing: 6,
                    runSpacing: 6,
                    children: [
                      for (final ch in letters)
                        _LetterKey(label: ch, onTap: () => _insert(ch)),
                      // Vowel marks join the letter before the cursor; the dotted
                      // circle (U+25CC) only makes the mark visible on the key.
                      for (final m in cfg.specialMarks)
                        _LetterKey(label: '\u25CC$m', onTap: () => _insert(m)),
                      if (cfg.specialLettersUpper.isNotEmpty)
                        _LetterKey(
                          label: '⇧',
                          tooltip: l.capitalLetters,
                          selected: _upper,
                          onTap: () => setState(() => _upper = !_upper),
                        ),
                    ],
                  ),
                  // Space and delete on their own row, like a phone keyboard, for
                  // students who type only with these keys (no Arabic keyboard).
                  if (cfg.specialLettersUpper.isEmpty)
                    Padding(
                      padding: const EdgeInsets.only(top: 6),
                      child: Row(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          _LetterKey(
                            label: l.spaceKey,
                            width: 220,
                            small: true,
                            onTap: () => _insert(' '),
                          ),
                          const SizedBox(width: 6),
                          _LetterKey(
                            icon: Icons.backspace_outlined,
                            width: 64,
                            tooltip: l.deleteKey,
                            onTap: _backspace,
                          ),
                        ],
                      ),
                    ),
                ],
              ),
            ),
          ),
      ],
    );
  }
}

class _LetterKey extends StatelessWidget {
  final String label;
  final IconData? icon; // shown instead of the label (e.g. delete)
  final double width;
  final VoidCallback onTap;
  final bool selected;
  final String? tooltip;
  final bool small; // smaller UI-font label (e.g. the word "Space")
  const _LetterKey({
    this.label = '',
    this.icon,
    this.width = 40,
    required this.onTap,
    this.selected = false,
    this.tooltip,
    this.small = false,
  });

  @override
  Widget build(BuildContext context) {
    final c = context.c;
    final key = Material(
      color: selected ? c.accent : c.surface2,
      borderRadius: BorderRadius.circular(10),
      child: InkWell(
        // canRequestFocus false: tapping a letter must not take the cursor
        // away from the text box.
        canRequestFocus: false,
        borderRadius: BorderRadius.circular(10),
        onTap: onTap,
        child: SizedBox(
          width: width,
          height: 40,
          child: Center(
            child: icon != null
                ? Icon(icon, size: 18, color: c.ink)
                : Text(
                    label,
                    style: TextStyle(
                      fontSize: small ? 14 : 17,
                      fontWeight: small ? FontWeight.w500 : FontWeight.w600,
                      color: selected ? c.onAccent : (small ? c.muted : c.ink),
                    ),
                  ),
          ),
        ),
      ),
    );
    return tooltip == null ? key : Tooltip(message: tooltip!, child: key);
  }
}
