// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for Arabic (`ar`).
class AppLocalizationsAr extends AppLocalizations {
  AppLocalizationsAr([String locale = 'ar']) : super(locale);

  @override
  String get liveClass => 'درس مباشر';

  @override
  String get selfStudy => 'دراسة ذاتية';

  @override
  String get bannerLive => 'درس مباشر: المعلّم يقود الدرس. تابِع معه.';

  @override
  String get bannerSelf => 'دراسة ذاتية: تعلّم بالسرعة التي تناسبك.';

  @override
  String get home => 'الرئيسية';

  @override
  String continueLesson(String title) {
    return 'تابِع: $title';
  }

  @override
  String get startLearning => 'ابدأ التعلّم';

  @override
  String browseLevel(String level) {
    return 'تصفّح $level';
  }

  @override
  String get chooseLevel => 'اختر مستواك';

  @override
  String get comingSoon => 'قريبًا';

  @override
  String unitsReady(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count وحدة جاهزة',
      many: '$count وحدة جاهزة',
      few: '$count وحدات جاهزة',
      two: 'وحدتان جاهزتان',
      one: 'وحدة واحدة جاهزة',
    );
    return '$_temp0';
  }

  @override
  String unitN(int n) {
    return 'الوحدة $n';
  }

  @override
  String lessonN(int n) {
    return 'الدرس $n';
  }

  @override
  String get lessons => 'الدروس';

  @override
  String get units => 'الوحدات';

  @override
  String get afterThisUnit => 'بعد هذه الوحدة';

  @override
  String get meetTheCast => 'الشخصيات';

  @override
  String minutes(int n) {
    return '$n د';
  }

  @override
  String get open => 'افتح';

  @override
  String get sections => 'أقسام الدرس';

  @override
  String get markDone => 'علّم كمُنجَز';

  @override
  String get done => 'تمّ';

  @override
  String get next => 'التالي';

  @override
  String get previous => 'السابق';

  @override
  String get nextLesson => 'الدرس التالي';

  @override
  String get noLessonsYet => 'لا توجد دروس هنا بعد.';

  @override
  String get notFound => 'هذه الصفحة غير موجودة.';

  @override
  String get secWarmup => 'تمهيد';

  @override
  String get secVocabulary => 'كلمات';

  @override
  String get secDialogue => 'حوار';

  @override
  String get secQuiz => 'اختبار';

  @override
  String get secGrammar => 'قواعد';

  @override
  String get secPractice => 'تدريب';

  @override
  String get secListening => 'استماع';

  @override
  String get secReading => 'قراءة';

  @override
  String get secSpeaking => 'محادثة';

  @override
  String get secWriting => 'كتابة';

  @override
  String get secHomework => 'واجب منزلي';

  @override
  String get secNumbers => 'أرقام';

  @override
  String get secMatching => 'مطابقة';

  @override
  String get secVideo => 'فيديو';

  @override
  String get secOther => 'قسم';

  @override
  String get youTag => 'أنت';

  @override
  String get tutorTag => 'المعلّم';

  @override
  String get readAs => 'اقرأ دور:';

  @override
  String get everyone => 'الجميع';

  @override
  String get showTranslation => 'أظهر الترجمة';

  @override
  String get hideTranslation => 'أخفِ الترجمة';

  @override
  String get check => 'تحقّق';

  @override
  String get tryAgain => 'حاول مرة أخرى';

  @override
  String get correct => 'صحيح!';

  @override
  String get notQuite => 'ليس تمامًا.';

  @override
  String get trueLabel => 'صح';

  @override
  String get falseLabel => 'خطأ';

  @override
  String scoreOf(int score, int total) {
    return '$score من $total صحيحة';
  }

  @override
  String get reset => 'إعادة';

  @override
  String get glossary => 'كلمات من النص';

  @override
  String get questions => 'أسئلة';

  @override
  String get showModelAnswer => 'أظهر الإجابة النموذجية';

  @override
  String get hideModelAnswer => 'أخفِ الإجابة النموذجية';

  @override
  String get modelAnswer => 'إجابة نموذجية';

  @override
  String get writeHere => 'اكتب هنا…';

  @override
  String get checkYourText => 'راجِع نصّك';

  @override
  String get sayAloudThenReveal =>
      'قل إجابتك بصوت عالٍ، ثم اضغط لترى إجابة نموذجية.';

  @override
  String get audioMissing => 'لم يُرفع الصوت بعد.';

  @override
  String get audioError => 'لا يمكن تشغيل هذا الصوت.';

  @override
  String get watchVideo => 'شاهد الفيديو';

  @override
  String get handouts => 'مواد';

  @override
  String get openHandout => 'افتح';

  @override
  String get putInOrder => 'اضغط على الكلمات بالترتيب الصحيح';

  @override
  String get matchPairs =>
      'اضغط على عنصر من جهة، ثم على ما يطابقه من الجهة الأخرى.';

  @override
  String get allMatched => 'طابقتَ الكل!';

  @override
  String get memorizeWords => 'احفظ الكلمات';

  @override
  String memorizeSubtitle(int count, String lesson) {
    return '$count كلمة من $lesson';
  }

  @override
  String get backToWords => 'العودة إلى الكلمات';

  @override
  String get reviewCards => 'بطاقات المراجعة';

  @override
  String get reviewCardsSub => 'اقلب البطاقة لتتحقّق من المعنى';

  @override
  String get speedGame => 'لعبة السرعة';

  @override
  String get speedGameSub => 'اختر المعنى قبل انتهاء الوقت';

  @override
  String get writeIt => 'اكتبها';

  @override
  String get writeItSub => 'اكتب المعنى بنفسك';

  @override
  String get direction => 'الاتجاه:';

  @override
  String get tapToFlip => 'اضغط للقلب';

  @override
  String get shuffle => 'اخلط';

  @override
  String get start => 'ابدأ';

  @override
  String get playAgain => 'العب مرة أخرى';

  @override
  String get timeUp => 'انتهى الوقت!';

  @override
  String get almost => 'قريب! راجِع الهمزة والحروف الخاصة.';

  @override
  String answerWas(String answer) {
    return 'الإجابة: $answer';
  }

  @override
  String get typeTheMeaning => 'اكتب المعنى';

  @override
  String get wellDone => 'أحسنت!';

  @override
  String yourScore(int score, int total) {
    return 'نتيجتك $score من $total.';
  }

  @override
  String get skip => 'تخطَّ';

  @override
  String get capitalLetters => 'حروف كبيرة';

  @override
  String get themeLight => 'فاتح';

  @override
  String get themeDark => 'داكن';

  @override
  String get themeSystem => 'حسب الجهاز';

  @override
  String get settings => 'الإعدادات';

  @override
  String get language => 'اللغة';

  @override
  String get mode => 'الوضع';

  @override
  String get appearance => 'المظهر';

  @override
  String get joinClass => 'انضمّ إلى الدرس';

  @override
  String get tutorArea => 'مساحة المعلّم';

  @override
  String get tutorSignIn => 'دخول المعلّم';

  @override
  String get email => 'البريد الإلكتروني';

  @override
  String get password => 'كلمة المرور';

  @override
  String get signIn => 'تسجيل الدخول';

  @override
  String get signOut => 'تسجيل الخروج';

  @override
  String get wrongPassword => 'البريد الإلكتروني أو كلمة المرور غير صحيحة.';

  @override
  String get notATutor => 'هذا الحساب ليس حساب معلّم.';

  @override
  String get demoModeNote =>
      'وضع تجريبي: تُحفظ تغييراتك في هذا المتصفح فقط. التطبيق الحقيقي يحفظها على الإنترنت لجميع الطلاب.';

  @override
  String demoPasswordHint(String password) {
    return 'كلمة المرور التجريبية: $password';
  }

  @override
  String get resetDemo => 'إعادة الدروس التجريبية';

  @override
  String get resetDemoConfirm =>
      'حذف كل التغييرات في هذا المتصفح والعودة إلى الدروس الأصلية؟';

  @override
  String get editLesson => 'تعديل الدرس';

  @override
  String get newLesson => 'درس جديد';

  @override
  String get newUnit => 'وحدة جديدة';

  @override
  String get editUnit => 'تعديل الوحدة';

  @override
  String get save => 'حفظ';

  @override
  String get saved => 'تمّ الحفظ. يرى الطلاب التغيير الآن.';

  @override
  String saveFailed(String error) {
    return 'تعذّر الحفظ: $error';
  }

  @override
  String get cancel => 'إلغاء';

  @override
  String get delete => 'حذف';

  @override
  String get deleteLessonConfirm => 'حذف هذا الدرس؟ لا يمكن التراجع عن ذلك.';

  @override
  String get discardChanges => 'المغادرة دون حفظ؟';

  @override
  String get leave => 'مغادرة';

  @override
  String get published => 'منشور';

  @override
  String get draft => 'مسودة';

  @override
  String get publishedHelp => 'يرى الطلاب هذا الدرس';

  @override
  String get draftHelp => 'أنت وحدك ترى هذا الدرس';

  @override
  String get addSection => 'إضافة قسم';

  @override
  String get moveUp => 'إلى الأعلى';

  @override
  String get moveDown => 'إلى الأسفل';

  @override
  String get removeSection => 'حذف القسم';

  @override
  String get lessonDetails => 'تفاصيل الدرس';

  @override
  String titleTarget(String language) {
    return 'العنوان بـ$language';
  }

  @override
  String get titleUi => 'العنوان بالإنجليزية';

  @override
  String get minutesField => 'الدقائق';

  @override
  String get grammarFocusField => 'محور القواعد (واحد في كل سطر)';

  @override
  String get sectionTitle => 'عنوان القسم';

  @override
  String get instructions => 'تعليمات للطلاب';

  @override
  String get tutorNote => 'ملاحظة للمعلّم (الدرس المباشر)';

  @override
  String get addWord => 'إضافة كلمة';

  @override
  String get word => 'كلمة';

  @override
  String get meaning => 'المعنى';

  @override
  String get addLine => 'إضافة جملة';

  @override
  String get speaker => 'المتكلّم';

  @override
  String get line => 'الجملة';

  @override
  String get translation => 'الترجمة';

  @override
  String get setting => 'المشهد (مَن، أين)';

  @override
  String get text => 'النص';

  @override
  String get addQuestion => 'إضافة سؤال';

  @override
  String get question => 'سؤال';

  @override
  String get questionKind => 'نوع السؤال';

  @override
  String get multipleChoice => 'اختيار من متعدّد';

  @override
  String get trueFalse => 'صح / خطأ';

  @override
  String option(int n) {
    return 'الخيار $n';
  }

  @override
  String get addOption => 'إضافة خيار';

  @override
  String get correctAnswer => 'الإجابة الصحيحة';

  @override
  String get statement => 'عبارة';

  @override
  String get feedback => 'شرح بعد الإجابة (اختياري)';

  @override
  String get prompt => 'المهمّة';

  @override
  String get checklistField => 'قائمة المراجعة الذاتية (بند في كل سطر)';

  @override
  String get addTrack => 'إضافة صوت';

  @override
  String get trackTitle => 'عنوان المقطع';

  @override
  String get uploadAudio => 'رفع صوت';

  @override
  String get uploadPicture => 'رفع صورة';

  @override
  String get removePicture => 'حذف الصورة';

  @override
  String get uploading => 'جارٍ الرفع…';

  @override
  String uploadFailed(String error) {
    return 'فشل الرفع: $error';
  }

  @override
  String get videoLink =>
      'رابط الفيديو (يوتيوب أو فيميو، ويمكن أن يكون غير مُدرج)';

  @override
  String get addVideo => 'إضافة فيديو';

  @override
  String get videoTitle => 'عنوان الفيديو';

  @override
  String get uploadHandout => 'رفع ملف PDF أو Word';

  @override
  String get handoutTitle => 'عنوان المادة';

  @override
  String get visibility => 'مَن يرى هذا القسم';

  @override
  String get visBoth => 'الدرس المباشر والدراسة الذاتية';

  @override
  String get visLive => 'الدرس المباشر فقط';

  @override
  String get visSelf => 'الدراسة الذاتية فقط';

  @override
  String get advancedJson => 'متقدّم: التعديل بصيغة JSON';

  @override
  String jsonInvalid(String error) {
    return 'هذا ليس JSON صالحًا: $error';
  }

  @override
  String get jsonEditorHelp =>
      'لا يوجد نموذج لهذا النوع بعد. يمكنك تعديل المحتوى مباشرة مع الحفاظ على البنية.';

  @override
  String get preview => 'معاينة';

  @override
  String get editor => 'المحرّر';

  @override
  String unitTitleTarget(String language) {
    return 'عنوان الوحدة بـ$language';
  }

  @override
  String get unitSummary => 'وصف قصير';

  @override
  String get canDoField => 'الأهداف: «أستطيع أن …» (هدف في كل سطر)';

  @override
  String get level => 'المستوى';

  @override
  String get unitNumber => 'رقم الوحدة';

  @override
  String get required => 'مطلوب';

  @override
  String get removeItem => 'حذف';

  @override
  String get homeworkOptional => 'فقط إذا طلبه المعلّم';

  @override
  String get explanation => 'الشرح';

  @override
  String get example => 'مثال';

  @override
  String get showAnswer => 'أظهر الإجابة';

  @override
  String get account => 'الحساب';

  @override
  String get signUp => 'إنشاء حساب';

  @override
  String get signInSubtitle => 'مرحبًا بعودتك.';

  @override
  String signUpSubtitle(int days) {
    return 'ابدأ بتجربة مجانية لمدة $days أيام.';
  }

  @override
  String get signUpSubtitleNoTrial => 'أنشئ حسابًا لتبدأ التعلّم.';

  @override
  String get yourName => 'اسمك';

  @override
  String get passwordHint => '6 أحرف على الأقل';

  @override
  String get haveAccount => 'لديك حساب؟ سجّل الدخول';

  @override
  String get noAccount => 'جديد هنا؟ أنشئ حسابًا';

  @override
  String get forgotPassword => 'نسيت كلمة المرور؟';

  @override
  String get resetSent =>
      'إذا كان هناك حساب بهذا البريد، فقد أرسلنا رابطًا لإعادة تعيين كلمة المرور.';

  @override
  String get enterEmailFirst => 'اكتب بريدك الإلكتروني أولًا.';

  @override
  String get consentAdult => 'عمري 18 سنة أو أكثر.';

  @override
  String get consentTerms => 'أوافق على شروط الاستخدام.';

  @override
  String get consentPrivacy => 'قرأتُ إشعار الخصوصية.';

  @override
  String get read => 'اقرأ';

  @override
  String get consentRequired => 'يُرجى تحديد المربّعات الثلاثة.';

  @override
  String get errEmailInUse => 'يوجد حساب بهذا البريد بالفعل.';

  @override
  String get errWeakPassword => 'يجب ألّا تقلّ كلمة المرور عن 6 أحرف.';

  @override
  String get errInvalidEmail => 'يبدو أن البريد الإلكتروني غير صحيح.';

  @override
  String get errNetwork => 'لا يوجد اتصال. حاول مرة أخرى.';

  @override
  String get errUnknown => 'حدث خطأ ما. حاول مرة أخرى.';

  @override
  String get errRecentLogin => 'يُرجى إدخال كلمة المرور مرة أخرى.';

  @override
  String get demoAccountsNote =>
      'وضع تجريبي: تُحفظ الحسابات في هذا المتصفح فقط.';

  @override
  String get privacyNotice => 'إشعار الخصوصية';

  @override
  String get termsOfUse => 'شروط الاستخدام';

  @override
  String get legalDraftNote => 'مسودة: يراجعها محامٍ قبل الإطلاق.';

  @override
  String get yourAccess => 'اشتراكك';

  @override
  String statusTrial(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: 'تجربة مجانية: بقي $days يومًا',
      few: 'تجربة مجانية: بقيت $days أيام',
      two: 'تجربة مجانية: بقي يومان',
      one: 'تجربة مجانية: بقي يوم واحد',
    );
    return '$_temp0';
  }

  @override
  String statusPaid(String date) {
    return 'الاشتراك حتى $date';
  }

  @override
  String get statusNone => 'لا يوجد اشتراك فعّال';

  @override
  String get howToPay => 'طريقة الدفع';

  @override
  String get changeName => 'تغيير الاسم';

  @override
  String get yourData => 'بياناتك';

  @override
  String get downloadData => 'احصل على نسخة من بياناتي';

  @override
  String get downloadDataHelp =>
      'كل ما نحفظه عنك، نصًّا يمكنك نسخه والاحتفاظ به.';

  @override
  String get copy => 'نسخ';

  @override
  String get copied => 'تمّ النسخ';

  @override
  String get close => 'إغلاق';

  @override
  String get deleteAccount => 'حذف حسابي';

  @override
  String get deleteAccountHelp =>
      'يحذف حسابك وبياناتك. لا يمكن التراجع عن ذلك.';

  @override
  String get deleteAccountConfirm => 'اكتب كلمة المرور لحذف حسابك نهائيًا.';

  @override
  String get deleteAccountConfirmDemo => 'حذف هذا الحساب التجريبي؟';

  @override
  String get accountDeleted => 'تمّ حذف حسابك.';

  @override
  String signedInAs(String email) {
    return 'مسجَّل الدخول باسم $email';
  }

  @override
  String get getAccess => 'احصل على اشتراك';

  @override
  String get accessLocked => 'تحتاج الدروس إلى حساب';

  @override
  String accessLockedBody(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other:
          'سجّل الدخول أو أنشئ حسابًا. تحصل الحسابات الجديدة على $days يومًا مجانيًا.',
      few:
          'سجّل الدخول أو أنشئ حسابًا. تحصل الحسابات الجديدة على $days أيام مجانية.',
      two:
          'سجّل الدخول أو أنشئ حسابًا. تحصل الحسابات الجديدة على يومين مجانيين.',
      one: 'سجّل الدخول أو أنشئ حسابًا. تحصل الحسابات الجديدة على يوم مجاني.',
      zero: 'سجّل الدخول أو أنشئ حسابًا لفتح الدروس.',
    );
    return '$_temp0';
  }

  @override
  String get accessEnded => 'انتهى اشتراكك';

  @override
  String get accessEndedBody =>
      'ادفع بالتحويل البنكي وسيعيد المعلّم تفعيل اشتراكك.';

  @override
  String get price => 'السعر';

  @override
  String get bankName => 'البنك';

  @override
  String get accountHolder => 'صاحب الحساب';

  @override
  String get iban => 'IBAN';

  @override
  String paymentReference(String email) {
    return 'اكتب بريدك الإلكتروني في وصف التحويل: $email';
  }

  @override
  String get bankDetailsMissing =>
      'ستُضاف البيانات البنكية قريبًا. يُرجى التواصل مع المعلّم.';

  @override
  String get iHavePaid => 'دفعتُ';

  @override
  String get paymentNoteHint =>
      'التاريخ أو المبلغ أو أي شيء يجب أن يعرفه المعلّم (اختياري)';

  @override
  String get paymentNoticeSent =>
      'شكرًا! سيتحقّق المعلّم من الدفع ويفعّل اشتراكك.';

  @override
  String paymentNoticeSentAt(String date) {
    return 'أُرسل إشعار الدفع في $date.';
  }

  @override
  String get signInToPay => 'سجّل الدخول أولًا ليعرف المعلّم مَن دفع.';

  @override
  String get consentUpdatedTitle => 'حدّثنا الشروط';

  @override
  String get consentUpdatedBody =>
      'يُرجى قراءة شروط الاستخدام وإشعار الخصوصية المحدَّثين والموافقة عليهما للمتابعة.';

  @override
  String get acceptAndContinue => 'موافق، تابِع';

  @override
  String get students => 'الطلاب';

  @override
  String get studentsEmpty => 'لا يوجد طلاب بعد.';

  @override
  String get searchStudents => 'ابحث بالاسم أو البريد';

  @override
  String get filterAll => 'الكل';

  @override
  String get filterPaymentNotices => 'أبلغوا عن الدفع';

  @override
  String get filterNoAccess => 'بلا اشتراك';

  @override
  String get filterActive => 'فعّال';

  @override
  String giveMonths(int months) {
    String _temp0 = intl.Intl.pluralLogic(
      months,
      locale: localeName,
      other: '+ $months شهرًا',
      few: '+ $months أشهر',
      two: '+ شهران',
      one: '+ شهر',
    );
    return '$_temp0';
  }

  @override
  String get turnOffAccess => 'إيقاف الاشتراك';

  @override
  String get pickEndDate => 'اختر تاريخ الانتهاء';

  @override
  String joinedOn(String date) {
    return 'انضمّ في $date';
  }

  @override
  String saysPaidOn(String date) {
    return 'أبلغ عن الدفع في $date';
  }

  @override
  String get privateNoteHint => 'ملاحظة خاصة (تراها أنت فقط)';

  @override
  String get accessUpdated => 'تمّ تحديث الاشتراك';

  @override
  String get statusTrialShort => 'تجربة';

  @override
  String get statusPaidShort => 'مدفوع';

  @override
  String get statusNoneShort => 'بلا اشتراك';

  @override
  String daysLeftShort(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: 'بقي $days يومًا',
      few: 'بقيت $days أيام',
      two: 'بقي يومان',
      one: 'بقي يوم',
    );
    return '$_temp0';
  }

  @override
  String get startLiveClass => 'ابدأ درسًا مباشرًا';

  @override
  String get liveHostHelp =>
      'يُدخل الطلاب هذا الرمز لمتابعة شاشتك. عندما تنتقل إلى قسم أو درس آخر، ينتقلون معك.';

  @override
  String get endLiveClass => 'إنهاء الدرس';

  @override
  String get joinWithCode => 'انضمّ برمز الدرس';

  @override
  String get classCode => 'رمز الدرس';

  @override
  String get join => 'انضمّ';

  @override
  String followingLive(String code) {
    return 'تتابع المعلّم مباشرة · الرمز $code';
  }

  @override
  String hostingLive(String code) {
    return 'أنت تدرّس مباشرة · الرمز $code';
  }

  @override
  String get liveNotFound => 'لا يوجد درس مباشر بهذا الرمز الآن.';

  @override
  String get liveEnded => 'انتهى الدرس المباشر.';

  @override
  String get liveDemoNote => 'تجريبي: يعمل بين علامات تبويب المتصفح نفسه.';

  @override
  String get importStarter => 'استيراد الدروس الأولى';

  @override
  String get importStarterHelp =>
      'ينسخ الدروس المرفقة بالتطبيق إلى قاعدة البيانات. تبقى الدروس الموجودة كما هي.';

  @override
  String importDone(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: 'استُورد $count عنصرًا',
      few: 'استُوردت $count عناصر',
      two: 'استُورد عنصران',
      one: 'استُورد عنصر واحد',
      zero: 'لا جديد للاستيراد',
    );
    return '$_temp0';
  }

  @override
  String get becomeStudent => 'كن طالبًا';

  @override
  String becomeStudentSub(String name) {
    return 'طريقتان للتعلّم مع $name. لم تقرّر بعد؟ ابدأ التجربة المجانية وقرّر لاحقًا.';
  }

  @override
  String get planSelfStudy => 'دراسة ذاتية';

  @override
  String get planSelfStudySub => 'تعلّم بالسرعة التي تناسبك مع التطبيق.';

  @override
  String get planSelf1 => 'كل الدروس، من البداية';

  @override
  String get planSelf2 => 'صوت واختبارات وكتابة وألعاب كلمات';

  @override
  String get planSelf3 => 'على الهاتف والكمبيوتر';

  @override
  String get planLive => 'دروس مباشرة فردية';

  @override
  String planLiveSub(String name) {
    return 'دروس خاصة مع $name عبر Zoom أو Google Meet.';
  }

  @override
  String get planLive1 => 'دروس تناسب مستواك وسرعتك';

  @override
  String get planLive2 => 'تدريب كثير على المحادثة';

  @override
  String get planLive3 => 'التطبيق مشمول: دروس وواجبات';

  @override
  String get startFreeTrial => 'ابدأ التجربة المجانية';

  @override
  String freeTrialNote(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: '$days يومًا مجانًا. لا حاجة إلى بطاقة.',
      few: '$days أيام مجانًا. لا حاجة إلى بطاقة.',
      two: 'يومان مجانًا. لا حاجة إلى بطاقة.',
      one: 'يوم مجاني. لا حاجة إلى بطاقة.',
      zero: 'أنشئ حسابًا لتبدأ.',
    );
    return '$_temp0';
  }

  @override
  String get messageOnWhatsApp => 'راسِل عبر واتساب';

  @override
  String get sendEmail => 'أرسل بريدًا';

  @override
  String get bookATime => 'احجز موعدًا';

  @override
  String get yourLevelOptional => 'مستواك (اختياري)';

  @override
  String get levelNotSure => 'لستُ متأكّدًا';

  @override
  String get levelBeginner => 'مبتدئ تمامًا';

  @override
  String get howLiveWorks => 'كيف تجري الدروس المباشرة';

  @override
  String liveStep1(String name) {
    return 'أرسل إلى $name رسالة بمستواك والأوقات التي تناسبك.';
  }

  @override
  String get liveStep2 => 'اتّفقا على الموعد وعدد الدروس.';

  @override
  String get liveStep3 =>
      'ادفع بالتحويل البنكي وانضمّ إلى الدرس عبر Zoom أو Google Meet.';

  @override
  String contactTitle(String name) {
    return 'تواصل مع $name';
  }

  @override
  String get contactSub =>
      'أسئلة عن الدروس أو المستويات أو الأسعار؟ تواصل معنا.';

  @override
  String get contact => 'تواصل';

  @override
  String get exampleContactNote =>
      'بيانات مثال: توضع البيانات الحقيقية في app_config.json.';

  @override
  String get phone => 'الهاتف';

  @override
  String get whatsapp => 'واتساب';

  @override
  String get instagram => 'إنستغرام';

  @override
  String get telegram => 'تيليغرام';

  @override
  String get youtube => 'يوتيوب';

  @override
  String get facebook => 'فيسبوك';

  @override
  String get linkedin => 'لينكدإن';

  @override
  String get website => 'الموقع';

  @override
  String get enrolEmailSubject => 'دروس عربية مباشرة';

  @override
  String myLevelIs(String level) {
    return 'مستواي: $level';
  }

  @override
  String get meetingLink => 'رابط مكالمة الفيديو (Zoom أو Google Meet)';

  @override
  String get meetingLinkHint => 'الصق رابط Zoom أو Meet';

  @override
  String get meetingNewMeet => 'Google Meet جديد';

  @override
  String get meetingNewZoom => 'افتح Zoom';

  @override
  String get meetingRemember =>
      'يُحفظ على هذا الجهاز ويُشارَك مع الطلاب المنضمّين.';

  @override
  String get meetingOptional => 'يمكنك البدء دون رابط ومشاركة الشاشة فقط.';

  @override
  String get startAndOpenCall => 'ابدأ الدرس';

  @override
  String get openCall => 'افتح المكالمة';

  @override
  String get joinVideoCall => 'انضمّ إلى مكالمة الفيديو';

  @override
  String get meetingInvalid => 'يجب أن يبدأ الرابط بـ https://';

  @override
  String get roleTutor => 'معلّم';

  @override
  String get makeTutor => 'اجعله معلّمًا';

  @override
  String get removeTutor => 'إزالة من المعلّمين';

  @override
  String get makeTutorHelp =>
      'امنح هذا الشخص مساحة المعلّم (الدروس، الطلاب، الدرس المباشر).';

  @override
  String get isTutorNow => 'هذا الشخص معلّم.';

  @override
  String get tutorAdded => 'أُضيف المعلّم. يمكنه الدخول من /#/tutor';

  @override
  String get tutorRemoved => 'أُزيل المعلّم';

  @override
  String get vowelMarks => 'الحركات';

  @override
  String get transliteration => 'الكتابة اللاتينية';

  @override
  String get spaceKey => 'مسافة';

  @override
  String get deleteKey => 'حذف';

  @override
  String get hideTranslit => 'إخفاء النقحرة';

  @override
  String get showTranslitAll => 'إظهار النقحرة';

  @override
  String get tapToReveal => 'اضغط للعرض';
}
