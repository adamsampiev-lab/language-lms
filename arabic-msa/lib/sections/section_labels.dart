// Human-readable names for section types, in the interface language.
//
// To add a new section type: give it a label here, a widget in
// section_view.dart and (optionally) a form in the lesson editor.

import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../utils/localized.dart';

/// Every section type the app knows, in the order the editor offers them.
const knownSectionTypes = [
  'warmup',
  'vocabulary',
  'roleplayDialogue',
  'reading',
  'listening',
  'video',
  'quiz',
  'grammar',
  'practice',
  'speaking',
  'writing',
  'numbers',
  'unitReview',
  'homework',
];

String sectionTypeLabel(String type, AppLocalizations l) => switch (type) {
      'warmup' => l.secWarmup,
      'vocabulary' => l.secVocabulary,
      'roleplayDialogue' || 'dialogue' => l.secDialogue,
      'quiz' => l.secQuiz,
      'grammar' => l.secGrammar,
      'practice' => l.secPractice,
      'listening' => l.secListening,
      'reading' => l.secReading,
      'speaking' => l.secSpeaking,
      'writing' => l.secWriting,
      'homework' => l.secHomework,
      'numbers' => l.secNumbers,
      'unitReview' || 'matching' => l.secMatching,
      'video' => l.secVideo,
      _ => l.secOther,
    };

/// Label for the section list and the section eyebrow: the type name,
/// unless the lesson gives its own "label" (e.g. "Alphabet" for a letter
/// list that uses the vocabulary layout).
String shortSectionLabel(Section s, AppLocalizations l) {
  final own = tx(s.data['label'], l.localeName);
  return own.isNotEmpty ? own : sectionTypeLabel(s.type, l);
}
