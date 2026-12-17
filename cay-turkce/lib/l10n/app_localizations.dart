import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:intl/intl.dart' as intl;

import 'app_localizations_en.dart';
import 'app_localizations_tr.dart';

// ignore_for_file: type=lint

/// Callers can lookup localized strings with an instance of AppLocalizations
/// returned by `AppLocalizations.of(context)`.
///
/// Applications need to include `AppLocalizations.delegate()` in their app's
/// `localizationDelegates` list, and the locales they support in the app's
/// `supportedLocales` list. For example:
///
/// ```dart
/// import 'l10n/app_localizations.dart';
///
/// return MaterialApp(
///   localizationsDelegates: AppLocalizations.localizationsDelegates,
///   supportedLocales: AppLocalizations.supportedLocales,
///   home: MyApplicationHome(),
/// );
/// ```
///
/// ## Update pubspec.yaml
///
/// Please make sure to update your pubspec.yaml to include the following
/// packages:
///
/// ```yaml
/// dependencies:
///   # Internationalization support.
///   flutter_localizations:
///     sdk: flutter
///   intl: any # Use the pinned version from flutter_localizations
///
///   # Rest of dependencies
/// ```
///
/// ## iOS Applications
///
/// iOS applications define key application metadata, including supported
/// locales, in an Info.plist file that is built into the application bundle.
/// To configure the locales supported by your app, you’ll need to edit this
/// file.
///
/// First, open your project’s ios/Runner.xcworkspace Xcode workspace file.
/// Then, in the Project Navigator, open the Info.plist file under the Runner
/// project’s Runner folder.
///
/// Next, select the Information Property List item, select Add Item from the
/// Editor menu, then select Localizations from the pop-up menu.
///
/// Select and expand the newly-created Localizations item then, for each
/// locale your application supports, add a new item and select the locale
/// you wish to add from the pop-up menu in the Value field. This list should
/// be consistent with the languages listed in the AppLocalizations.supportedLocales
/// property.
abstract class AppLocalizations {
  AppLocalizations(String locale)
    : localeName = intl.Intl.canonicalizedLocale(locale.toString());

  final String localeName;

  static AppLocalizations of(BuildContext context) {
    return Localizations.of<AppLocalizations>(context, AppLocalizations)!;
  }

  static const LocalizationsDelegate<AppLocalizations> delegate =
      _AppLocalizationsDelegate();

  /// A list of this localizations delegate along with the default localizations
  /// delegates.
  ///
  /// Returns a list of localizations delegates containing this delegate along with
  /// GlobalMaterialLocalizations.delegates.
  ///
  /// Additional delegates can be added by appending to this list in
  /// MaterialApp. This list does not have to be used at all if a custom list
  /// of delegates is preferred or required.
  static const List<LocalizationsDelegate<dynamic>> localizationsDelegates =
      <LocalizationsDelegate<dynamic>>[
        delegate,
        ...GlobalMaterialLocalizations.delegates,
      ];

  /// A list of this localizations delegate's supported locales.
  static const List<Locale> supportedLocales = <Locale>[
    Locale('en'),
    Locale('tr'),
  ];

  /// No description provided for @liveClass.
  ///
  /// In en, this message translates to:
  /// **'Live class'**
  String get liveClass;

  /// No description provided for @selfStudy.
  ///
  /// In en, this message translates to:
  /// **'Self-study'**
  String get selfStudy;

  /// No description provided for @bannerLive.
  ///
  /// In en, this message translates to:
  /// **'Live class: your tutor leads the lesson. Follow along.'**
  String get bannerLive;

  /// No description provided for @bannerSelf.
  ///
  /// In en, this message translates to:
  /// **'Self-study: work at your own pace.'**
  String get bannerSelf;

  /// No description provided for @home.
  ///
  /// In en, this message translates to:
  /// **'Home'**
  String get home;

  /// No description provided for @continueLesson.
  ///
  /// In en, this message translates to:
  /// **'Continue: {title}'**
  String continueLesson(String title);

  /// No description provided for @startLearning.
  ///
  /// In en, this message translates to:
  /// **'Start learning'**
  String get startLearning;

  /// No description provided for @browseLevel.
  ///
  /// In en, this message translates to:
  /// **'Browse {level}'**
  String browseLevel(String level);

  /// No description provided for @chooseLevel.
  ///
  /// In en, this message translates to:
  /// **'Choose your level'**
  String get chooseLevel;

  /// No description provided for @comingSoon.
  ///
  /// In en, this message translates to:
  /// **'Coming soon'**
  String get comingSoon;

  /// No description provided for @unitsReady.
  ///
  /// In en, this message translates to:
  /// **'{count, plural, =1{1 unit ready} other{{count} units ready}}'**
  String unitsReady(int count);

  /// No description provided for @unitN.
  ///
  /// In en, this message translates to:
  /// **'Unit {n}'**
  String unitN(int n);

  /// No description provided for @lessonN.
  ///
  /// In en, this message translates to:
  /// **'Lesson {n}'**
  String lessonN(int n);

  /// No description provided for @lessons.
  ///
  /// In en, this message translates to:
  /// **'Lessons'**
  String get lessons;

  /// No description provided for @units.
  ///
  /// In en, this message translates to:
  /// **'Units'**
  String get units;

  /// No description provided for @afterThisUnit.
  ///
  /// In en, this message translates to:
  /// **'After this unit'**
  String get afterThisUnit;

  /// No description provided for @meetTheCast.
  ///
  /// In en, this message translates to:
  /// **'Meet the cast'**
  String get meetTheCast;

  /// No description provided for @minutes.
  ///
  /// In en, this message translates to:
  /// **'{n} min'**
  String minutes(int n);

  /// No description provided for @open.
  ///
  /// In en, this message translates to:
  /// **'Open'**
  String get open;

  /// No description provided for @sections.
  ///
  /// In en, this message translates to:
  /// **'Sections'**
  String get sections;

  /// No description provided for @markDone.
  ///
  /// In en, this message translates to:
  /// **'Mark as done'**
  String get markDone;

  /// No description provided for @done.
  ///
  /// In en, this message translates to:
  /// **'Done'**
  String get done;

  /// No description provided for @next.
  ///
  /// In en, this message translates to:
  /// **'Next'**
  String get next;

  /// No description provided for @previous.
  ///
  /// In en, this message translates to:
  /// **'Previous'**
  String get previous;

  /// No description provided for @nextLesson.
  ///
  /// In en, this message translates to:
  /// **'Next lesson'**
  String get nextLesson;

  /// No description provided for @noLessonsYet.
  ///
  /// In en, this message translates to:
  /// **'No lessons here yet.'**
  String get noLessonsYet;

  /// No description provided for @notFound.
  ///
  /// In en, this message translates to:
  /// **'This page doesn\'t exist.'**
  String get notFound;

  /// No description provided for @secWarmup.
  ///
  /// In en, this message translates to:
  /// **'Warm-up'**
  String get secWarmup;

  /// No description provided for @secVocabulary.
  ///
  /// In en, this message translates to:
  /// **'Words'**
  String get secVocabulary;

  /// No description provided for @secDialogue.
  ///
  /// In en, this message translates to:
  /// **'Role-play'**
  String get secDialogue;

  /// No description provided for @secQuiz.
  ///
  /// In en, this message translates to:
  /// **'Quiz'**
  String get secQuiz;

  /// No description provided for @secGrammar.
  ///
  /// In en, this message translates to:
  /// **'Grammar'**
  String get secGrammar;

  /// No description provided for @secPractice.
  ///
  /// In en, this message translates to:
  /// **'Practice'**
  String get secPractice;

  /// No description provided for @secListening.
  ///
  /// In en, this message translates to:
  /// **'Listening'**
  String get secListening;

  /// No description provided for @secReading.
  ///
  /// In en, this message translates to:
  /// **'Reading'**
  String get secReading;

  /// No description provided for @secSpeaking.
  ///
  /// In en, this message translates to:
  /// **'Speaking'**
  String get secSpeaking;

  /// No description provided for @secWriting.
  ///
  /// In en, this message translates to:
  /// **'Writing'**
  String get secWriting;

  /// No description provided for @secHomework.
  ///
  /// In en, this message translates to:
  /// **'Homework'**
  String get secHomework;

  /// No description provided for @secNumbers.
  ///
  /// In en, this message translates to:
  /// **'Numbers'**
  String get secNumbers;

  /// No description provided for @secMatching.
  ///
  /// In en, this message translates to:
  /// **'Matching'**
  String get secMatching;

  /// No description provided for @secVideo.
  ///
  /// In en, this message translates to:
  /// **'Video'**
  String get secVideo;

  /// No description provided for @secOther.
  ///
  /// In en, this message translates to:
  /// **'Section'**
  String get secOther;

  /// No description provided for @youTag.
  ///
  /// In en, this message translates to:
  /// **'YOU'**
  String get youTag;

  /// No description provided for @tutorTag.
  ///
  /// In en, this message translates to:
  /// **'TUTOR'**
  String get tutorTag;

  /// No description provided for @readAs.
  ///
  /// In en, this message translates to:
  /// **'Read as:'**
  String get readAs;

  /// No description provided for @everyone.
  ///
  /// In en, this message translates to:
  /// **'Everyone'**
  String get everyone;

  /// No description provided for @showTranslation.
  ///
  /// In en, this message translates to:
  /// **'Show translation'**
  String get showTranslation;

  /// No description provided for @hideTranslation.
  ///
  /// In en, this message translates to:
  /// **'Hide translation'**
  String get hideTranslation;

  /// No description provided for @check.
  ///
  /// In en, this message translates to:
  /// **'Check'**
  String get check;

  /// No description provided for @tryAgain.
  ///
  /// In en, this message translates to:
  /// **'Try again'**
  String get tryAgain;

  /// No description provided for @correct.
  ///
  /// In en, this message translates to:
  /// **'Correct!'**
  String get correct;

  /// No description provided for @notQuite.
  ///
  /// In en, this message translates to:
  /// **'Not quite.'**
  String get notQuite;

  /// No description provided for @trueLabel.
  ///
  /// In en, this message translates to:
  /// **'True'**
  String get trueLabel;

  /// No description provided for @falseLabel.
  ///
  /// In en, this message translates to:
  /// **'False'**
  String get falseLabel;

  /// No description provided for @scoreOf.
  ///
  /// In en, this message translates to:
  /// **'{score} of {total} correct'**
  String scoreOf(int score, int total);

  /// No description provided for @reset.
  ///
  /// In en, this message translates to:
  /// **'Reset'**
  String get reset;

  /// No description provided for @glossary.
  ///
  /// In en, this message translates to:
  /// **'Words in this text'**
  String get glossary;

  /// No description provided for @questions.
  ///
  /// In en, this message translates to:
  /// **'Questions'**
  String get questions;

  /// No description provided for @showModelAnswer.
  ///
  /// In en, this message translates to:
  /// **'Show model answer'**
  String get showModelAnswer;

  /// No description provided for @hideModelAnswer.
  ///
  /// In en, this message translates to:
  /// **'Hide model answer'**
  String get hideModelAnswer;

  /// No description provided for @modelAnswer.
  ///
  /// In en, this message translates to:
  /// **'Model answer'**
  String get modelAnswer;

  /// No description provided for @writeHere.
  ///
  /// In en, this message translates to:
  /// **'Write here…'**
  String get writeHere;

  /// No description provided for @checkYourText.
  ///
  /// In en, this message translates to:
  /// **'Check your text'**
  String get checkYourText;

  /// No description provided for @sayAloudThenReveal.
  ///
  /// In en, this message translates to:
  /// **'Say your answer aloud, then tap to see a model answer.'**
  String get sayAloudThenReveal;

  /// No description provided for @audioMissing.
  ///
  /// In en, this message translates to:
  /// **'Audio not uploaded yet.'**
  String get audioMissing;

  /// No description provided for @audioError.
  ///
  /// In en, this message translates to:
  /// **'This audio can\'t be played.'**
  String get audioError;

  /// No description provided for @watchVideo.
  ///
  /// In en, this message translates to:
  /// **'Watch video'**
  String get watchVideo;

  /// No description provided for @handouts.
  ///
  /// In en, this message translates to:
  /// **'Handouts'**
  String get handouts;

  /// No description provided for @openHandout.
  ///
  /// In en, this message translates to:
  /// **'Open'**
  String get openHandout;

  /// No description provided for @putInOrder.
  ///
  /// In en, this message translates to:
  /// **'Tap the words in the right order'**
  String get putInOrder;

  /// No description provided for @matchPairs.
  ///
  /// In en, this message translates to:
  /// **'Tap one item on the left, then its partner on the right.'**
  String get matchPairs;

  /// No description provided for @allMatched.
  ///
  /// In en, this message translates to:
  /// **'All matched!'**
  String get allMatched;

  /// No description provided for @memorizeWords.
  ///
  /// In en, this message translates to:
  /// **'Memorize words'**
  String get memorizeWords;

  /// No description provided for @memorizeSubtitle.
  ///
  /// In en, this message translates to:
  /// **'{count} words from {lesson}'**
  String memorizeSubtitle(int count, String lesson);

  /// No description provided for @backToWords.
  ///
  /// In en, this message translates to:
  /// **'Back to the words'**
  String get backToWords;

  /// No description provided for @reviewCards.
  ///
  /// In en, this message translates to:
  /// **'Review cards'**
  String get reviewCards;

  /// No description provided for @reviewCardsSub.
  ///
  /// In en, this message translates to:
  /// **'Flip to check the meaning'**
  String get reviewCardsSub;

  /// No description provided for @speedGame.
  ///
  /// In en, this message translates to:
  /// **'Speed game'**
  String get speedGame;

  /// No description provided for @speedGameSub.
  ///
  /// In en, this message translates to:
  /// **'Pick the meaning before time runs out'**
  String get speedGameSub;

  /// No description provided for @writeIt.
  ///
  /// In en, this message translates to:
  /// **'Write it'**
  String get writeIt;

  /// No description provided for @writeItSub.
  ///
  /// In en, this message translates to:
  /// **'Type the meaning yourself'**
  String get writeItSub;

  /// No description provided for @direction.
  ///
  /// In en, this message translates to:
  /// **'Direction:'**
  String get direction;

  /// No description provided for @tapToFlip.
  ///
  /// In en, this message translates to:
  /// **'Tap to flip'**
  String get tapToFlip;

  /// No description provided for @shuffle.
  ///
  /// In en, this message translates to:
  /// **'Shuffle'**
  String get shuffle;

  /// No description provided for @start.
  ///
  /// In en, this message translates to:
  /// **'Start'**
  String get start;

  /// No description provided for @playAgain.
  ///
  /// In en, this message translates to:
  /// **'Play again'**
  String get playAgain;

  /// No description provided for @timeUp.
  ///
  /// In en, this message translates to:
  /// **'Time\'s up!'**
  String get timeUp;

  /// No description provided for @almost.
  ///
  /// In en, this message translates to:
  /// **'Almost! Check the special letters.'**
  String get almost;

  /// No description provided for @answerWas.
  ///
  /// In en, this message translates to:
  /// **'Answer: {answer}'**
  String answerWas(String answer);

  /// No description provided for @typeTheMeaning.
  ///
  /// In en, this message translates to:
  /// **'Type the meaning'**
  String get typeTheMeaning;

  /// No description provided for @wellDone.
  ///
  /// In en, this message translates to:
  /// **'Well done!'**
  String get wellDone;

  /// No description provided for @yourScore.
  ///
  /// In en, this message translates to:
  /// **'You got {score} of {total}.'**
  String yourScore(int score, int total);

  /// No description provided for @skip.
  ///
  /// In en, this message translates to:
  /// **'Skip'**
  String get skip;

  /// No description provided for @capitalLetters.
  ///
  /// In en, this message translates to:
  /// **'Capital letters'**
  String get capitalLetters;

  /// No description provided for @themeLight.
  ///
  /// In en, this message translates to:
  /// **'Light'**
  String get themeLight;

  /// No description provided for @themeDark.
  ///
  /// In en, this message translates to:
  /// **'Dark'**
  String get themeDark;

  /// No description provided for @themeSystem.
  ///
  /// In en, this message translates to:
  /// **'Follow device'**
  String get themeSystem;

  /// No description provided for @settings.
  ///
  /// In en, this message translates to:
  /// **'Settings'**
  String get settings;

  /// No description provided for @language.
  ///
  /// In en, this message translates to:
  /// **'Language'**
  String get language;

  /// No description provided for @mode.
  ///
  /// In en, this message translates to:
  /// **'Mode'**
  String get mode;

  /// No description provided for @appearance.
  ///
  /// In en, this message translates to:
  /// **'Appearance'**
  String get appearance;

  /// No description provided for @joinClass.
  ///
  /// In en, this message translates to:
  /// **'Join class'**
  String get joinClass;

  /// No description provided for @tutorArea.
  ///
  /// In en, this message translates to:
  /// **'Tutor area'**
  String get tutorArea;

  /// No description provided for @tutorSignIn.
  ///
  /// In en, this message translates to:
  /// **'Tutor sign-in'**
  String get tutorSignIn;

  /// No description provided for @email.
  ///
  /// In en, this message translates to:
  /// **'Email'**
  String get email;

  /// No description provided for @password.
  ///
  /// In en, this message translates to:
  /// **'Password'**
  String get password;

  /// No description provided for @signIn.
  ///
  /// In en, this message translates to:
  /// **'Sign in'**
  String get signIn;

  /// No description provided for @signOut.
  ///
  /// In en, this message translates to:
  /// **'Sign out'**
  String get signOut;

  /// No description provided for @wrongPassword.
  ///
  /// In en, this message translates to:
  /// **'Wrong email or password.'**
  String get wrongPassword;

  /// No description provided for @notATutor.
  ///
  /// In en, this message translates to:
  /// **'This account is not a tutor account.'**
  String get notATutor;

  /// No description provided for @demoModeNote.
  ///
  /// In en, this message translates to:
  /// **'Demo mode: your changes are saved only in this browser. The real app saves them online for all students.'**
  String get demoModeNote;

  /// No description provided for @demoPasswordHint.
  ///
  /// In en, this message translates to:
  /// **'Demo password: {password}'**
  String demoPasswordHint(String password);

  /// No description provided for @resetDemo.
  ///
  /// In en, this message translates to:
  /// **'Reset demo content'**
  String get resetDemo;

  /// No description provided for @resetDemoConfirm.
  ///
  /// In en, this message translates to:
  /// **'Remove all changes made in this browser and go back to the original lessons?'**
  String get resetDemoConfirm;

  /// No description provided for @editLesson.
  ///
  /// In en, this message translates to:
  /// **'Edit lesson'**
  String get editLesson;

  /// No description provided for @newLesson.
  ///
  /// In en, this message translates to:
  /// **'New lesson'**
  String get newLesson;

  /// No description provided for @newUnit.
  ///
  /// In en, this message translates to:
  /// **'New unit'**
  String get newUnit;

  /// No description provided for @editUnit.
  ///
  /// In en, this message translates to:
  /// **'Edit unit'**
  String get editUnit;

  /// No description provided for @save.
  ///
  /// In en, this message translates to:
  /// **'Save'**
  String get save;

  /// No description provided for @saved.
  ///
  /// In en, this message translates to:
  /// **'Saved. Students see the change now.'**
  String get saved;

  /// No description provided for @saveFailed.
  ///
  /// In en, this message translates to:
  /// **'Couldn\'t save: {error}'**
  String saveFailed(String error);

  /// No description provided for @cancel.
  ///
  /// In en, this message translates to:
  /// **'Cancel'**
  String get cancel;

  /// No description provided for @delete.
  ///
  /// In en, this message translates to:
  /// **'Delete'**
  String get delete;

  /// No description provided for @deleteLessonConfirm.
  ///
  /// In en, this message translates to:
  /// **'Delete this lesson? This can\'t be undone.'**
  String get deleteLessonConfirm;

  /// No description provided for @discardChanges.
  ///
  /// In en, this message translates to:
  /// **'Leave without saving?'**
  String get discardChanges;

  /// No description provided for @leave.
  ///
  /// In en, this message translates to:
  /// **'Leave'**
  String get leave;

  /// No description provided for @published.
  ///
  /// In en, this message translates to:
  /// **'Published'**
  String get published;

  /// No description provided for @draft.
  ///
  /// In en, this message translates to:
  /// **'Draft'**
  String get draft;

  /// No description provided for @publishedHelp.
  ///
  /// In en, this message translates to:
  /// **'Students can see this lesson'**
  String get publishedHelp;

  /// No description provided for @draftHelp.
  ///
  /// In en, this message translates to:
  /// **'Only you can see this lesson'**
  String get draftHelp;

  /// No description provided for @addSection.
  ///
  /// In en, this message translates to:
  /// **'Add section'**
  String get addSection;

  /// No description provided for @moveUp.
  ///
  /// In en, this message translates to:
  /// **'Move up'**
  String get moveUp;

  /// No description provided for @moveDown.
  ///
  /// In en, this message translates to:
  /// **'Move down'**
  String get moveDown;

  /// No description provided for @removeSection.
  ///
  /// In en, this message translates to:
  /// **'Remove section'**
  String get removeSection;

  /// No description provided for @lessonDetails.
  ///
  /// In en, this message translates to:
  /// **'Lesson details'**
  String get lessonDetails;

  /// No description provided for @titleTarget.
  ///
  /// In en, this message translates to:
  /// **'Title in {language}'**
  String titleTarget(String language);

  /// No description provided for @titleUi.
  ///
  /// In en, this message translates to:
  /// **'Title in English'**
  String get titleUi;

  /// No description provided for @minutesField.
  ///
  /// In en, this message translates to:
  /// **'Minutes'**
  String get minutesField;

  /// No description provided for @grammarFocusField.
  ///
  /// In en, this message translates to:
  /// **'Grammar focus (one per line)'**
  String get grammarFocusField;

  /// No description provided for @sectionTitle.
  ///
  /// In en, this message translates to:
  /// **'Section title'**
  String get sectionTitle;

  /// No description provided for @instructions.
  ///
  /// In en, this message translates to:
  /// **'Instructions for students'**
  String get instructions;

  /// No description provided for @tutorNote.
  ///
  /// In en, this message translates to:
  /// **'Note for the tutor (live class)'**
  String get tutorNote;

  /// No description provided for @addWord.
  ///
  /// In en, this message translates to:
  /// **'Add word'**
  String get addWord;

  /// No description provided for @word.
  ///
  /// In en, this message translates to:
  /// **'Word'**
  String get word;

  /// No description provided for @meaning.
  ///
  /// In en, this message translates to:
  /// **'Meaning'**
  String get meaning;

  /// No description provided for @addLine.
  ///
  /// In en, this message translates to:
  /// **'Add line'**
  String get addLine;

  /// No description provided for @speaker.
  ///
  /// In en, this message translates to:
  /// **'Speaker'**
  String get speaker;

  /// No description provided for @line.
  ///
  /// In en, this message translates to:
  /// **'Line'**
  String get line;

  /// No description provided for @translation.
  ///
  /// In en, this message translates to:
  /// **'Translation'**
  String get translation;

  /// No description provided for @setting.
  ///
  /// In en, this message translates to:
  /// **'Setting (who, where)'**
  String get setting;

  /// No description provided for @text.
  ///
  /// In en, this message translates to:
  /// **'Text'**
  String get text;

  /// No description provided for @addQuestion.
  ///
  /// In en, this message translates to:
  /// **'Add question'**
  String get addQuestion;

  /// No description provided for @question.
  ///
  /// In en, this message translates to:
  /// **'Question'**
  String get question;

  /// No description provided for @questionKind.
  ///
  /// In en, this message translates to:
  /// **'Question type'**
  String get questionKind;

  /// No description provided for @multipleChoice.
  ///
  /// In en, this message translates to:
  /// **'Multiple choice'**
  String get multipleChoice;

  /// No description provided for @trueFalse.
  ///
  /// In en, this message translates to:
  /// **'True / false'**
  String get trueFalse;

  /// No description provided for @option.
  ///
  /// In en, this message translates to:
  /// **'Option {n}'**
  String option(int n);

  /// No description provided for @addOption.
  ///
  /// In en, this message translates to:
  /// **'Add option'**
  String get addOption;

  /// No description provided for @correctAnswer.
  ///
  /// In en, this message translates to:
  /// **'Correct answer'**
  String get correctAnswer;

  /// No description provided for @statement.
  ///
  /// In en, this message translates to:
  /// **'Statement'**
  String get statement;

  /// No description provided for @feedback.
  ///
  /// In en, this message translates to:
  /// **'Explanation after answering (optional)'**
  String get feedback;

  /// No description provided for @prompt.
  ///
  /// In en, this message translates to:
  /// **'Task'**
  String get prompt;

  /// No description provided for @checklistField.
  ///
  /// In en, this message translates to:
  /// **'Self-check list (one per line)'**
  String get checklistField;

  /// No description provided for @addTrack.
  ///
  /// In en, this message translates to:
  /// **'Add audio'**
  String get addTrack;

  /// No description provided for @trackTitle.
  ///
  /// In en, this message translates to:
  /// **'Track title'**
  String get trackTitle;

  /// No description provided for @uploadAudio.
  ///
  /// In en, this message translates to:
  /// **'Upload audio'**
  String get uploadAudio;

  /// No description provided for @uploadPicture.
  ///
  /// In en, this message translates to:
  /// **'Upload picture'**
  String get uploadPicture;

  /// No description provided for @removePicture.
  ///
  /// In en, this message translates to:
  /// **'Remove picture'**
  String get removePicture;

  /// No description provided for @uploading.
  ///
  /// In en, this message translates to:
  /// **'Uploading…'**
  String get uploading;

  /// No description provided for @uploadFailed.
  ///
  /// In en, this message translates to:
  /// **'Upload failed: {error}'**
  String uploadFailed(String error);

  /// No description provided for @videoLink.
  ///
  /// In en, this message translates to:
  /// **'Video link (YouTube or Vimeo, can be unlisted)'**
  String get videoLink;

  /// No description provided for @addVideo.
  ///
  /// In en, this message translates to:
  /// **'Add video'**
  String get addVideo;

  /// No description provided for @videoTitle.
  ///
  /// In en, this message translates to:
  /// **'Video title'**
  String get videoTitle;

  /// No description provided for @uploadHandout.
  ///
  /// In en, this message translates to:
  /// **'Upload PDF or Word'**
  String get uploadHandout;

  /// No description provided for @handoutTitle.
  ///
  /// In en, this message translates to:
  /// **'Handout title'**
  String get handoutTitle;

  /// No description provided for @visibility.
  ///
  /// In en, this message translates to:
  /// **'Who sees this section'**
  String get visibility;

  /// No description provided for @visBoth.
  ///
  /// In en, this message translates to:
  /// **'Live class and self-study'**
  String get visBoth;

  /// No description provided for @visLive.
  ///
  /// In en, this message translates to:
  /// **'Live class only'**
  String get visLive;

  /// No description provided for @visSelf.
  ///
  /// In en, this message translates to:
  /// **'Self-study only'**
  String get visSelf;

  /// No description provided for @advancedJson.
  ///
  /// In en, this message translates to:
  /// **'Advanced: edit as JSON'**
  String get advancedJson;

  /// No description provided for @jsonInvalid.
  ///
  /// In en, this message translates to:
  /// **'This isn\'t valid JSON: {error}'**
  String jsonInvalid(String error);

  /// No description provided for @jsonEditorHelp.
  ///
  /// In en, this message translates to:
  /// **'This section type has no form yet. You can edit its content directly. Keep the structure the same.'**
  String get jsonEditorHelp;

  /// No description provided for @preview.
  ///
  /// In en, this message translates to:
  /// **'Preview'**
  String get preview;

  /// No description provided for @editor.
  ///
  /// In en, this message translates to:
  /// **'Editor'**
  String get editor;

  /// No description provided for @unitTitleTarget.
  ///
  /// In en, this message translates to:
  /// **'Unit title in {language}'**
  String unitTitleTarget(String language);

  /// No description provided for @unitSummary.
  ///
  /// In en, this message translates to:
  /// **'Short description'**
  String get unitSummary;

  /// No description provided for @canDoField.
  ///
  /// In en, this message translates to:
  /// **'Goals: \"I can …\" (one per line)'**
  String get canDoField;

  /// No description provided for @level.
  ///
  /// In en, this message translates to:
  /// **'Level'**
  String get level;

  /// No description provided for @unitNumber.
  ///
  /// In en, this message translates to:
  /// **'Unit number'**
  String get unitNumber;

  /// No description provided for @required.
  ///
  /// In en, this message translates to:
  /// **'Required'**
  String get required;

  /// No description provided for @removeItem.
  ///
  /// In en, this message translates to:
  /// **'Remove'**
  String get removeItem;

  /// No description provided for @homeworkOptional.
  ///
  /// In en, this message translates to:
  /// **'Only if the tutor gives it'**
  String get homeworkOptional;

  /// No description provided for @explanation.
  ///
  /// In en, this message translates to:
  /// **'Explanation'**
  String get explanation;

  /// No description provided for @example.
  ///
  /// In en, this message translates to:
  /// **'Example'**
  String get example;

  /// No description provided for @showAnswer.
  ///
  /// In en, this message translates to:
  /// **'Show answer'**
  String get showAnswer;

  /// No description provided for @account.
  ///
  /// In en, this message translates to:
  /// **'Account'**
  String get account;

  /// No description provided for @signUp.
  ///
  /// In en, this message translates to:
  /// **'Create account'**
  String get signUp;

  /// No description provided for @signInSubtitle.
  ///
  /// In en, this message translates to:
  /// **'Welcome back.'**
  String get signInSubtitle;

  /// No description provided for @signUpSubtitle.
  ///
  /// In en, this message translates to:
  /// **'Start with a free {days}-day trial.'**
  String signUpSubtitle(int days);

  /// No description provided for @signUpSubtitleNoTrial.
  ///
  /// In en, this message translates to:
  /// **'Create an account to start learning.'**
  String get signUpSubtitleNoTrial;

  /// No description provided for @yourName.
  ///
  /// In en, this message translates to:
  /// **'Your name'**
  String get yourName;

  /// No description provided for @passwordHint.
  ///
  /// In en, this message translates to:
  /// **'At least 6 characters'**
  String get passwordHint;

  /// No description provided for @haveAccount.
  ///
  /// In en, this message translates to:
  /// **'Already have an account? Sign in'**
  String get haveAccount;

  /// No description provided for @noAccount.
  ///
  /// In en, this message translates to:
  /// **'New here? Create an account'**
  String get noAccount;

  /// No description provided for @forgotPassword.
  ///
  /// In en, this message translates to:
  /// **'Forgot password?'**
  String get forgotPassword;

  /// No description provided for @resetSent.
  ///
  /// In en, this message translates to:
  /// **'If an account exists for that email, we sent a link to reset the password.'**
  String get resetSent;

  /// No description provided for @enterEmailFirst.
  ///
  /// In en, this message translates to:
  /// **'Type your email first.'**
  String get enterEmailFirst;

  /// No description provided for @consentAdult.
  ///
  /// In en, this message translates to:
  /// **'I am 18 or older.'**
  String get consentAdult;

  /// No description provided for @consentTerms.
  ///
  /// In en, this message translates to:
  /// **'I accept the terms of use.'**
  String get consentTerms;

  /// No description provided for @consentPrivacy.
  ///
  /// In en, this message translates to:
  /// **'I have read the privacy notice (KVKK / GDPR).'**
  String get consentPrivacy;

  /// No description provided for @read.
  ///
  /// In en, this message translates to:
  /// **'Read'**
  String get read;

  /// No description provided for @consentRequired.
  ///
  /// In en, this message translates to:
  /// **'Please tick all three boxes.'**
  String get consentRequired;

  /// No description provided for @errEmailInUse.
  ///
  /// In en, this message translates to:
  /// **'An account with this email already exists.'**
  String get errEmailInUse;

  /// No description provided for @errWeakPassword.
  ///
  /// In en, this message translates to:
  /// **'The password must be at least 6 characters.'**
  String get errWeakPassword;

  /// No description provided for @errInvalidEmail.
  ///
  /// In en, this message translates to:
  /// **'That email address doesn\'t look right.'**
  String get errInvalidEmail;

  /// No description provided for @errNetwork.
  ///
  /// In en, this message translates to:
  /// **'No connection. Please try again.'**
  String get errNetwork;

  /// No description provided for @errUnknown.
  ///
  /// In en, this message translates to:
  /// **'Something went wrong. Please try again.'**
  String get errUnknown;

  /// No description provided for @errRecentLogin.
  ///
  /// In en, this message translates to:
  /// **'Please enter your password again.'**
  String get errRecentLogin;

  /// No description provided for @demoAccountsNote.
  ///
  /// In en, this message translates to:
  /// **'Demo mode: accounts are saved only in this browser.'**
  String get demoAccountsNote;

  /// No description provided for @privacyNotice.
  ///
  /// In en, this message translates to:
  /// **'Privacy notice'**
  String get privacyNotice;

  /// No description provided for @termsOfUse.
  ///
  /// In en, this message translates to:
  /// **'Terms of use'**
  String get termsOfUse;

  /// No description provided for @legalDraftNote.
  ///
  /// In en, this message translates to:
  /// **'Draft: to be checked by a lawyer before launch.'**
  String get legalDraftNote;

  /// No description provided for @yourAccess.
  ///
  /// In en, this message translates to:
  /// **'Your access'**
  String get yourAccess;

  /// No description provided for @statusTrial.
  ///
  /// In en, this message translates to:
  /// **'{days, plural, =1{Free trial: 1 day left} other{Free trial: {days} days left}}'**
  String statusTrial(int days);

  /// No description provided for @statusPaid.
  ///
  /// In en, this message translates to:
  /// **'Access until {date}'**
  String statusPaid(String date);

  /// No description provided for @statusNone.
  ///
  /// In en, this message translates to:
  /// **'No active access'**
  String get statusNone;

  /// No description provided for @howToPay.
  ///
  /// In en, this message translates to:
  /// **'How to pay'**
  String get howToPay;

  /// No description provided for @changeName.
  ///
  /// In en, this message translates to:
  /// **'Change name'**
  String get changeName;

  /// No description provided for @yourData.
  ///
  /// In en, this message translates to:
  /// **'Your data'**
  String get yourData;

  /// No description provided for @downloadData.
  ///
  /// In en, this message translates to:
  /// **'Get a copy of my data'**
  String get downloadData;

  /// No description provided for @downloadDataHelp.
  ///
  /// In en, this message translates to:
  /// **'Everything we store about you, as text you can copy and keep.'**
  String get downloadDataHelp;

  /// No description provided for @copy.
  ///
  /// In en, this message translates to:
  /// **'Copy'**
  String get copy;

  /// No description provided for @copied.
  ///
  /// In en, this message translates to:
  /// **'Copied'**
  String get copied;

  /// No description provided for @close.
  ///
  /// In en, this message translates to:
  /// **'Close'**
  String get close;

  /// No description provided for @deleteAccount.
  ///
  /// In en, this message translates to:
  /// **'Delete my account'**
  String get deleteAccount;

  /// No description provided for @deleteAccountHelp.
  ///
  /// In en, this message translates to:
  /// **'Deletes your account and your data. This cannot be undone.'**
  String get deleteAccountHelp;

  /// No description provided for @deleteAccountConfirm.
  ///
  /// In en, this message translates to:
  /// **'Type your password to delete your account for good.'**
  String get deleteAccountConfirm;

  /// No description provided for @deleteAccountConfirmDemo.
  ///
  /// In en, this message translates to:
  /// **'Delete this demo account?'**
  String get deleteAccountConfirmDemo;

  /// No description provided for @accountDeleted.
  ///
  /// In en, this message translates to:
  /// **'Your account was deleted.'**
  String get accountDeleted;

  /// No description provided for @signedInAs.
  ///
  /// In en, this message translates to:
  /// **'Signed in as {email}'**
  String signedInAs(String email);

  /// No description provided for @getAccess.
  ///
  /// In en, this message translates to:
  /// **'Get access'**
  String get getAccess;

  /// No description provided for @accessLocked.
  ///
  /// In en, this message translates to:
  /// **'Lessons need an account'**
  String get accessLocked;

  /// No description provided for @accessLockedBody.
  ///
  /// In en, this message translates to:
  /// **'{days, plural, =0{Sign in or create an account to open the lessons.} =1{Sign in or create an account. New accounts get 1 free day.} other{Sign in or create an account. New accounts get {days} free days.}}'**
  String accessLockedBody(int days);

  /// No description provided for @accessEnded.
  ///
  /// In en, this message translates to:
  /// **'Your access has ended'**
  String get accessEnded;

  /// No description provided for @accessEndedBody.
  ///
  /// In en, this message translates to:
  /// **'Pay by bank transfer and your tutor will switch your access back on.'**
  String get accessEndedBody;

  /// No description provided for @price.
  ///
  /// In en, this message translates to:
  /// **'Price'**
  String get price;

  /// No description provided for @bankName.
  ///
  /// In en, this message translates to:
  /// **'Bank'**
  String get bankName;

  /// No description provided for @accountHolder.
  ///
  /// In en, this message translates to:
  /// **'Account holder'**
  String get accountHolder;

  /// No description provided for @iban.
  ///
  /// In en, this message translates to:
  /// **'IBAN'**
  String get iban;

  /// No description provided for @paymentReference.
  ///
  /// In en, this message translates to:
  /// **'Write your email in the payment description: {email}'**
  String paymentReference(String email);

  /// No description provided for @bankDetailsMissing.
  ///
  /// In en, this message translates to:
  /// **'Bank details will be added soon. Please contact your tutor.'**
  String get bankDetailsMissing;

  /// No description provided for @iHavePaid.
  ///
  /// In en, this message translates to:
  /// **'I\'ve paid'**
  String get iHavePaid;

  /// No description provided for @paymentNoteHint.
  ///
  /// In en, this message translates to:
  /// **'Date, amount or anything your tutor should know (optional)'**
  String get paymentNoteHint;

  /// No description provided for @paymentNoticeSent.
  ///
  /// In en, this message translates to:
  /// **'Thanks! Your tutor will check the payment and switch your access on.'**
  String get paymentNoticeSent;

  /// No description provided for @paymentNoticeSentAt.
  ///
  /// In en, this message translates to:
  /// **'Payment notice sent on {date}.'**
  String paymentNoticeSentAt(String date);

  /// No description provided for @signInToPay.
  ///
  /// In en, this message translates to:
  /// **'Sign in first, so your tutor knows who paid.'**
  String get signInToPay;

  /// No description provided for @consentUpdatedTitle.
  ///
  /// In en, this message translates to:
  /// **'We updated our terms'**
  String get consentUpdatedTitle;

  /// No description provided for @consentUpdatedBody.
  ///
  /// In en, this message translates to:
  /// **'Please read and accept the updated terms of use and privacy notice to continue.'**
  String get consentUpdatedBody;

  /// No description provided for @acceptAndContinue.
  ///
  /// In en, this message translates to:
  /// **'Accept and continue'**
  String get acceptAndContinue;

  /// No description provided for @students.
  ///
  /// In en, this message translates to:
  /// **'Students'**
  String get students;

  /// No description provided for @studentsEmpty.
  ///
  /// In en, this message translates to:
  /// **'No students yet.'**
  String get studentsEmpty;

  /// No description provided for @searchStudents.
  ///
  /// In en, this message translates to:
  /// **'Search by name or email'**
  String get searchStudents;

  /// No description provided for @filterAll.
  ///
  /// In en, this message translates to:
  /// **'All'**
  String get filterAll;

  /// No description provided for @filterPaymentNotices.
  ///
  /// In en, this message translates to:
  /// **'Says paid'**
  String get filterPaymentNotices;

  /// No description provided for @filterNoAccess.
  ///
  /// In en, this message translates to:
  /// **'No access'**
  String get filterNoAccess;

  /// No description provided for @filterActive.
  ///
  /// In en, this message translates to:
  /// **'Active'**
  String get filterActive;

  /// No description provided for @giveMonths.
  ///
  /// In en, this message translates to:
  /// **'{months, plural, =1{+1 month} other{+{months} months}}'**
  String giveMonths(int months);

  /// No description provided for @turnOffAccess.
  ///
  /// In en, this message translates to:
  /// **'Turn off access'**
  String get turnOffAccess;

  /// No description provided for @pickEndDate.
  ///
  /// In en, this message translates to:
  /// **'Pick end date'**
  String get pickEndDate;

  /// No description provided for @joinedOn.
  ///
  /// In en, this message translates to:
  /// **'Joined {date}'**
  String joinedOn(String date);

  /// No description provided for @saysPaidOn.
  ///
  /// In en, this message translates to:
  /// **'Says paid on {date}'**
  String saysPaidOn(String date);

  /// No description provided for @privateNoteHint.
  ///
  /// In en, this message translates to:
  /// **'Private note (only you see it)'**
  String get privateNoteHint;

  /// No description provided for @accessUpdated.
  ///
  /// In en, this message translates to:
  /// **'Access updated'**
  String get accessUpdated;

  /// No description provided for @statusTrialShort.
  ///
  /// In en, this message translates to:
  /// **'Trial'**
  String get statusTrialShort;

  /// No description provided for @statusPaidShort.
  ///
  /// In en, this message translates to:
  /// **'Paid'**
  String get statusPaidShort;

  /// No description provided for @statusNoneShort.
  ///
  /// In en, this message translates to:
  /// **'No access'**
  String get statusNoneShort;

  /// No description provided for @daysLeftShort.
  ///
  /// In en, this message translates to:
  /// **'{days, plural, =1{1 day left} other{{days} days left}}'**
  String daysLeftShort(int days);

  /// No description provided for @startLiveClass.
  ///
  /// In en, this message translates to:
  /// **'Start live class'**
  String get startLiveClass;

  /// No description provided for @liveHostHelp.
  ///
  /// In en, this message translates to:
  /// **'Students enter this code to follow your screen. When you move to another section or lesson, they move too.'**
  String get liveHostHelp;

  /// No description provided for @endLiveClass.
  ///
  /// In en, this message translates to:
  /// **'End class'**
  String get endLiveClass;

  /// No description provided for @joinWithCode.
  ///
  /// In en, this message translates to:
  /// **'Join with a class code'**
  String get joinWithCode;

  /// No description provided for @classCode.
  ///
  /// In en, this message translates to:
  /// **'Class code'**
  String get classCode;

  /// No description provided for @join.
  ///
  /// In en, this message translates to:
  /// **'Join'**
  String get join;

  /// No description provided for @followingLive.
  ///
  /// In en, this message translates to:
  /// **'Following your tutor live · code {code}'**
  String followingLive(String code);

  /// No description provided for @hostingLive.
  ///
  /// In en, this message translates to:
  /// **'You are teaching live · code {code}'**
  String hostingLive(String code);

  /// No description provided for @liveNotFound.
  ///
  /// In en, this message translates to:
  /// **'There is no live class with that code right now.'**
  String get liveNotFound;

  /// No description provided for @liveEnded.
  ///
  /// In en, this message translates to:
  /// **'The live class has ended.'**
  String get liveEnded;

  /// No description provided for @liveDemoNote.
  ///
  /// In en, this message translates to:
  /// **'Demo: this works between tabs of the same browser.'**
  String get liveDemoNote;

  /// No description provided for @importStarter.
  ///
  /// In en, this message translates to:
  /// **'Import starter lessons'**
  String get importStarter;

  /// No description provided for @importStarterHelp.
  ///
  /// In en, this message translates to:
  /// **'Copies the lessons that come with the app into the database. Lessons already there are kept; new starter practice PDFs (Additional materials) are added to them.'**
  String get importStarterHelp;

  /// No description provided for @importDone.
  ///
  /// In en, this message translates to:
  /// **'{count, plural, =0{Nothing new to import} =1{1 item imported} other{{count} items imported}}'**
  String importDone(int count);

  /// No description provided for @becomeStudent.
  ///
  /// In en, this message translates to:
  /// **'Become a student'**
  String get becomeStudent;

  /// No description provided for @becomeStudentSub.
  ///
  /// In en, this message translates to:
  /// **'Two ways to learn with {name}. Not sure yet? Start the free trial and decide later.'**
  String becomeStudentSub(String name);

  /// No description provided for @planSelfStudy.
  ///
  /// In en, this message translates to:
  /// **'Self-study'**
  String get planSelfStudy;

  /// No description provided for @planSelfStudySub.
  ///
  /// In en, this message translates to:
  /// **'Learn at your own pace with the app.'**
  String get planSelfStudySub;

  /// No description provided for @planSelf1.
  ///
  /// In en, this message translates to:
  /// **'All lessons, from A1 to C1'**
  String get planSelf1;

  /// No description provided for @planSelf2.
  ///
  /// In en, this message translates to:
  /// **'Audio, quizzes, writing and word games'**
  String get planSelf2;

  /// No description provided for @planSelf3.
  ///
  /// In en, this message translates to:
  /// **'On your phone and computer'**
  String get planSelf3;

  /// No description provided for @planLive.
  ///
  /// In en, this message translates to:
  /// **'One-to-one live classes'**
  String get planLive;

  /// No description provided for @planLiveSub.
  ///
  /// In en, this message translates to:
  /// **'Private lessons with {name} on Zoom or Google Meet.'**
  String planLiveSub(String name);

  /// No description provided for @planLive1.
  ///
  /// In en, this message translates to:
  /// **'Lessons at your level and pace'**
  String get planLive1;

  /// No description provided for @planLive2.
  ///
  /// In en, this message translates to:
  /// **'Plenty of speaking practice'**
  String get planLive2;

  /// No description provided for @planLive3.
  ///
  /// In en, this message translates to:
  /// **'The app is included: lessons and homework'**
  String get planLive3;

  /// No description provided for @startFreeTrial.
  ///
  /// In en, this message translates to:
  /// **'Start free trial'**
  String get startFreeTrial;

  /// No description provided for @freeTrialNote.
  ///
  /// In en, this message translates to:
  /// **'{days, plural, =0{Create an account to start.} =1{1 day free. No card needed.} other{{days} days free. No card needed.}}'**
  String freeTrialNote(int days);

  /// No description provided for @messageOnWhatsApp.
  ///
  /// In en, this message translates to:
  /// **'Message on WhatsApp'**
  String get messageOnWhatsApp;

  /// No description provided for @sendEmail.
  ///
  /// In en, this message translates to:
  /// **'Send an email'**
  String get sendEmail;

  /// No description provided for @bookATime.
  ///
  /// In en, this message translates to:
  /// **'Book a time'**
  String get bookATime;

  /// No description provided for @yourLevelOptional.
  ///
  /// In en, this message translates to:
  /// **'Your level (optional)'**
  String get yourLevelOptional;

  /// No description provided for @levelNotSure.
  ///
  /// In en, this message translates to:
  /// **'Not sure'**
  String get levelNotSure;

  /// No description provided for @levelBeginner.
  ///
  /// In en, this message translates to:
  /// **'Complete beginner'**
  String get levelBeginner;

  /// No description provided for @howLiveWorks.
  ///
  /// In en, this message translates to:
  /// **'How live classes work'**
  String get howLiveWorks;

  /// No description provided for @liveStep1.
  ///
  /// In en, this message translates to:
  /// **'Send {name} a message with your level and the times that suit you.'**
  String liveStep1(String name);

  /// No description provided for @liveStep2.
  ///
  /// In en, this message translates to:
  /// **'Agree on a time and how many lessons you want.'**
  String get liveStep2;

  /// No description provided for @liveStep3.
  ///
  /// In en, this message translates to:
  /// **'Pay by bank transfer and join the class on Zoom or Google Meet.'**
  String get liveStep3;

  /// No description provided for @contactTitle.
  ///
  /// In en, this message translates to:
  /// **'Contact {name}'**
  String contactTitle(String name);

  /// No description provided for @contactSub.
  ///
  /// In en, this message translates to:
  /// **'Questions about lessons, levels or prices? Get in touch.'**
  String get contactSub;

  /// No description provided for @contact.
  ///
  /// In en, this message translates to:
  /// **'Contact'**
  String get contact;

  /// No description provided for @exampleContactNote.
  ///
  /// In en, this message translates to:
  /// **'Example details: the real ones go into app_config.json.'**
  String get exampleContactNote;

  /// No description provided for @phone.
  ///
  /// In en, this message translates to:
  /// **'Phone'**
  String get phone;

  /// No description provided for @whatsapp.
  ///
  /// In en, this message translates to:
  /// **'WhatsApp'**
  String get whatsapp;

  /// No description provided for @instagram.
  ///
  /// In en, this message translates to:
  /// **'Instagram'**
  String get instagram;

  /// No description provided for @telegram.
  ///
  /// In en, this message translates to:
  /// **'Telegram'**
  String get telegram;

  /// No description provided for @youtube.
  ///
  /// In en, this message translates to:
  /// **'YouTube'**
  String get youtube;

  /// No description provided for @facebook.
  ///
  /// In en, this message translates to:
  /// **'Facebook'**
  String get facebook;

  /// No description provided for @linkedin.
  ///
  /// In en, this message translates to:
  /// **'LinkedIn'**
  String get linkedin;

  /// No description provided for @website.
  ///
  /// In en, this message translates to:
  /// **'Website'**
  String get website;

  /// No description provided for @enrolEmailSubject.
  ///
  /// In en, this message translates to:
  /// **'Live Turkish classes'**
  String get enrolEmailSubject;

  /// No description provided for @myLevelIs.
  ///
  /// In en, this message translates to:
  /// **'My level: {level}'**
  String myLevelIs(String level);

  /// No description provided for @meetingLink.
  ///
  /// In en, this message translates to:
  /// **'Video call link (Zoom or Google Meet)'**
  String get meetingLink;

  /// No description provided for @meetingLinkHint.
  ///
  /// In en, this message translates to:
  /// **'Paste your Zoom or Meet link'**
  String get meetingLinkHint;

  /// No description provided for @meetingNewMeet.
  ///
  /// In en, this message translates to:
  /// **'New Google Meet'**
  String get meetingNewMeet;

  /// No description provided for @meetingNewZoom.
  ///
  /// In en, this message translates to:
  /// **'Open Zoom'**
  String get meetingNewZoom;

  /// No description provided for @meetingRemember.
  ///
  /// In en, this message translates to:
  /// **'Saved on this device and shared with students who join.'**
  String get meetingRemember;

  /// No description provided for @meetingOptional.
  ///
  /// In en, this message translates to:
  /// **'You can start without a link and teach the screen only.'**
  String get meetingOptional;

  /// No description provided for @startAndOpenCall.
  ///
  /// In en, this message translates to:
  /// **'Start class'**
  String get startAndOpenCall;

  /// No description provided for @openCall.
  ///
  /// In en, this message translates to:
  /// **'Open call'**
  String get openCall;

  /// No description provided for @joinVideoCall.
  ///
  /// In en, this message translates to:
  /// **'Join video call'**
  String get joinVideoCall;

  /// No description provided for @meetingInvalid.
  ///
  /// In en, this message translates to:
  /// **'The link must start with https://'**
  String get meetingInvalid;

  /// No description provided for @roleTutor.
  ///
  /// In en, this message translates to:
  /// **'Tutor'**
  String get roleTutor;

  /// No description provided for @makeTutor.
  ///
  /// In en, this message translates to:
  /// **'Make tutor'**
  String get makeTutor;

  /// No description provided for @removeTutor.
  ///
  /// In en, this message translates to:
  /// **'Remove tutor'**
  String get removeTutor;

  /// No description provided for @makeTutorHelp.
  ///
  /// In en, this message translates to:
  /// **'Give this person the Tutor area (lessons, students, live class).'**
  String get makeTutorHelp;

  /// No description provided for @isTutorNow.
  ///
  /// In en, this message translates to:
  /// **'This person is a tutor.'**
  String get isTutorNow;

  /// No description provided for @tutorAdded.
  ///
  /// In en, this message translates to:
  /// **'Tutor added. They can sign in at /#/tutor'**
  String get tutorAdded;

  /// No description provided for @tutorRemoved.
  ///
  /// In en, this message translates to:
  /// **'Tutor removed'**
  String get tutorRemoved;

  /// No description provided for @addPoint.
  ///
  /// In en, this message translates to:
  /// **'Add grammar point'**
  String get addPoint;

  /// No description provided for @pointHeading.
  ///
  /// In en, this message translates to:
  /// **'Heading (e.g. \"var / yok\")'**
  String get pointHeading;

  /// No description provided for @examplesLabel.
  ///
  /// In en, this message translates to:
  /// **'Examples'**
  String get examplesLabel;

  /// No description provided for @addExample.
  ///
  /// In en, this message translates to:
  /// **'Add example'**
  String get addExample;

  /// No description provided for @tableField.
  ///
  /// In en, this message translates to:
  /// **'Table (optional): one row per line, cells separated by |'**
  String get tableField;

  /// No description provided for @tableHint.
  ///
  /// In en, this message translates to:
  /// **'word | + ending | meaning'**
  String get tableHint;

  /// No description provided for @taskLabel.
  ///
  /// In en, this message translates to:
  /// **'Task for the student'**
  String get taskLabel;

  /// No description provided for @addTurn.
  ///
  /// In en, this message translates to:
  /// **'Add a line to answer'**
  String get addTurn;

  /// No description provided for @numbersField.
  ///
  /// In en, this message translates to:
  /// **'Numbers: one per line, e.g. 5 = beş'**
  String get numbersField;

  /// No description provided for @noteLabel.
  ///
  /// In en, this message translates to:
  /// **'Note'**
  String get noteLabel;

  /// No description provided for @pairsField.
  ///
  /// In en, this message translates to:
  /// **'Pairs to match: one per line, left = right'**
  String get pairsField;

  /// No description provided for @pairsHint.
  ///
  /// In en, this message translates to:
  /// **'Bu ne? = Bu bir simit.'**
  String get pairsHint;

  /// No description provided for @pasteList.
  ///
  /// In en, this message translates to:
  /// **'Paste a list'**
  String get pasteList;

  /// No description provided for @pasteListHelp.
  ///
  /// In en, this message translates to:
  /// **'One per line: word = meaning (a tab also works). They are added after the existing rows.'**
  String get pasteListHelp;

  /// No description provided for @pasteListAdded.
  ///
  /// In en, this message translates to:
  /// **'{count} rows added'**
  String pasteListAdded(int count);

  /// No description provided for @addLabel.
  ///
  /// In en, this message translates to:
  /// **'Add'**
  String get addLabel;

  /// No description provided for @advancedJsonDev.
  ///
  /// In en, this message translates to:
  /// **'Advanced (for developers): edit as code'**
  String get advancedJsonDev;

  /// No description provided for @additionalMaterials.
  ///
  /// In en, this message translates to:
  /// **'Additional materials'**
  String get additionalMaterials;

  /// No description provided for @additionalMaterialsHelp.
  ///
  /// In en, this message translates to:
  /// **'Extra practice sheets for this lesson. Tap one to open it.'**
  String get additionalMaterialsHelp;

  /// No description provided for @noAdditionalMaterials.
  ///
  /// In en, this message translates to:
  /// **'No extra materials for this lesson yet.'**
  String get noAdditionalMaterials;

  /// No description provided for @additionalMaterialsEditorHelp.
  ///
  /// In en, this message translates to:
  /// **'PDF or Word files. They appear in the lesson as the last item, after Homework.'**
  String get additionalMaterialsEditorHelp;

  /// No description provided for @grammarTab.
  ///
  /// In en, this message translates to:
  /// **'Grammar'**
  String get grammarTab;

  /// No description provided for @grammarTabSubtitle.
  ///
  /// In en, this message translates to:
  /// **'All grammar topics, every level'**
  String get grammarTabSubtitle;

  /// No description provided for @grammarSearch.
  ///
  /// In en, this message translates to:
  /// **'Search grammar (e.g. -da, var, past tense)'**
  String get grammarSearch;

  /// No description provided for @allLevels.
  ///
  /// In en, this message translates to:
  /// **'All'**
  String get allLevels;

  /// No description provided for @grammarCount.
  ///
  /// In en, this message translates to:
  /// **'{count} topics'**
  String grammarCount(int count);

  /// No description provided for @openLesson.
  ///
  /// In en, this message translates to:
  /// **'Open the lesson'**
  String get openLesson;

  /// No description provided for @fromLesson.
  ///
  /// In en, this message translates to:
  /// **'From lesson: {title}'**
  String fromLesson(String title);

  /// No description provided for @noGrammarFound.
  ///
  /// In en, this message translates to:
  /// **'No grammar topics match your search.'**
  String get noGrammarFound;

  /// No description provided for @backToLesson.
  ///
  /// In en, this message translates to:
  /// **'Back to the lesson'**
  String get backToLesson;

  /// No description provided for @practiceThisGrammar.
  ///
  /// In en, this message translates to:
  /// **'Practice this grammar'**
  String get practiceThisGrammar;

  /// No description provided for @practice.
  ///
  /// In en, this message translates to:
  /// **'Practice'**
  String get practice;

  /// No description provided for @practicePick.
  ///
  /// In en, this message translates to:
  /// **'Pick the right word'**
  String get practicePick;

  /// No description provided for @practiceType.
  ///
  /// In en, this message translates to:
  /// **'Type the missing word'**
  String get practiceType;

  /// No description provided for @practiceTypeHint.
  ///
  /// In en, this message translates to:
  /// **'Type here'**
  String get practiceTypeHint;

  /// No description provided for @practiceRetryNote.
  ///
  /// In en, this message translates to:
  /// **'Let\'s try the ones you missed once more.'**
  String get practiceRetryNote;

  /// No description provided for @practiceDone.
  ///
  /// In en, this message translates to:
  /// **'Round finished'**
  String get practiceDone;

  /// No description provided for @practiceAgain.
  ///
  /// In en, this message translates to:
  /// **'New round'**
  String get practiceAgain;

  /// No description provided for @practiceNone.
  ///
  /// In en, this message translates to:
  /// **'There are no practice questions for this topic yet.'**
  String get practiceNone;

  /// No description provided for @practiceTopic.
  ///
  /// In en, this message translates to:
  /// **'Topic: {topic}'**
  String practiceTopic(String topic);

  /// No description provided for @mixedPracticeLevel.
  ///
  /// In en, this message translates to:
  /// **'Mixed practice: {level}'**
  String mixedPracticeLevel(String level);

  /// No description provided for @mixedPractice.
  ///
  /// In en, this message translates to:
  /// **'Mixed practice'**
  String get mixedPractice;

  /// No description provided for @practiceField.
  ///
  /// In en, this message translates to:
  /// **'Practice questions'**
  String get practiceField;

  /// No description provided for @practiceFieldHint.
  ///
  /// In en, this message translates to:
  /// **'One per line. Put the missing word in curly brackets, then = English, then | wrong options:'**
  String get practiceFieldHint;

  /// No description provided for @lettersHelp.
  ///
  /// In en, this message translates to:
  /// **'How do these letters sound?'**
  String get lettersHelp;

  /// No description provided for @lettersHelpTitle.
  ///
  /// In en, this message translates to:
  /// **'Special letters'**
  String get lettersHelpTitle;

  /// No description provided for @lettersHelpIntro.
  ///
  /// In en, this message translates to:
  /// **'Tap a letter key to type it. Hold a key, or point at it, to see its note.'**
  String get lettersHelpIntro;

  /// No description provided for @lettersBarNote.
  ///
  /// In en, this message translates to:
  /// **'Your keyboard may not have these {language} letters (an English keyboard doesn\'t). Tap one to type it.'**
  String lettersBarNote(String language);

  /// No description provided for @dictationTitle.
  ///
  /// In en, this message translates to:
  /// **'Listen and write the word'**
  String get dictationTitle;

  /// No description provided for @listenAgain.
  ///
  /// In en, this message translates to:
  /// **'Listen'**
  String get listenAgain;

  /// No description provided for @speechUnavailable.
  ///
  /// In en, this message translates to:
  /// **'Sound can\'t play on this device. In a live class, your tutor says the word.'**
  String get speechUnavailable;

  /// No description provided for @dictationAnswer.
  ///
  /// In en, this message translates to:
  /// **'The word was: {word}'**
  String dictationAnswer(String word);
}

class _AppLocalizationsDelegate
    extends LocalizationsDelegate<AppLocalizations> {
  const _AppLocalizationsDelegate();

  @override
  Future<AppLocalizations> load(Locale locale) {
    return SynchronousFuture<AppLocalizations>(lookupAppLocalizations(locale));
  }

  @override
  bool isSupported(Locale locale) =>
      <String>['en', 'tr'].contains(locale.languageCode);

  @override
  bool shouldReload(_AppLocalizationsDelegate old) => false;
}

AppLocalizations lookupAppLocalizations(Locale locale) {
  // Lookup logic when only language code is specified.
  switch (locale.languageCode) {
    case 'en':
      return AppLocalizationsEn();
    case 'tr':
      return AppLocalizationsTr();
  }

  throw FlutterError(
    'AppLocalizations.delegate failed to load unsupported locale "$locale". This is likely '
    'an issue with the localizations generation tool. Please file an issue '
    'on GitHub with a reproducible sample app and the gen-l10n configuration '
    'that was used.',
  );
}
