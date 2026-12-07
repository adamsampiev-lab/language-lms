// Forgiving answer checking for typed answers (used by the "Write it" game).
//
// * ignores capitals, punctuation and anything in brackets:
//   "hi (informal)" accepts "hi", "Hi!" ...
// * accepts any one of several meanings split by / , ;
//   "this / that" accepts "this" or "that"
// * ignores vowel marks (Arabic harakat) and Arabic punctuation
// * "almost" when the only difference is special letters typed without
//   their marks (e.g. "gunaydin" for "günaydın"). The letter pairs come from
//   "specialLetters.fold" in app_config.json.

import 'target_text.dart' show stripMarks;

enum AnswerResult { empty, correct, almost, wrong }

/// Lower-case that knows the Turkish/Azeri dotted and dotless i.
String lowerFor(String s, String lang) {
  if (lang == 'tr' || lang == 'az') {
    s = s.replaceAll('I', 'ı').replaceAll('İ', 'i');
  }
  return s.toLowerCase();
}

// Vowel marks (Arabic harakat) never make an answer wrong: they are removed
// before comparing, together with the tatweel stretch (ـ).
String cleanAnswer(String s, String lang) => stripMarks(lowerFor(s, lang))
    .replaceAll('\u0640', '')
    .replaceAll(RegExp(r'\(.*?\)'), '')
    .replaceAll(RegExp(r'''[…\.!?,;:'’"“”¿¡؟،؛«»]'''), '')
    .replaceAll(RegExp(r'\s+'), ' ')
    .trim();

String foldLetters(String s, Map<String, String> fold) {
  final b = StringBuffer();
  for (final ch in s.characters_) {
    b.write(fold[ch] ?? ch);
  }
  // "i̇" (i + combining dot) can appear after lower-casing "İ" elsewhere.
  return b.toString().replaceAll('i̇', 'i');
}

AnswerResult checkTypedAnswer(String input, String answer, String lang, Map<String, String> fold) {
  final c = cleanAnswer(input, lang);
  if (c.isEmpty) return AnswerResult.empty;
  final variants = {
    cleanAnswer(answer, lang),
    for (final part in answer.split(RegExp(r'[/,;]'))) cleanAnswer(part, lang),
  }..removeWhere((v) => v.isEmpty);
  if (variants.contains(c)) return AnswerResult.correct;
  final folded = foldLetters(c, fold);
  if (variants.any((v) => foldLetters(v, fold) == folded)) return AnswerResult.almost;
  return AnswerResult.wrong;
}

extension on String {
  /// Splits into single characters (all special letters we use are one
  /// UTF-16 unit, so this is enough without the characters package).
  Iterable<String> get characters_ => split('');
}
