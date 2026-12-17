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

  @override
  String get account => 'Account';

  @override
  String get signUp => 'Create account';

  @override
  String get signInSubtitle => 'Welcome back.';

  @override
  String signUpSubtitle(int days) {
    return 'Start with a free $days-day trial.';
  }

  @override
  String get signUpSubtitleNoTrial => 'Create an account to start learning.';

  @override
  String get yourName => 'Your name';

  @override
  String get passwordHint => 'At least 6 characters';

  @override
  String get haveAccount => 'Already have an account? Sign in';

  @override
  String get noAccount => 'New here? Create an account';

  @override
  String get forgotPassword => 'Forgot password?';

  @override
  String get resetSent =>
      'If an account exists for that email, we sent a link to reset the password.';

  @override
  String get enterEmailFirst => 'Type your email first.';

  @override
  String get consentAdult => 'I am 18 or older.';

  @override
  String get consentTerms => 'I accept the terms of use.';

  @override
  String get consentPrivacy => 'I have read the privacy notice (KVKK / GDPR).';

  @override
  String get read => 'Read';

  @override
  String get consentRequired => 'Please tick all three boxes.';

  @override
  String get errEmailInUse => 'An account with this email already exists.';

  @override
  String get errWeakPassword => 'The password must be at least 6 characters.';

  @override
  String get errInvalidEmail => 'That email address doesn\'t look right.';

  @override
  String get errNetwork => 'No connection. Please try again.';

  @override
  String get errUnknown => 'Something went wrong. Please try again.';

  @override
  String get errRecentLogin => 'Please enter your password again.';

  @override
  String get demoAccountsNote =>
      'Demo mode: accounts are saved only in this browser.';

  @override
  String get privacyNotice => 'Privacy notice';

  @override
  String get termsOfUse => 'Terms of use';

  @override
  String get legalDraftNote =>
      'Draft: to be checked by a lawyer before launch.';

  @override
  String get yourAccess => 'Your access';

  @override
  String statusTrial(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: 'Free trial: $days days left',
      one: 'Free trial: 1 day left',
    );
    return '$_temp0';
  }

  @override
  String statusPaid(String date) {
    return 'Access until $date';
  }

  @override
  String get statusNone => 'No active access';

  @override
  String get howToPay => 'How to pay';

  @override
  String get changeName => 'Change name';

  @override
  String get yourData => 'Your data';

  @override
  String get downloadData => 'Get a copy of my data';

  @override
  String get downloadDataHelp =>
      'Everything we store about you, as text you can copy and keep.';

  @override
  String get copy => 'Copy';

  @override
  String get copied => 'Copied';

  @override
  String get close => 'Close';

  @override
  String get deleteAccount => 'Delete my account';

  @override
  String get deleteAccountHelp =>
      'Deletes your account and your data. This cannot be undone.';

  @override
  String get deleteAccountConfirm =>
      'Type your password to delete your account for good.';

  @override
  String get deleteAccountConfirmDemo => 'Delete this demo account?';

  @override
  String get accountDeleted => 'Your account was deleted.';

  @override
  String signedInAs(String email) {
    return 'Signed in as $email';
  }

  @override
  String get getAccess => 'Get access';

  @override
  String get accessLocked => 'Lessons need an account';

  @override
  String accessLockedBody(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: 'Sign in or create an account. New accounts get $days free days.',
      one: 'Sign in or create an account. New accounts get 1 free day.',
      zero: 'Sign in or create an account to open the lessons.',
    );
    return '$_temp0';
  }

  @override
  String get accessEnded => 'Your access has ended';

  @override
  String get accessEndedBody =>
      'Pay by bank transfer and your tutor will switch your access back on.';

  @override
  String get price => 'Price';

  @override
  String get bankName => 'Bank';

  @override
  String get accountHolder => 'Account holder';

  @override
  String get iban => 'IBAN';

  @override
  String paymentReference(String email) {
    return 'Write your email in the payment description: $email';
  }

  @override
  String get bankDetailsMissing =>
      'Bank details will be added soon. Please contact your tutor.';

  @override
  String get iHavePaid => 'I\'ve paid';

  @override
  String get paymentNoteHint =>
      'Date, amount or anything your tutor should know (optional)';

  @override
  String get paymentNoticeSent =>
      'Thanks! Your tutor will check the payment and switch your access on.';

  @override
  String paymentNoticeSentAt(String date) {
    return 'Payment notice sent on $date.';
  }

  @override
  String get signInToPay => 'Sign in first, so your tutor knows who paid.';

  @override
  String get consentUpdatedTitle => 'We updated our terms';

  @override
  String get consentUpdatedBody =>
      'Please read and accept the updated terms of use and privacy notice to continue.';

  @override
  String get acceptAndContinue => 'Accept and continue';

  @override
  String get students => 'Students';

  @override
  String get studentsEmpty => 'No students yet.';

  @override
  String get searchStudents => 'Search by name or email';

  @override
  String get filterAll => 'All';

  @override
  String get filterPaymentNotices => 'Says paid';

  @override
  String get filterNoAccess => 'No access';

  @override
  String get filterActive => 'Active';

  @override
  String giveMonths(int months) {
    String _temp0 = intl.Intl.pluralLogic(
      months,
      locale: localeName,
      other: '+$months months',
      one: '+1 month',
    );
    return '$_temp0';
  }

  @override
  String get turnOffAccess => 'Turn off access';

  @override
  String get pickEndDate => 'Pick end date';

  @override
  String joinedOn(String date) {
    return 'Joined $date';
  }

  @override
  String saysPaidOn(String date) {
    return 'Says paid on $date';
  }

  @override
  String get privateNoteHint => 'Private note (only you see it)';

  @override
  String get accessUpdated => 'Access updated';

  @override
  String get statusTrialShort => 'Trial';

  @override
  String get statusPaidShort => 'Paid';

  @override
  String get statusNoneShort => 'No access';

  @override
  String daysLeftShort(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: '$days days left',
      one: '1 day left',
    );
    return '$_temp0';
  }

  @override
  String get startLiveClass => 'Start live class';

  @override
  String get liveHostHelp =>
      'Students enter this code to follow your screen. When you move to another section or lesson, they move too.';

  @override
  String get endLiveClass => 'End class';

  @override
  String get joinWithCode => 'Join with a class code';

  @override
  String get classCode => 'Class code';

  @override
  String get join => 'Join';

  @override
  String followingLive(String code) {
    return 'Following your tutor live · code $code';
  }

  @override
  String hostingLive(String code) {
    return 'You are teaching live · code $code';
  }

  @override
  String get liveNotFound => 'There is no live class with that code right now.';

  @override
  String get liveEnded => 'The live class has ended.';

  @override
  String get liveDemoNote =>
      'Demo: this works between tabs of the same browser.';

  @override
  String get importStarter => 'Import starter lessons';

  @override
  String get importStarterHelp =>
      'Copies the lessons that come with the app into the database. Lessons already there are kept; new starter practice PDFs (Additional materials) are added to them.';

  @override
  String importDone(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count items imported',
      one: '1 item imported',
      zero: 'Nothing new to import',
    );
    return '$_temp0';
  }

  @override
  String get becomeStudent => 'Become a student';

  @override
  String becomeStudentSub(String name) {
    return 'Two ways to learn with $name. Not sure yet? Start the free trial and decide later.';
  }

  @override
  String get planSelfStudy => 'Self-study';

  @override
  String get planSelfStudySub => 'Learn at your own pace with the app.';

  @override
  String get planSelf1 => 'All lessons, from A1 to C1';

  @override
  String get planSelf2 => 'Audio, quizzes, writing and word games';

  @override
  String get planSelf3 => 'On your phone and computer';

  @override
  String get planLive => 'One-to-one live classes';

  @override
  String planLiveSub(String name) {
    return 'Private lessons with $name on Zoom or Google Meet.';
  }

  @override
  String get planLive1 => 'Lessons at your level and pace';

  @override
  String get planLive2 => 'Plenty of speaking practice';

  @override
  String get planLive3 => 'The app is included: lessons and homework';

  @override
  String get startFreeTrial => 'Start free trial';

  @override
  String freeTrialNote(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: '$days days free. No card needed.',
      one: '1 day free. No card needed.',
      zero: 'Create an account to start.',
    );
    return '$_temp0';
  }

  @override
  String get messageOnWhatsApp => 'Message on WhatsApp';

  @override
  String get sendEmail => 'Send an email';

  @override
  String get bookATime => 'Book a time';

  @override
  String get yourLevelOptional => 'Your level (optional)';

  @override
  String get levelNotSure => 'Not sure';

  @override
  String get levelBeginner => 'Complete beginner';

  @override
  String get howLiveWorks => 'How live classes work';

  @override
  String liveStep1(String name) {
    return 'Send $name a message with your level and the times that suit you.';
  }

  @override
  String get liveStep2 => 'Agree on a time and how many lessons you want.';

  @override
  String get liveStep3 =>
      'Pay by bank transfer and join the class on Zoom or Google Meet.';

  @override
  String contactTitle(String name) {
    return 'Contact $name';
  }

  @override
  String get contactSub =>
      'Questions about lessons, levels or prices? Get in touch.';

  @override
  String get contact => 'Contact';

  @override
  String get exampleContactNote =>
      'Example details: the real ones go into app_config.json.';

  @override
  String get phone => 'Phone';

  @override
  String get whatsapp => 'WhatsApp';

  @override
  String get instagram => 'Instagram';

  @override
  String get telegram => 'Telegram';

  @override
  String get youtube => 'YouTube';

  @override
  String get facebook => 'Facebook';

  @override
  String get linkedin => 'LinkedIn';

  @override
  String get website => 'Website';

  @override
  String get enrolEmailSubject => 'Live Turkish classes';

  @override
  String myLevelIs(String level) {
    return 'My level: $level';
  }

  @override
  String get meetingLink => 'Video call link (Zoom or Google Meet)';

  @override
  String get meetingLinkHint => 'Paste your Zoom or Meet link';

  @override
  String get meetingNewMeet => 'New Google Meet';

  @override
  String get meetingNewZoom => 'Open Zoom';

  @override
  String get meetingRemember =>
      'Saved on this device and shared with students who join.';

  @override
  String get meetingOptional =>
      'You can start without a link and teach the screen only.';

  @override
  String get startAndOpenCall => 'Start class';

  @override
  String get openCall => 'Open call';

  @override
  String get joinVideoCall => 'Join video call';

  @override
  String get meetingInvalid => 'The link must start with https://';

  @override
  String get roleTutor => 'Tutor';

  @override
  String get makeTutor => 'Make tutor';

  @override
  String get removeTutor => 'Remove tutor';

  @override
  String get makeTutorHelp =>
      'Give this person the Tutor area (lessons, students, live class).';

  @override
  String get isTutorNow => 'This person is a tutor.';

  @override
  String get tutorAdded => 'Tutor added. They can sign in at /#/tutor';

  @override
  String get tutorRemoved => 'Tutor removed';

  @override
  String get addPoint => 'Add grammar point';

  @override
  String get pointHeading => 'Heading (e.g. \"var / yok\")';

  @override
  String get examplesLabel => 'Examples';

  @override
  String get addExample => 'Add example';

  @override
  String get tableField =>
      'Table (optional): one row per line, cells separated by |';

  @override
  String get tableHint => 'word | + ending | meaning';

  @override
  String get taskLabel => 'Task for the student';

  @override
  String get addTurn => 'Add a line to answer';

  @override
  String get numbersField => 'Numbers: one per line, e.g. 5 = beş';

  @override
  String get noteLabel => 'Note';

  @override
  String get pairsField => 'Pairs to match: one per line, left = right';

  @override
  String get pairsHint => 'Bu ne? = Bu bir simit.';

  @override
  String get pasteList => 'Paste a list';

  @override
  String get pasteListHelp =>
      'One per line: word = meaning (a tab also works). They are added after the existing rows.';

  @override
  String pasteListAdded(int count) {
    return '$count rows added';
  }

  @override
  String get addLabel => 'Add';

  @override
  String get advancedJsonDev => 'Advanced (for developers): edit as code';

  @override
  String get additionalMaterials => 'Additional materials';

  @override
  String get additionalMaterialsHelp =>
      'Extra practice sheets for this lesson. Tap one to open it.';

  @override
  String get noAdditionalMaterials => 'No extra materials for this lesson yet.';

  @override
  String get additionalMaterialsEditorHelp =>
      'PDF or Word files. They appear in the lesson as the last item, after Homework.';

  @override
  String get grammarTab => 'Grammar';

  @override
  String get grammarTabSubtitle => 'All grammar topics, every level';

  @override
  String get grammarSearch => 'Search grammar (e.g. -da, var, past tense)';

  @override
  String get allLevels => 'All';

  @override
  String grammarCount(int count) {
    return '$count topics';
  }

  @override
  String get openLesson => 'Open the lesson';

  @override
  String fromLesson(String title) {
    return 'From lesson: $title';
  }

  @override
  String get noGrammarFound => 'No grammar topics match your search.';

  @override
  String get backToLesson => 'Back to the lesson';

  @override
  String get practiceThisGrammar => 'Practice this grammar';

  @override
  String get practice => 'Practice';

  @override
  String get practicePick => 'Pick the right word';

  @override
  String get practiceType => 'Type the missing word';

  @override
  String get practiceTypeHint => 'Type here';

  @override
  String get practiceRetryNote => 'Let\'s try the ones you missed once more.';

  @override
  String get practiceDone => 'Round finished';

  @override
  String get practiceAgain => 'New round';

  @override
  String get practiceNone =>
      'There are no practice questions for this topic yet.';

  @override
  String practiceTopic(String topic) {
    return 'Topic: $topic';
  }

  @override
  String mixedPracticeLevel(String level) {
    return 'Mixed practice: $level';
  }

  @override
  String get mixedPractice => 'Mixed practice';

  @override
  String get practiceField => 'Practice questions';

  @override
  String get practiceFieldHint =>
      'One per line. Put the missing word in curly brackets, then = English, then | wrong options:';

  @override
  String get lettersHelp => 'How do these letters sound?';

  @override
  String get lettersHelpTitle => 'Special letters';

  @override
  String get lettersHelpIntro =>
      'Tap a letter key to type it. Hold a key, or point at it, to see its note.';

  @override
  String lettersBarNote(String language) {
    return 'Your keyboard may not have these $language letters (an English keyboard doesn\'t). Tap one to type it.';
  }

  @override
  String get dictationTitle => 'Listen and write the word';

  @override
  String get listenAgain => 'Listen';

  @override
  String get speechUnavailable =>
      'Sound can\'t play on this device. In a live class, your tutor says the word.';

  @override
  String dictationAnswer(String word) {
    return 'The word was: $word';
  }
}
