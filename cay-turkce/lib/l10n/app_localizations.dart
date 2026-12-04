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
  /// GlobalMaterialLocalizations.delegate, GlobalCupertinoLocalizations.delegate,
  /// and GlobalWidgetsLocalizations.delegate.
  ///
  /// Additional delegates can be added by appending to this list in
  /// MaterialApp. This list does not have to be used at all if a custom list
  /// of delegates is preferred or required.
  static const List<LocalizationsDelegate<dynamic>> localizationsDelegates =
      <LocalizationsDelegate<dynamic>>[
        delegate,
        GlobalMaterialLocalizations.delegate,
        GlobalCupertinoLocalizations.delegate,
        GlobalWidgetsLocalizations.delegate,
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
