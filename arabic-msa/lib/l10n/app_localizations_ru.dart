// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for Russian (`ru`).
class AppLocalizationsRu extends AppLocalizations {
  AppLocalizationsRu([String locale = 'ru']) : super(locale);

  @override
  String get liveClass => 'Живой урок';

  @override
  String get selfStudy => 'Самостоятельно';

  @override
  String get bannerLive =>
      'Живой урок: преподаватель ведёт занятие. Следите за ним.';

  @override
  String get bannerSelf => 'Самостоятельно: занимайтесь в своём темпе.';

  @override
  String get home => 'Главная';

  @override
  String continueLesson(String title) {
    return 'Продолжить: $title';
  }

  @override
  String get startLearning => 'Начать учиться';

  @override
  String browseLevel(String level) {
    return 'Уровень $level';
  }

  @override
  String get chooseLevel => 'Выберите уровень';

  @override
  String get comingSoon => 'Скоро';

  @override
  String unitsReady(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: 'Готово $count раздела',
      many: 'Готово $count разделов',
      few: 'Готово $count раздела',
      one: 'Готов $count раздел',
    );
    return '$_temp0';
  }

  @override
  String unitN(int n) {
    return 'Раздел $n';
  }

  @override
  String lessonN(int n) {
    return 'Урок $n';
  }

  @override
  String get lessons => 'Уроки';

  @override
  String get units => 'Разделы';

  @override
  String get afterThisUnit => 'После этого раздела';

  @override
  String get meetTheCast => 'Герои';

  @override
  String minutes(int n) {
    return '$n мин';
  }

  @override
  String get open => 'Открыть';

  @override
  String get sections => 'Части урока';

  @override
  String get markDone => 'Отметить как пройденное';

  @override
  String get done => 'Готово';

  @override
  String get next => 'Далее';

  @override
  String get previous => 'Назад';

  @override
  String get nextLesson => 'Следующий урок';

  @override
  String get noLessonsYet => 'Здесь пока нет уроков.';

  @override
  String get notFound => 'Такой страницы нет.';

  @override
  String get secWarmup => 'Разминка';

  @override
  String get secVocabulary => 'Слова';

  @override
  String get secDialogue => 'Диалог';

  @override
  String get secQuiz => 'Тест';

  @override
  String get secGrammar => 'Грамматика';

  @override
  String get secPractice => 'Практика';

  @override
  String get secListening => 'Аудирование';

  @override
  String get secReading => 'Чтение';

  @override
  String get secSpeaking => 'Говорение';

  @override
  String get secWriting => 'Письмо';

  @override
  String get secHomework => 'Домашнее задание';

  @override
  String get secNumbers => 'Числа';

  @override
  String get secMatching => 'Сопоставление';

  @override
  String get secVideo => 'Видео';

  @override
  String get secOther => 'Раздел';

  @override
  String get youTag => 'ВЫ';

  @override
  String get tutorTag => 'ПРЕПОДАВАТЕЛЬ';

  @override
  String get readAs => 'Читать за:';

  @override
  String get everyone => 'Всех';

  @override
  String get showTranslation => 'Показать перевод';

  @override
  String get hideTranslation => 'Скрыть перевод';

  @override
  String get check => 'Проверить';

  @override
  String get tryAgain => 'Ещё раз';

  @override
  String get correct => 'Верно!';

  @override
  String get notQuite => 'Не совсем.';

  @override
  String get trueLabel => 'Верно';

  @override
  String get falseLabel => 'Неверно';

  @override
  String scoreOf(int score, int total) {
    return 'Верно: $score из $total';
  }

  @override
  String get reset => 'Сбросить';

  @override
  String get glossary => 'Слова из текста';

  @override
  String get questions => 'Вопросы';

  @override
  String get showModelAnswer => 'Показать образец';

  @override
  String get hideModelAnswer => 'Скрыть образец';

  @override
  String get modelAnswer => 'Образец ответа';

  @override
  String get writeHere => 'Пишите здесь…';

  @override
  String get checkYourText => 'Проверьте свой текст';

  @override
  String get sayAloudThenReveal =>
      'Скажите ответ вслух, затем нажмите, чтобы увидеть образец.';

  @override
  String get audioMissing => 'Аудио ещё не загружено.';

  @override
  String get audioError => 'Это аудио не воспроизводится.';

  @override
  String get watchVideo => 'Смотреть видео';

  @override
  String get handouts => 'Материалы';

  @override
  String get openHandout => 'Открыть';

  @override
  String get putInOrder => 'Нажимайте на слова в правильном порядке';

  @override
  String get matchPairs =>
      'Нажмите на элемент слева, затем на его пару справа.';

  @override
  String get allMatched => 'Все пары найдены!';

  @override
  String get memorizeWords => 'Учить слова';

  @override
  String memorizeSubtitle(int count, String lesson) {
    return 'Слова: $count · $lesson';
  }

  @override
  String get backToWords => 'Назад к словам';

  @override
  String get reviewCards => 'Карточки';

  @override
  String get reviewCardsSub => 'Переверните, чтобы проверить значение';

  @override
  String get speedGame => 'На скорость';

  @override
  String get speedGameSub => 'Выберите значение, пока не кончилось время';

  @override
  String get writeIt => 'Напишите';

  @override
  String get writeItSub => 'Введите значение сами';

  @override
  String get direction => 'Направление:';

  @override
  String get tapToFlip => 'Нажмите, чтобы перевернуть';

  @override
  String get shuffle => 'Перемешать';

  @override
  String get start => 'Начать';

  @override
  String get playAgain => 'Сыграть ещё';

  @override
  String get timeUp => 'Время вышло!';

  @override
  String get almost => 'Почти! Проверьте особые буквы.';

  @override
  String answerWas(String answer) {
    return 'Ответ: $answer';
  }

  @override
  String get typeTheMeaning => 'Введите значение';

  @override
  String get wellDone => 'Отлично!';

  @override
  String yourScore(int score, int total) {
    return 'Ваш результат: $score из $total.';
  }

  @override
  String get skip => 'Пропустить';

  @override
  String get capitalLetters => 'Заглавные буквы';

  @override
  String get themeLight => 'Светлая';

  @override
  String get themeDark => 'Тёмная';

  @override
  String get themeSystem => 'Как на устройстве';

  @override
  String get settings => 'Настройки';

  @override
  String get language => 'Язык';

  @override
  String get mode => 'Режим';

  @override
  String get appearance => 'Оформление';

  @override
  String get joinClass => 'Войти на урок';

  @override
  String get tutorArea => 'Кабинет преподавателя';

  @override
  String get tutorSignIn => 'Вход для преподавателя';

  @override
  String get email => 'Эл. почта';

  @override
  String get password => 'Пароль';

  @override
  String get signIn => 'Войти';

  @override
  String get signOut => 'Выйти';

  @override
  String get wrongPassword => 'Неверная почта или пароль.';

  @override
  String get notATutor => 'Это не аккаунт преподавателя.';

  @override
  String get demoModeNote =>
      'Демо-режим: изменения сохраняются только в этом браузере. Настоящее приложение сохраняет их онлайн для всех учеников.';

  @override
  String demoPasswordHint(String password) {
    return 'Демо-пароль: $password';
  }

  @override
  String get resetDemo => 'Сбросить демо-уроки';

  @override
  String get resetDemoConfirm =>
      'Удалить все изменения, сделанные в этом браузере, и вернуть исходные уроки?';

  @override
  String get editLesson => 'Редактировать урок';

  @override
  String get newLesson => 'Новый урок';

  @override
  String get newUnit => 'Новый раздел';

  @override
  String get editUnit => 'Редактировать раздел';

  @override
  String get save => 'Сохранить';

  @override
  String get saved => 'Сохранено. Ученики уже видят изменения.';

  @override
  String saveFailed(String error) {
    return 'Не удалось сохранить: $error';
  }

  @override
  String get cancel => 'Отмена';

  @override
  String get delete => 'Удалить';

  @override
  String get deleteLessonConfirm => 'Удалить этот урок? Это нельзя отменить.';

  @override
  String get discardChanges => 'Выйти без сохранения?';

  @override
  String get leave => 'Выйти';

  @override
  String get published => 'Опубликован';

  @override
  String get draft => 'Черновик';

  @override
  String get publishedHelp => 'Ученики видят этот урок';

  @override
  String get draftHelp => 'Этот урок видите только вы';

  @override
  String get addSection => 'Добавить часть';

  @override
  String get moveUp => 'Выше';

  @override
  String get moveDown => 'Ниже';

  @override
  String get removeSection => 'Удалить часть';

  @override
  String get lessonDetails => 'Об уроке';

  @override
  String titleTarget(String language) {
    return 'Название ($language)';
  }

  @override
  String get titleUi => 'Название на английском';

  @override
  String get minutesField => 'Минуты';

  @override
  String get grammarFocusField => 'Грамматика (по одной на строку)';

  @override
  String get sectionTitle => 'Название части';

  @override
  String get instructions => 'Инструкция для учеников';

  @override
  String get tutorNote => 'Заметка для преподавателя (живой урок)';

  @override
  String get addWord => 'Добавить слово';

  @override
  String get word => 'Слово';

  @override
  String get meaning => 'Значение';

  @override
  String get addLine => 'Добавить реплику';

  @override
  String get speaker => 'Кто говорит';

  @override
  String get line => 'Реплика';

  @override
  String get translation => 'Перевод';

  @override
  String get setting => 'Обстановка (кто, где)';

  @override
  String get text => 'Текст';

  @override
  String get addQuestion => 'Добавить вопрос';

  @override
  String get question => 'Вопрос';

  @override
  String get questionKind => 'Тип вопроса';

  @override
  String get multipleChoice => 'Выбор ответа';

  @override
  String get trueFalse => 'Верно / неверно';

  @override
  String option(int n) {
    return 'Вариант $n';
  }

  @override
  String get addOption => 'Добавить вариант';

  @override
  String get correctAnswer => 'Правильный ответ';

  @override
  String get statement => 'Утверждение';

  @override
  String get feedback => 'Пояснение после ответа (необязательно)';

  @override
  String get prompt => 'Задание';

  @override
  String get checklistField => 'Список для самопроверки (по одному на строку)';

  @override
  String get addTrack => 'Добавить аудио';

  @override
  String get trackTitle => 'Название трека';

  @override
  String get uploadAudio => 'Загрузить аудио';

  @override
  String get uploadPicture => 'Загрузить картинку';

  @override
  String get removePicture => 'Удалить картинку';

  @override
  String get uploading => 'Загрузка…';

  @override
  String uploadFailed(String error) {
    return 'Не удалось загрузить: $error';
  }

  @override
  String get videoLink =>
      'Ссылка на видео (YouTube или Vimeo, можно по ссылке)';

  @override
  String get addVideo => 'Добавить видео';

  @override
  String get videoTitle => 'Название видео';

  @override
  String get uploadHandout => 'Загрузить PDF или Word';

  @override
  String get handoutTitle => 'Название материала';

  @override
  String get visibility => 'Кто видит эту часть';

  @override
  String get visBoth => 'Живой урок и самостоятельно';

  @override
  String get visLive => 'Только живой урок';

  @override
  String get visSelf => 'Только самостоятельно';

  @override
  String get advancedJson => 'Для опытных: правка в JSON';

  @override
  String jsonInvalid(String error) {
    return 'Это не корректный JSON: $error';
  }

  @override
  String get jsonEditorHelp =>
      'Для этого типа пока нет формы. Можно править содержимое напрямую, сохраняя структуру.';

  @override
  String get preview => 'Просмотр';

  @override
  String get editor => 'Редактор';

  @override
  String unitTitleTarget(String language) {
    return 'Название раздела ($language)';
  }

  @override
  String get unitSummary => 'Краткое описание';

  @override
  String get canDoField => 'Цели: «Я умею …» (по одной на строку)';

  @override
  String get level => 'Уровень';

  @override
  String get unitNumber => 'Номер раздела';

  @override
  String get required => 'Обязательно';

  @override
  String get removeItem => 'Удалить';

  @override
  String get homeworkOptional => 'Только если задаст преподаватель';

  @override
  String get explanation => 'Объяснение';

  @override
  String get example => 'Пример';

  @override
  String get showAnswer => 'Показать ответ';

  @override
  String get account => 'Аккаунт';

  @override
  String get signUp => 'Создать аккаунт';

  @override
  String get signInSubtitle => 'С возвращением.';

  @override
  String signUpSubtitle(int days) {
    return 'Начните с бесплатного пробного периода: $days дн.';
  }

  @override
  String get signUpSubtitleNoTrial => 'Создайте аккаунт, чтобы начать учиться.';

  @override
  String get yourName => 'Ваше имя';

  @override
  String get passwordHint => 'Не менее 6 символов';

  @override
  String get haveAccount => 'Уже есть аккаунт? Войти';

  @override
  String get noAccount => 'Впервые здесь? Создать аккаунт';

  @override
  String get forgotPassword => 'Забыли пароль?';

  @override
  String get resetSent =>
      'Если аккаунт с этой почтой есть, мы отправили ссылку для сброса пароля.';

  @override
  String get enterEmailFirst => 'Сначала введите почту.';

  @override
  String get consentAdult => 'Мне 18 лет или больше.';

  @override
  String get consentTerms => 'Я принимаю условия использования.';

  @override
  String get consentPrivacy =>
      'Я прочитал(а) уведомление о конфиденциальности.';

  @override
  String get read => 'Читать';

  @override
  String get consentRequired => 'Отметьте все три пункта.';

  @override
  String get errEmailInUse => 'Аккаунт с этой почтой уже существует.';

  @override
  String get errWeakPassword => 'Пароль должен быть не короче 6 символов.';

  @override
  String get errInvalidEmail => 'Похоже, адрес почты указан неверно.';

  @override
  String get errNetwork => 'Нет соединения. Попробуйте ещё раз.';

  @override
  String get errUnknown => 'Что-то пошло не так. Попробуйте ещё раз.';

  @override
  String get errRecentLogin => 'Введите пароль ещё раз.';

  @override
  String get demoAccountsNote =>
      'Демо-режим: аккаунты сохраняются только в этом браузере.';

  @override
  String get privacyNotice => 'Уведомление о конфиденциальности';

  @override
  String get termsOfUse => 'Условия использования';

  @override
  String get legalDraftNote => 'Черновик: перед запуском проверит юрист.';

  @override
  String get yourAccess => 'Ваш доступ';

  @override
  String statusTrial(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: 'Пробный период: осталось $days дня',
      many: 'Пробный период: осталось $days дней',
      few: 'Пробный период: осталось $days дня',
      one: 'Пробный период: остался $days день',
    );
    return '$_temp0';
  }

  @override
  String statusPaid(String date) {
    return 'Доступ до $date';
  }

  @override
  String get statusNone => 'Нет активного доступа';

  @override
  String get howToPay => 'Как оплатить';

  @override
  String get changeName => 'Изменить имя';

  @override
  String get yourData => 'Ваши данные';

  @override
  String get downloadData => 'Получить копию моих данных';

  @override
  String get downloadDataHelp =>
      'Всё, что мы о вас храним, в виде текста, который можно скопировать.';

  @override
  String get copy => 'Копировать';

  @override
  String get copied => 'Скопировано';

  @override
  String get close => 'Закрыть';

  @override
  String get deleteAccount => 'Удалить мой аккаунт';

  @override
  String get deleteAccountHelp =>
      'Удаляет аккаунт и ваши данные. Это нельзя отменить.';

  @override
  String get deleteAccountConfirm =>
      'Введите пароль, чтобы удалить аккаунт навсегда.';

  @override
  String get deleteAccountConfirmDemo => 'Удалить этот демо-аккаунт?';

  @override
  String get accountDeleted => 'Ваш аккаунт удалён.';

  @override
  String signedInAs(String email) {
    return 'Вы вошли как $email';
  }

  @override
  String get getAccess => 'Получить доступ';

  @override
  String get accessLocked => 'Для уроков нужен аккаунт';

  @override
  String accessLockedBody(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other:
          'Войдите или создайте аккаунт. Новым аккаунтам — $days бесплатных дня.',
      many:
          'Войдите или создайте аккаунт. Новым аккаунтам — $days бесплатных дней.',
      few:
          'Войдите или создайте аккаунт. Новым аккаунтам — $days бесплатных дня.',
      one:
          'Войдите или создайте аккаунт. Новым аккаунтам — $days бесплатный день.',
      zero: 'Войдите или создайте аккаунт, чтобы открыть уроки.',
    );
    return '$_temp0';
  }

  @override
  String get accessEnded => 'Ваш доступ закончился';

  @override
  String get accessEndedBody =>
      'Оплатите банковским переводом, и преподаватель снова включит доступ.';

  @override
  String get price => 'Цена';

  @override
  String get bankName => 'Банк';

  @override
  String get accountHolder => 'Получатель';

  @override
  String get iban => 'IBAN';

  @override
  String paymentReference(String email) {
    return 'Укажите свою почту в назначении платежа: $email';
  }

  @override
  String get bankDetailsMissing =>
      'Реквизиты скоро появятся. Пожалуйста, свяжитесь с преподавателем.';

  @override
  String get iHavePaid => 'Я оплатил(а)';

  @override
  String get paymentNoteHint =>
      'Дата, сумма или что-то ещё для преподавателя (необязательно)';

  @override
  String get paymentNoticeSent =>
      'Спасибо! Преподаватель проверит оплату и включит доступ.';

  @override
  String paymentNoticeSentAt(String date) {
    return 'Уведомление об оплате отправлено $date.';
  }

  @override
  String get signInToPay =>
      'Сначала войдите, чтобы преподаватель знал, кто оплатил.';

  @override
  String get consentUpdatedTitle => 'Мы обновили условия';

  @override
  String get consentUpdatedBody =>
      'Чтобы продолжить, прочитайте и примите обновлённые условия использования и уведомление о конфиденциальности.';

  @override
  String get acceptAndContinue => 'Принять и продолжить';

  @override
  String get students => 'Ученики';

  @override
  String get studentsEmpty => 'Учеников пока нет.';

  @override
  String get searchStudents => 'Поиск по имени или почте';

  @override
  String get filterAll => 'Все';

  @override
  String get filterPaymentNotices => 'Сообщили об оплате';

  @override
  String get filterNoAccess => 'Без доступа';

  @override
  String get filterActive => 'Активные';

  @override
  String giveMonths(int months) {
    String _temp0 = intl.Intl.pluralLogic(
      months,
      locale: localeName,
      other: '+$months месяца',
      many: '+$months месяцев',
      few: '+$months месяца',
      one: '+$months месяц',
    );
    return '$_temp0';
  }

  @override
  String get turnOffAccess => 'Выключить доступ';

  @override
  String get pickEndDate => 'Выбрать дату окончания';

  @override
  String joinedOn(String date) {
    return 'С нами с $date';
  }

  @override
  String saysPaidOn(String date) {
    return 'Сообщил(а) об оплате $date';
  }

  @override
  String get privateNoteHint => 'Личная заметка (видите только вы)';

  @override
  String get accessUpdated => 'Доступ обновлён';

  @override
  String get statusTrialShort => 'Пробный';

  @override
  String get statusPaidShort => 'Оплачен';

  @override
  String get statusNoneShort => 'Нет доступа';

  @override
  String daysLeftShort(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: 'осталось $days дня',
      many: 'осталось $days дней',
      few: 'осталось $days дня',
      one: 'остался $days день',
    );
    return '$_temp0';
  }

  @override
  String get startLiveClass => 'Начать живой урок';

  @override
  String get liveHostHelp =>
      'Ученики вводят этот код и следят за вашим экраном. Когда вы переходите к другой части или уроку, они переходят тоже.';

  @override
  String get endLiveClass => 'Закончить урок';

  @override
  String get joinWithCode => 'Войти по коду урока';

  @override
  String get classCode => 'Код урока';

  @override
  String get join => 'Войти';

  @override
  String followingLive(String code) {
    return 'Вы следите за преподавателем · код $code';
  }

  @override
  String hostingLive(String code) {
    return 'Вы ведёте живой урок · код $code';
  }

  @override
  String get liveNotFound => 'Сейчас нет живого урока с таким кодом.';

  @override
  String get liveEnded => 'Живой урок закончился.';

  @override
  String get liveDemoNote => 'Демо: работает между вкладками одного браузера.';

  @override
  String get importStarter => 'Импортировать стартовые уроки';

  @override
  String get importStarterHelp =>
      'Копирует уроки, которые идут с приложением, в базу данных. Уже имеющиеся уроки сохраняются.';

  @override
  String importDone(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: 'Импортировано $count элемента',
      many: 'Импортировано $count элементов',
      few: 'Импортировано $count элемента',
      one: 'Импортирован $count элемент',
      zero: 'Нечего импортировать',
    );
    return '$_temp0';
  }

  @override
  String get becomeStudent => 'Стать учеником';

  @override
  String becomeStudentSub(String name) {
    return 'Два способа учиться с $name. Ещё не решили? Начните пробный период и решите позже.';
  }

  @override
  String get planSelfStudy => 'Самостоятельно';

  @override
  String get planSelfStudySub => 'Учитесь в своём темпе с приложением.';

  @override
  String get planSelf1 => 'Все уроки, начиная с нуля';

  @override
  String get planSelf2 => 'Аудио, тесты, письмо и игры со словами';

  @override
  String get planSelf3 => 'На телефоне и компьютере';

  @override
  String get planLive => 'Индивидуальные живые уроки';

  @override
  String planLiveSub(String name) {
    return 'Индивидуальные уроки с $name в Zoom или Google Meet.';
  }

  @override
  String get planLive1 => 'Уроки под ваш уровень и темп';

  @override
  String get planLive2 => 'Много разговорной практики';

  @override
  String get planLive3 => 'Приложение включено: уроки и домашние задания';

  @override
  String get startFreeTrial => 'Начать бесплатно';

  @override
  String freeTrialNote(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: '$days дня бесплатно. Карта не нужна.',
      many: '$days дней бесплатно. Карта не нужна.',
      few: '$days дня бесплатно. Карта не нужна.',
      one: '$days день бесплатно. Карта не нужна.',
      zero: 'Создайте аккаунт, чтобы начать.',
    );
    return '$_temp0';
  }

  @override
  String get messageOnWhatsApp => 'Написать в WhatsApp';

  @override
  String get sendEmail => 'Написать письмо';

  @override
  String get bookATime => 'Выбрать время';

  @override
  String get yourLevelOptional => 'Ваш уровень (необязательно)';

  @override
  String get levelNotSure => 'Не знаю';

  @override
  String get levelBeginner => 'С нуля';

  @override
  String get howLiveWorks => 'Как проходят живые уроки';

  @override
  String liveStep1(String name) {
    return 'Напишите $name: ваш уровень и удобное время.';
  }

  @override
  String get liveStep2 => 'Договоритесь о времени и количестве уроков.';

  @override
  String get liveStep3 =>
      'Оплатите банковским переводом и заходите на урок в Zoom или Google Meet.';

  @override
  String contactTitle(String name) {
    return 'Связаться: $name';
  }

  @override
  String get contactSub => 'Вопросы об уроках, уровнях или ценах? Напишите.';

  @override
  String get contact => 'Контакты';

  @override
  String get exampleContactNote =>
      'Пример данных: настоящие указываются в app_config.json.';

  @override
  String get phone => 'Телефон';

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
  String get website => 'Сайт';

  @override
  String get enrolEmailSubject => 'Живые уроки арабского';

  @override
  String myLevelIs(String level) {
    return 'Мой уровень: $level';
  }

  @override
  String get meetingLink => 'Ссылка на видеозвонок (Zoom или Google Meet)';

  @override
  String get meetingLinkHint => 'Вставьте ссылку на Zoom или Meet';

  @override
  String get meetingNewMeet => 'Новый Google Meet';

  @override
  String get meetingNewZoom => 'Открыть Zoom';

  @override
  String get meetingRemember =>
      'Сохраняется на этом устройстве и передаётся ученикам, которые входят на урок.';

  @override
  String get meetingOptional => 'Можно начать без ссылки и вести только экран.';

  @override
  String get startAndOpenCall => 'Начать урок';

  @override
  String get openCall => 'Открыть звонок';

  @override
  String get joinVideoCall => 'Войти в видеозвонок';

  @override
  String get meetingInvalid => 'Ссылка должна начинаться с https://';

  @override
  String get roleTutor => 'Преподаватель';

  @override
  String get makeTutor => 'Сделать преподавателем';

  @override
  String get removeTutor => 'Убрать из преподавателей';

  @override
  String get makeTutorHelp =>
      'Дать этому человеку кабинет преподавателя (уроки, ученики, живой урок).';

  @override
  String get isTutorNow => 'Этот человек — преподаватель.';

  @override
  String get tutorAdded => 'Преподаватель добавлен. Вход: /#/tutor';

  @override
  String get tutorRemoved => 'Преподаватель удалён';

  @override
  String get vowelMarks => 'Огласовки';

  @override
  String get transliteration => 'Транслитерация';

  @override
  String get spaceKey => 'Пробел';

  @override
  String get deleteKey => 'Удалить';

  @override
  String get hideTranslit => 'Скрыть транслитерацию';

  @override
  String get showTranslitAll => 'Показать транслитерацию';

  @override
  String get tapToReveal => 'Нажмите, чтобы увидеть';
}
