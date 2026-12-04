// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for English (`en`).
class AppLocalizationsEn extends AppLocalizations {
  AppLocalizationsEn([String locale = 'en']) : super(locale);

  @override
  String get liveClass => 'Live class';

  @override
  String get selfStudy => 'Self-study';

  @override
  String get bannerLive =>
      'Live class: your tutor leads the lesson. Follow along.';

  @override
  String get bannerSelf => 'Self-study: work at your own pace.';

  @override
  String get home => 'Home';

  @override
  String continueLesson(String title) {
    return 'Continue: $title';
  }

  @override
  String get startLearning => 'Start learning';

  @override
  String browseLevel(String level) {
    return 'Browse $level';
  }

  @override
  String get chooseLevel => 'Choose your level';

  @override
  String get comingSoon => 'Coming soon';

  @override
  String unitsReady(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count units ready',
      one: '1 unit ready',
    );
    return '$_temp0';
  }

  @override
  String unitN(int n) {
    return 'Unit $n';
  }

  @override
  String lessonN(int n) {
    return 'Lesson $n';
  }

  @override
  String get lessons => 'Lessons';

  @override
  String get units => 'Units';

  @override
  String get afterThisUnit => 'After this unit';

  @override
  String get meetTheCast => 'Meet the cast';

  @override
  String minutes(int n) {
    return '$n min';
  }

  @override
  String get open => 'Open';

  @override
  String get sections => 'Sections';

  @override
  String get markDone => 'Mark as done';

  @override
  String get done => 'Done';

  @override
  String get next => 'Next';

  @override
  String get previous => 'Previous';

  @override
  String get nextLesson => 'Next lesson';

  @override
  String get noLessonsYet => 'No lessons here yet.';

  @override
  String get notFound => 'This page doesn\'t exist.';

  @override
  String get secWarmup => 'Warm-up';

  @override
  String get secVocabulary => 'Words';

  @override
  String get secDialogue => 'Role-play';

  @override
  String get secQuiz => 'Quiz';

  @override
  String get secGrammar => 'Grammar';

  @override
  String get secPractice => 'Practice';

  @override
  String get secListening => 'Listening';

  @override
  String get secReading => 'Reading';

  @override
  String get secSpeaking => 'Speaking';

  @override
  String get secWriting => 'Writing';

  @override
  String get secHomework => 'Homework';

  @override
  String get secNumbers => 'Numbers';

  @override
  String get secMatching => 'Matching';

  @override
  String get secVideo => 'Video';

  @override
  String get secOther => 'Section';

  @override
  String get youTag => 'YOU';

  @override
  String get tutorTag => 'TUTOR';

  @override
  String get readAs => 'Read as:';

  @override
  String get everyone => 'Everyone';

  @override
  String get showTranslation => 'Show translation';

  @override
  String get hideTranslation => 'Hide translation';

  @override
  String get check => 'Check';

  @override
  String get tryAgain => 'Try again';

  @override
  String get correct => 'Correct!';

  @override
  String get notQuite => 'Not quite.';

  @override
  String get trueLabel => 'True';

  @override
  String get falseLabel => 'False';

  @override
  String scoreOf(int score, int total) {
    return '$score of $total correct';
  }

  @override
  String get reset => 'Reset';

  @override
  String get glossary => 'Words in this text';

  @override
  String get questions => 'Questions';

  @override
  String get showModelAnswer => 'Show model answer';

  @override
  String get hideModelAnswer => 'Hide model answer';

  @override
  String get modelAnswer => 'Model answer';

  @override
  String get writeHere => 'Write here…';

  @override
  String get checkYourText => 'Check your text';

  @override
  String get sayAloudThenReveal =>
      'Say your answer aloud, then tap to see a model answer.';

  @override
  String get audioMissing => 'Audio not uploaded yet.';

  @override
  String get audioError => 'This audio can\'t be played.';

  @override
  String get watchVideo => 'Watch video';

  @override
  String get handouts => 'Handouts';

  @override
  String get openHandout => 'Open';

  @override
  String get putInOrder => 'Tap the words in the right order';

  @override
  String get matchPairs =>
      'Tap one item on the left, then its partner on the right.';

  @override
  String get allMatched => 'All matched!';

  @override
  String get memorizeWords => 'Memorize words';

  @override
  String memorizeSubtitle(int count, String lesson) {
    return '$count words from $lesson';
  }

  @override
  String get backToWords => 'Back to the words';

  @override
  String get reviewCards => 'Review cards';

  @override
  String get reviewCardsSub => 'Flip to check the meaning';

  @override
  String get speedGame => 'Speed game';

  @override
  String get speedGameSub => 'Pick the meaning before time runs out';

  @override
  String get writeIt => 'Write it';

  @override
  String get writeItSub => 'Type the meaning yourself';

  @override
  String get direction => 'Direction:';

  @override
  String get tapToFlip => 'Tap to flip';

  @override
  String get shuffle => 'Shuffle';

  @override
  String get start => 'Start';

  @override
  String get playAgain => 'Play again';

  @override
  String get timeUp => 'Time\'s up!';

  @override
  String get almost => 'Almost! Check the special letters.';

  @override
  String answerWas(String answer) {
    return 'Answer: $answer';
  }

  @override
  String get typeTheMeaning => 'Type the meaning';

  @override
  String get wellDone => 'Well done!';

  @override
  String yourScore(int score, int total) {
    return 'You got $score of $total.';
  }

  @override
  String get skip => 'Skip';

  @override
  String get capitalLetters => 'Capital letters';

  @override
  String get themeLight => 'Light';

  @override
  String get themeDark => 'Dark';

  @override
  String get themeSystem => 'Follow device';

  @override
  String get settings => 'Settings';

  @override
  String get language => 'Language';

  @override
  String get mode => 'Mode';

  @override
  String get appearance => 'Appearance';

  @override
  String get joinClass => 'Join class';

  @override
  String get tutorArea => 'Tutor area';

  @override
  String get tutorSignIn => 'Tutor sign-in';

  @override
  String get email => 'Email';

  @override
  String get password => 'Password';

  @override
  String get signIn => 'Sign in';

  @override
  String get signOut => 'Sign out';

  @override
  String get wrongPassword => 'Wrong email or password.';

  @override
  String get notATutor => 'This account is not a tutor account.';

  @override
  String get demoModeNote =>
      'Demo mode: your changes are saved only in this browser. The real app saves them online for all students.';

  @override
  String demoPasswordHint(String password) {
    return 'Demo password: $password';
  }

  @override
  String get resetDemo => 'Reset demo content';

  @override
  String get resetDemoConfirm =>
      'Remove all changes made in this browser and go back to the original lessons?';

  @override
  String get editLesson => 'Edit lesson';

  @override
  String get newLesson => 'New lesson';

  @override
  String get newUnit => 'New unit';

  @override
  String get editUnit => 'Edit unit';

  @override
  String get save => 'Save';

  @override
  String get saved => 'Saved. Students see the change now.';

  @override
  String saveFailed(String error) {
    return 'Couldn\'t save: $error';
  }

  @override
  String get cancel => 'Cancel';

  @override
  String get delete => 'Delete';

  @override
  String get deleteLessonConfirm =>
      'Delete this lesson? This can\'t be undone.';

  @override
  String get discardChanges => 'Leave without saving?';

  @override
  String get leave => 'Leave';

  @override
  String get published => 'Published';

  @override
  String get draft => 'Draft';

  @override
  String get publishedHelp => 'Students can see this lesson';

  @override
  String get draftHelp => 'Only you can see this lesson';

  @override
  String get addSection => 'Add section';

  @override
  String get moveUp => 'Move up';

  @override
  String get moveDown => 'Move down';

  @override
  String get removeSection => 'Remove section';

  @override
  String get lessonDetails => 'Lesson details';

  @override
  String titleTarget(String language) {
    return 'Title in $language';
  }

  @override
  String get titleUi => 'Title in English';

  @override
  String get minutesField => 'Minutes';

  @override
  String get grammarFocusField => 'Grammar focus (one per line)';

  @override
  String get sectionTitle => 'Section title';

  @override
  String get instructions => 'Instructions for students';

  @override
  String get tutorNote => 'Note for the tutor (live class)';

  @override
  String get addWord => 'Add word';

  @override
  String get word => 'Word';

  @override
  String get meaning => 'Meaning';

  @override
  String get addLine => 'Add line';

  @override
  String get speaker => 'Speaker';

  @override
  String get line => 'Line';

  @override
  String get translation => 'Translation';

  @override
  String get setting => 'Setting (who, where)';

  @override
  String get text => 'Text';

  @override
  String get addQuestion => 'Add question';

  @override
  String get question => 'Question';

  @override
  String get questionKind => 'Question type';

  @override
  String get multipleChoice => 'Multiple choice';

  @override
  String get trueFalse => 'True / false';

  @override
  String option(int n) {
    return 'Option $n';
  }

  @override
  String get addOption => 'Add option';

  @override
  String get correctAnswer => 'Correct answer';

  @override
  String get statement => 'Statement';

  @override
  String get feedback => 'Explanation after answering (optional)';

  @override
  String get prompt => 'Task';

  @override
  String get checklistField => 'Self-check list (one per line)';

  @override
  String get addTrack => 'Add audio';

  @override
  String get trackTitle => 'Track title';

  @override
  String get uploadAudio => 'Upload audio';

  @override
  String get uploadPicture => 'Upload picture';

  @override
  String get removePicture => 'Remove picture';

  @override
  String get uploading => 'Uploading…';

  @override
  String uploadFailed(String error) {
    return 'Upload failed: $error';
  }

  @override
  String get videoLink => 'Video link (YouTube or Vimeo, can be unlisted)';

  @override
  String get addVideo => 'Add video';

  @override
  String get videoTitle => 'Video title';

  @override
  String get uploadHandout => 'Upload PDF or Word';

  @override
  String get handoutTitle => 'Handout title';

  @override
  String get visibility => 'Who sees this section';

  @override
  String get visBoth => 'Live class and self-study';

  @override
  String get visLive => 'Live class only';

  @override
  String get visSelf => 'Self-study only';

  @override
  String get advancedJson => 'Advanced: edit as JSON';

  @override
  String jsonInvalid(String error) {
    return 'This isn\'t valid JSON: $error';
  }

  @override
  String get jsonEditorHelp =>
      'This section type has no form yet. You can edit its content directly. Keep the structure the same.';

  @override
  String get preview => 'Preview';

  @override
  String get editor => 'Editor';

  @override
  String unitTitleTarget(String language) {
    return 'Unit title in $language';
  }

  @override
  String get unitSummary => 'Short description';

  @override
  String get canDoField => 'Goals: \"I can …\" (one per line)';

  @override
  String get level => 'Level';

  @override
  String get unitNumber => 'Unit number';

  @override
  String get required => 'Required';

  @override
  String get removeItem => 'Remove';

  @override
  String get homeworkOptional => 'Only if the tutor gives it';

  @override
  String get explanation => 'Explanation';

  @override
  String get example => 'Example';

  @override
  String get showAnswer => 'Show answer';
}
