// A text box with special-letter buttons underneath (e.g. ç ğ ı ö ş ü).
//
// Use it for EVERY box where students type the language being taught, so
// people without that keyboard can still write correctly. The letters come
// from "specialLetters" in app_config.json; ⇧ switches to capitals.
// Tapping a letter inserts it at the cursor (or replaces the selection).
// Each letter can carry a short note ("specialLetters.hints"): it shows when
// the key is held (phone) or pointed at (computer), and the "?" key lists all
// of them.

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';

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
    if (widget.lettersOnlyWhenFocused) _focus.addListener(() => setState(() {}));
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

  void _showLetterNotes(AppConfig cfg, String lang) {
    final l = AppLocalizations.of(context);
    showDialog<void>(
      context: context,
      builder: (ctx) {
        final c = ctx.c;
        return AlertDialog(
          title: Text(l.lettersHelpTitle),
          content: SizedBox(
            width: 420,
            child: SingleChildScrollView(
              child: Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(l.lettersHelpIntro, style: TextStyle(color: c.muted)),
                  const SizedBox(height: 12),
                  for (final e in cfg.letterHints.entries)
                    Padding(
                      padding: const EdgeInsets.symmetric(vertical: 6),
                      child: Row(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          SizedBox(
                            width: 56,
                            child: Text(
                              // Small letter: show "Ç ç". A capital with its
                              // own note (İ) stands alone.
                              e.key == e.key.toLowerCase() ? '${e.key.toUpperCase()} ${e.key}' : e.key,
                              style: TextStyle(fontSize: 18, fontWeight: FontWeight.w700, color: c.ink),
                            ),
                          ),
                          Expanded(child: Text(tx(e.value, lang))),
                        ],
                      ),
                    ),
                ],
              ),
            ),
          ),
          actions: [
            TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(l.close)),
          ],
        );
      },
    );
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final letters = _upper ? cfg.specialLettersUpper : cfg.specialLettersLower;
    final l = AppLocalizations.of(context);
    final lang = context.select<AppState, String>((s) => s.uiLang);
    String? hint(String ch) {
      final h = cfg.hintFor(ch);
      if (h == null) return null;
      final t = tx(h, lang);
      return t.isEmpty ? null : t;
    }
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      mainAxisSize: MainAxisSize.min,
      children: [
        TextField(
          controller: widget.controller,
          focusNode: _focus,
          autofocus: widget.autofocus,
          enabled: widget.enabled,
          minLines: widget.minLines,
          maxLines: widget.maxLines,
          onSubmitted: widget.onSubmitted,
          onChanged: widget.onChanged,
          autocorrect: false,
          enableSuggestions: false,
          decoration: InputDecoration(hintText: widget.hintText, labelText: widget.labelText),
        ),
        if (widget.showLetters &&
            letters.isNotEmpty &&
            widget.enabled &&
            (!widget.lettersOnlyWhenFocused || _focus.hasFocus))
          // TextFieldTapRegion: a tap on a letter counts as a tap inside the
          // text box, so the box keeps the cursor.
          TextFieldTapRegion(child: Padding(
            padding: const EdgeInsets.only(top: 8),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              mainAxisSize: MainAxisSize.min,
              children: [
            // Students see why the keys are there; the Tutor-area forms
            // (letters only while typing) skip the note.
            if (!widget.lettersOnlyWhenFocused) ...[
              Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Padding(
                  padding: const EdgeInsets.only(top: 1),
                  child: Icon(Icons.keyboard_outlined, size: 16, color: context.c.muted),
                ),
                const SizedBox(width: 6),
                Expanded(
                  child: Text(
                    l.lettersBarNote(tx(cfg.targetLanguageName, lang)),
                    style: TextStyle(fontSize: 12.5, color: context.c.muted),
                  ),
                ),
              ]),
              const SizedBox(height: 6),
            ],
            Wrap(
              spacing: 6,
              runSpacing: 6,
              children: [
                for (final ch in letters)
                  _LetterKey(label: ch, tooltip: hint(ch), onTap: () => _insert(ch)),
                if (cfg.specialLettersUpper.isNotEmpty)
                  _LetterKey(
                    label: '⇧',
                    tooltip: l.capitalLetters,
                    selected: _upper,
                    onTap: () => setState(() => _upper = !_upper),
                  ),
                if (cfg.letterHints.isNotEmpty)
                  _LetterKey(
                    label: '?',
                    tooltip: l.lettersHelp,
                    onTap: () => _showLetterNotes(cfg, lang),
                  ),
              ],
            ),
              ],
            ),
          )),
      ],
    );
  }
}

class _LetterKey extends StatelessWidget {
  final String label;
  final VoidCallback onTap;
  final bool selected;
  final String? tooltip;
  const _LetterKey({required this.label, required this.onTap, this.selected = false, this.tooltip});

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
          width: 40,
          height: 40,
          child: Center(
            child: Text(label,
                style: TextStyle(
                    fontSize: 17,
                    fontWeight: FontWeight.w600,
                    color: selected ? c.onAccent : c.ink)),
          ),
        ),
      ),
    );
    return tooltip == null
        ? key
        : Tooltip(
            message: tooltip!,
            waitDuration: const Duration(milliseconds: 300),
            showDuration: const Duration(seconds: 4),
            child: key,
          );
  }
}
