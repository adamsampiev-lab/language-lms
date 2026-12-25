// ignore: unused_import
import 'package:intl/intl.dart' as intl;
import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for Turkish (`tr`).
class AppLocalizationsTr extends AppLocalizations {
  AppLocalizationsTr([String locale = 'tr']) : super(locale);

  @override
  String get liveClass => 'Canlı ders';

  @override
  String get selfStudy => 'Kendi kendine';

  @override
  String get bannerLive =>
      'Canlı ders: dersi öğretmenin yönetiyor. Birlikte ilerleyin.';

  @override
  String get bannerSelf => 'Kendi kendine: kendi hızında çalış.';

  @override
  String get home => 'Ana sayfa';

  @override
  String continueLesson(String title) {
    return 'Devam et: $title';
  }

  @override
  String get startLearning => 'Öğrenmeye başla';

  @override
  String browseLevel(String level) {
    return '$level seviyesine göz at';
  }

  @override
  String get chooseLevel => 'Seviyeni seç';

  @override
  String get comingSoon => 'Yakında';

  @override
  String unitsReady(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count ünite hazır',
    );
    return '$_temp0';
  }

  @override
  String unitN(int n) {
    return 'Ünite $n';
  }

  @override
  String lessonN(int n) {
    return 'Ders $n';
  }

  @override
  String get lessons => 'Dersler';

  @override
  String get units => 'Üniteler';

  @override
  String get afterThisUnit => 'Bu üniteden sonra';

  @override
  String get meetTheCast => 'Karakterler';

  @override
  String minutes(int n) {
    return '$n dk';
  }

  @override
  String get open => 'Aç';

  @override
  String get sections => 'Bölümler';

  @override
  String get markDone => 'Bitti olarak işaretle';

  @override
  String get done => 'Bitti';

  @override
  String get next => 'Sonraki';

  @override
  String get previous => 'Önceki';

  @override
  String get nextLesson => 'Sonraki ders';

  @override
  String get noLessonsYet => 'Burada henüz ders yok.';

  @override
  String get notFound => 'Bu sayfa bulunamadı.';

  @override
  String get secWarmup => 'Isınma';

  @override
  String get secVocabulary => 'Kelimeler';

  @override
  String get secDialogue => 'Canlandırma';

  @override
  String get secQuiz => 'Sorular';

  @override
  String get secGrammar => 'Dil bilgisi';

  @override
  String get secPractice => 'Alıştırma';

  @override
  String get secListening => 'Dinleme';

  @override
  String get secReading => 'Okuma';

  @override
  String get secSpeaking => 'Konuşma';

  @override
  String get secWriting => 'Yazma';

  @override
  String get secHomework => 'Ödev';

  @override
  String get secNumbers => 'Sayılar';

  @override
  String get secMatching => 'Eşleştirme';

  @override
  String get secVideo => 'Video';

  @override
  String get secOther => 'Bölüm';

  @override
  String get youTag => 'SEN';

  @override
  String get tutorTag => 'ÖĞRETMEN';

  @override
  String get readAs => 'Rol:';

  @override
  String get everyone => 'Herkes';

  @override
  String get showTranslation => 'Çeviriyi göster';

  @override
  String get hideTranslation => 'Çeviriyi gizle';

  @override
  String get check => 'Kontrol et';

  @override
  String get tryAgain => 'Tekrar dene';

  @override
  String get correct => 'Doğru!';

  @override
  String get notQuite => 'Tam değil.';

  @override
  String get trueLabel => 'Doğru';

  @override
  String get falseLabel => 'Yanlış';

  @override
  String scoreOf(int score, int total) {
    return '$total sorudan $score doğru';
  }

  @override
  String get reset => 'Sıfırla';

  @override
  String get glossary => 'Metindeki kelimeler';

  @override
  String get questions => 'Sorular';

  @override
  String get showModelAnswer => 'Örnek cevabı göster';

  @override
  String get hideModelAnswer => 'Örnek cevabı gizle';

  @override
  String get modelAnswer => 'Örnek cevap';

  @override
  String get writeHere => 'Buraya yaz…';

  @override
  String get checkYourText => 'Metnini kontrol et';

  @override
  String get sayAloudThenReveal =>
      'Cevabını yüksek sesle söyle, sonra örnek cevabı gör.';

  @override
  String get audioMissing => 'Ses dosyası henüz yüklenmedi.';

  @override
  String get audioError => 'Bu ses dosyası çalınamıyor.';

  @override
  String get partBroken =>
      'Bu bölüm gösterilemiyor. Eğitmeniniz ders düzenleyicisinde düzeltebilir.';

  @override
  String get watchVideo => 'Videoyu izle';

  @override
  String get handouts => 'Ek dosyalar';

  @override
  String get openHandout => 'Aç';

  @override
  String get putInOrder => 'Kelimelere doğru sırayla dokun';

  @override
  String get matchPairs => 'Soldan birine, sonra sağdaki eşine dokun.';

  @override
  String get allMatched => 'Hepsi eşleşti!';

  @override
  String get memorizeWords => 'Kelimeleri ezberle';

  @override
  String memorizeSubtitle(int count, String lesson) {
    return '$lesson: $count kelime';
  }

  @override
  String get backToWords => 'Kelimelere dön';

  @override
  String get reviewCards => 'Kartlar';

  @override
  String get reviewCardsSub => 'Anlamını görmek için çevir';

  @override
  String get speedGame => 'Hız oyunu';

  @override
  String get speedGameSub => 'Süre bitmeden anlamı seç';

  @override
  String get writeIt => 'Yaz';

  @override
  String get writeItSub => 'Anlamını kendin yaz';

  @override
  String get direction => 'Yön:';

  @override
  String get tapToFlip => 'Çevirmek için dokun';

  @override
  String get shuffle => 'Karıştır';

  @override
  String get start => 'Başla';

  @override
  String get playAgain => 'Tekrar oyna';

  @override
  String get timeUp => 'Süre doldu!';

  @override
  String get almost => 'Neredeyse! Özel harflere dikkat et.';

  @override
  String answerWas(String answer) {
    return 'Cevap: $answer';
  }

  @override
  String get typeTheMeaning => 'Anlamını yaz';

  @override
  String get wellDone => 'Aferin!';

  @override
  String yourScore(int score, int total) {
    return '$total sorudan $score doğru.';
  }

  @override
  String get skip => 'Geç';

  @override
  String get capitalLetters => 'Büyük harfler';

  @override
  String get themeLight => 'Açık';

  @override
  String get themeDark => 'Koyu';

  @override
  String get themeSystem => 'Cihaza uy';

  @override
  String get settings => 'Ayarlar';

  @override
  String get language => 'Dil';

  @override
  String get mode => 'Mod';

  @override
  String get appearance => 'Görünüm';

  @override
  String get joinClass => 'Derse katıl';

  @override
  String get tutorArea => 'Öğretmen alanı';

  @override
  String get tutorSignIn => 'Öğretmen girişi';

  @override
  String get email => 'E-posta';

  @override
  String get password => 'Şifre';

  @override
  String get signIn => 'Giriş yap';

  @override
  String get signOut => 'Çıkış yap';

  @override
  String get wrongPassword => 'E-posta veya şifre yanlış.';

  @override
  String get notATutor => 'Bu hesap bir öğretmen hesabı değil.';

  @override
  String get demoModeNote =>
      'Demo modu: değişiklikler yalnızca bu tarayıcıda saklanır. Gerçek uygulama onları tüm öğrenciler için çevrimiçi kaydeder.';

  @override
  String demoPasswordHint(String password) {
    return 'Demo şifresi: $password';
  }

  @override
  String get resetDemo => 'Demo içeriğini sıfırla';

  @override
  String get resetDemoConfirm =>
      'Bu tarayıcıda yapılan tüm değişiklikler silinip orijinal derslere dönülsün mü?';

  @override
  String get editLesson => 'Dersi düzenle';

  @override
  String get newLesson => 'Yeni ders';

  @override
  String get newUnit => 'Yeni ünite';

  @override
  String get editUnit => 'Üniteyi düzenle';

  @override
  String get save => 'Kaydet';

  @override
  String get saved => 'Kaydedildi. Öğrenciler değişikliği hemen görüyor.';

  @override
  String saveFailed(String error) {
    return 'Kaydedilemedi: $error';
  }

  @override
  String get cancel => 'Vazgeç';

  @override
  String get delete => 'Sil';

  @override
  String get deleteLessonConfirm =>
      'Bu ders silinsin mi? Bu işlem geri alınamaz.';

  @override
  String get discardChanges => 'Kaydetmeden çıkılsın mı?';

  @override
  String get leave => 'Çık';

  @override
  String get published => 'Yayında';

  @override
  String get draft => 'Taslak';

  @override
  String get publishedHelp => 'Öğrenciler bu dersi görebilir';

  @override
  String get draftHelp => 'Bu dersi yalnızca sen görebilirsin';

  @override
  String get addSection => 'Bölüm ekle';

  @override
  String get moveUp => 'Yukarı taşı';

  @override
  String get moveDown => 'Aşağı taşı';

  @override
  String get removeSection => 'Bölümü kaldır';

  @override
  String get lessonDetails => 'Ders bilgileri';

  @override
  String titleTarget(String language) {
    return 'Başlık ($language)';
  }

  @override
  String get titleUi => 'Başlık (İngilizce)';

  @override
  String get minutesField => 'Dakika';

  @override
  String get grammarFocusField => 'Dil bilgisi konuları (her satıra bir tane)';

  @override
  String get sectionTitle => 'Bölüm başlığı';

  @override
  String get instructions => 'Öğrenci için açıklama';

  @override
  String get tutorNote => 'Öğretmen notu (canlı ders)';

  @override
  String get addWord => 'Kelime ekle';

  @override
  String get word => 'Kelime';

  @override
  String get meaning => 'Anlamı';

  @override
  String get addLine => 'Satır ekle';

  @override
  String get speaker => 'Konuşan';

  @override
  String get line => 'Cümle';

  @override
  String get translation => 'Çeviri';

  @override
  String get setting => 'Ortam (kim, nerede)';

  @override
  String get text => 'Metin';

  @override
  String get addQuestion => 'Soru ekle';

  @override
  String get question => 'Soru';

  @override
  String get questionKind => 'Soru türü';

  @override
  String get multipleChoice => 'Çoktan seçmeli';

  @override
  String get trueFalse => 'Doğru / yanlış';

  @override
  String option(int n) {
    return 'Seçenek $n';
  }

  @override
  String get addOption => 'Seçenek ekle';

  @override
  String get correctAnswer => 'Doğru cevap';

  @override
  String get statement => 'İfade';

  @override
  String get feedback => 'Cevaptan sonra açıklama (isteğe bağlı)';

  @override
  String get prompt => 'Görev';

  @override
  String get checklistField => 'Kontrol listesi (her satıra bir tane)';

  @override
  String get addTrack => 'Ses ekle';

  @override
  String get trackTitle => 'Ses başlığı';

  @override
  String get uploadAudio => 'Ses yükle';

  @override
  String get uploadPicture => 'Resim yükle';

  @override
  String get removePicture => 'Resmi kaldır';

  @override
  String get uploading => 'Yükleniyor…';

  @override
  String uploadFailed(String error) {
    return 'Yükleme başarısız: $error';
  }

  @override
  String get videoLink =>
      'Video bağlantısı (YouTube veya Vimeo, liste dışı olabilir)';

  @override
  String get addVideo => 'Video ekle';

  @override
  String get videoTitle => 'Video başlığı';

  @override
  String get uploadHandout => 'PDF veya Word yükle';

  @override
  String get handoutTitle => 'Dosya başlığı';

  @override
  String get visibility => 'Bu bölümü kim görür';

  @override
  String get visBoth => 'Canlı ders ve kendi kendine';

  @override
  String get visLive => 'Yalnızca canlı ders';

  @override
  String get visSelf => 'Yalnızca kendi kendine';

  @override
  String get advancedJson => 'Gelişmiş: JSON olarak düzenle';

  @override
  String jsonInvalid(String error) {
    return 'Geçerli bir JSON değil: $error';
  }

  @override
  String get jsonEditorHelp =>
      'Bu bölüm türünün henüz formu yok. İçeriği doğrudan düzenleyebilirsin. Yapıyı aynı tut.';

  @override
  String get preview => 'Önizleme';

  @override
  String get editor => 'Düzenleyici';

  @override
  String unitTitleTarget(String language) {
    return 'Ünite başlığı ($language)';
  }

  @override
  String get unitSummary => 'Kısa açıklama';

  @override
  String get canDoField => 'Hedefler: \"… yapabilirim\" (her satıra bir tane)';

  @override
  String get level => 'Seviye';

  @override
  String get unitNumber => 'Ünite numarası';

  @override
  String get required => 'Zorunlu';

  @override
  String get removeItem => 'Kaldır';

  @override
  String get homeworkOptional => 'Yalnızca öğretmen verirse';

  @override
  String get explanation => 'Açıklama';

  @override
  String get example => 'Örnek';

  @override
  String get showAnswer => 'Cevabı göster';

  @override
  String get account => 'Hesap';

  @override
  String get signUp => 'Hesap oluştur';

  @override
  String get signInSubtitle => 'Tekrar hoş geldin.';

  @override
  String signUpSubtitle(int days) {
    return '$days günlük ücretsiz denemeyle başla.';
  }

  @override
  String get signUpSubtitleNoTrial =>
      'Öğrenmeye başlamak için bir hesap oluştur.';

  @override
  String get yourName => 'Adın';

  @override
  String get passwordHint => 'En az 6 karakter';

  @override
  String get haveAccount => 'Zaten hesabın var mı? Giriş yap';

  @override
  String get noAccount => 'Yeni misin? Hesap oluştur';

  @override
  String get forgotPassword => 'Şifreni mi unuttun?';

  @override
  String get resetSent =>
      'Bu e-postaya ait bir hesap varsa şifre sıfırlama bağlantısı gönderdik.';

  @override
  String get enterEmailFirst => 'Önce e-postanı yaz.';

  @override
  String get consentAdult => '18 yaşında veya daha büyüğüm.';

  @override
  String get consentTerms => 'Kullanım koşullarını kabul ediyorum.';

  @override
  String get consentPrivacy => 'Aydınlatma metnini (KVKK / GDPR) okudum.';

  @override
  String get read => 'Oku';

  @override
  String get consentRequired => 'Lütfen üç kutuyu da işaretle.';

  @override
  String get errEmailInUse => 'Bu e-postayla açılmış bir hesap zaten var.';

  @override
  String get errWeakPassword => 'Şifre en az 6 karakter olmalı.';

  @override
  String get errInvalidEmail => 'Bu e-posta adresi doğru görünmüyor.';

  @override
  String get errNetwork => 'Bağlantı yok. Lütfen tekrar dene.';

  @override
  String get errUnknown => 'Bir şeyler ters gitti. Lütfen tekrar dene.';

  @override
  String get errRecentLogin => 'Lütfen şifreni tekrar gir.';

  @override
  String get demoAccountsNote =>
      'Demo modu: hesaplar yalnızca bu tarayıcıda saklanır.';

  @override
  String get privacyNotice => 'Aydınlatma metni';

  @override
  String get termsOfUse => 'Kullanım koşulları';

  @override
  String get legalDraftNote =>
      'Taslak: yayından önce bir avukat tarafından kontrol edilecek.';

  @override
  String get yourAccess => 'Erişimin';

  @override
  String statusTrial(int days) {
    return 'Ücretsiz deneme: $days gün kaldı';
  }

  @override
  String statusPaid(String date) {
    return '$date tarihine kadar erişim';
  }

  @override
  String get statusNone => 'Etkin erişim yok';

  @override
  String get howToPay => 'Nasıl ödenir';

  @override
  String get changeName => 'Adını değiştir';

  @override
  String get yourData => 'Verilerin';

  @override
  String get downloadData => 'Verilerimin kopyasını al';

  @override
  String get downloadDataHelp =>
      'Hakkında sakladığımız her şey, kopyalayıp saklayabileceğin bir metin olarak.';

  @override
  String get copy => 'Kopyala';

  @override
  String get copied => 'Kopyalandı';

  @override
  String get close => 'Kapat';

  @override
  String get deleteAccount => 'Hesabımı sil';

  @override
  String get deleteAccountHelp =>
      'Hesabını ve verilerini siler. Bu işlem geri alınamaz.';

  @override
  String get deleteAccountConfirm =>
      'Hesabını kalıcı olarak silmek için şifreni yaz.';

  @override
  String get deleteAccountConfirmDemo => 'Bu demo hesabı silinsin mi?';

  @override
  String get accountDeleted => 'Hesabın silindi.';

  @override
  String signedInAs(String email) {
    return '$email olarak giriş yapıldı';
  }

  @override
  String get getAccess => 'Erişim al';

  @override
  String get accessLocked => 'Dersler için hesap gerekiyor';

  @override
  String accessLockedBody(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: 'Giriş yap veya hesap oluştur. Yeni hesaplar $days gün ücretsiz.',
      zero: 'Dersleri açmak için giriş yap veya hesap oluştur.',
    );
    return '$_temp0';
  }

  @override
  String get accessEnded => 'Erişimin sona erdi';

  @override
  String get accessEndedBody =>
      'Havale/EFT ile öde, öğretmenin erişimini yeniden açsın.';

  @override
  String get price => 'Ücret';

  @override
  String get bankName => 'Banka';

  @override
  String get accountHolder => 'Alıcı';

  @override
  String get iban => 'IBAN';

  @override
  String paymentReference(String email) {
    return 'Ödeme açıklamasına e-postanı yaz: $email';
  }

  @override
  String get bankDetailsMissing =>
      'Banka bilgileri yakında eklenecek. Lütfen öğretmeninle iletişime geç.';

  @override
  String get iHavePaid => 'Ödemeyi yaptım';

  @override
  String get paymentNoteHint =>
      'Tarih, tutar veya öğretmenin bilmesi gereken bir şey (isteğe bağlı)';

  @override
  String get paymentNoticeSent =>
      'Teşekkürler! Öğretmenin ödemeyi kontrol edip erişimini açacak.';

  @override
  String paymentNoticeSentAt(String date) {
    return 'Ödeme bildirimi $date tarihinde gönderildi.';
  }

  @override
  String get signInToPay =>
      'Kimin ödediğini öğretmenin bilmesi için önce giriş yap.';

  @override
  String get consentUpdatedTitle => 'Koşullarımızı güncelledik';

  @override
  String get consentUpdatedBody =>
      'Devam etmek için güncellenen kullanım koşullarını ve aydınlatma metnini okuyup kabul et.';

  @override
  String get acceptAndContinue => 'Kabul et ve devam et';

  @override
  String get students => 'Öğrenciler';

  @override
  String get studentsEmpty => 'Henüz öğrenci yok.';

  @override
  String get searchStudents => 'Ad veya e-postayla ara';

  @override
  String get filterAll => 'Tümü';

  @override
  String get filterPaymentNotices => 'Ödedim diyenler';

  @override
  String get filterNoAccess => 'Erişimi yok';

  @override
  String get filterActive => 'Etkin';

  @override
  String giveMonths(int months) {
    return '+$months ay';
  }

  @override
  String get turnOffAccess => 'Erişimi kapat';

  @override
  String get pickEndDate => 'Bitiş tarihi seç';

  @override
  String joinedOn(String date) {
    return 'Katılım: $date';
  }

  @override
  String saysPaidOn(String date) {
    return '$date tarihinde ödediğini bildirdi';
  }

  @override
  String get privateNoteHint => 'Özel not (öğrencin göremez)';

  @override
  String get accessUpdated => 'Erişim güncellendi';

  @override
  String get statusTrialShort => 'Deneme';

  @override
  String get statusPaidShort => 'Ödendi';

  @override
  String get statusNoneShort => 'Erişim yok';

  @override
  String daysLeftShort(int days) {
    return '$days gün kaldı';
  }

  @override
  String get liveHostHelp =>
      'Öğrenciler ekranını takip etmek için bu kodu girer. Başka bir bölüme veya derse geçtiğinde onlar da geçer.';

  @override
  String get joinWithCode => 'Ders koduyla katıl';

  @override
  String get classCode => 'Ders kodu';

  @override
  String get join => 'Katıl';

  @override
  String followingLive(String code) {
    return 'Öğretmenini canlı takip ediyorsun · kod $code';
  }

  @override
  String hostingLive(String code) {
    return 'Canlı ders veriyorsun · kod $code';
  }

  @override
  String get liveNotFound => 'Şu anda bu kodla bir canlı ders yok.';

  @override
  String get liveEnded => 'Canlı ders sona erdi.';

  @override
  String get liveDemoNote =>
      'Demo: aynı tarayıcının sekmeleri arasında çalışır.';

  @override
  String get importStarter => 'Başlangıç derslerini içe aktar';

  @override
  String get importStarterHelp =>
      'Uygulamayla gelen dersleri veritabanına kopyalar. Zaten var olan dersler korunur; yeni başlangıç alıştırma PDF\'leri (Ek materyaller) bu derslere eklenir.';

  @override
  String importDone(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count öğe içe aktarıldı',
      zero: 'İçe aktarılacak yeni bir şey yok',
    );
    return '$_temp0';
  }

  @override
  String get becomeStudent => 'Öğrenci ol';

  @override
  String becomeStudentSub(String name) {
    return '$name ile öğrenmenin iki yolu var. Emin değil misin? Ücretsiz denemeyle başla, sonra karar ver.';
  }

  @override
  String get planSelfStudy => 'Kendi kendine';

  @override
  String get planSelfStudySub => 'Uygulamayla kendi hızında öğren.';

  @override
  String get planSelf1 => 'A1’den C1’e tüm dersler';

  @override
  String get planSelf2 => 'Dinleme, testler, yazma ve kelime oyunları';

  @override
  String get planSelf3 => 'Telefonunda ve bilgisayarında';

  @override
  String get planLive => 'Birebir canlı dersler';

  @override
  String planLiveSub(String name) {
    return '$name ile Zoom veya Google Meet üzerinden özel dersler.';
  }

  @override
  String get planLive1 => 'Seviyene ve hızına göre dersler';

  @override
  String get planLive2 => 'Bol bol konuşma pratiği';

  @override
  String get planLive3 => 'Uygulama dahil: dersler ve ödevler';

  @override
  String get startFreeTrial => 'Ücretsiz denemeye başla';

  @override
  String freeTrialNote(int days) {
    String _temp0 = intl.Intl.pluralLogic(
      days,
      locale: localeName,
      other: '$days gün ücretsiz. Kart gerekmez.',
      zero: 'Başlamak için hesap oluştur.',
    );
    return '$_temp0';
  }

  @override
  String get messageOnWhatsApp => 'WhatsApp’tan yaz';

  @override
  String get sendEmail => 'E-posta gönder';

  @override
  String get bookATime => 'Saat seç';

  @override
  String get yourLevelOptional => 'Seviyen (isteğe bağlı)';

  @override
  String get levelNotSure => 'Emin değilim';

  @override
  String get levelBeginner => 'Hiç bilmiyorum';

  @override
  String get howLiveWorks => 'Canlı dersler nasıl işler';

  @override
  String liveStep1(String name) {
    return 'Seviyeni ve sana uygun saatleri yazarak $name ile iletişime geç.';
  }

  @override
  String get liveStep2 => 'Ders saatinde ve ders sayısında anlaşın.';

  @override
  String get liveStep3 =>
      'Havale/EFT ile öde ve derse Zoom veya Google Meet üzerinden katıl.';

  @override
  String contactTitle(String name) {
    return '$name ile iletişim';
  }

  @override
  String get contactSub =>
      'Dersler, seviyeler veya ücretler hakkında sorun mu var? Yaz.';

  @override
  String get contact => 'İletişim';

  @override
  String get exampleContactNote =>
      'Örnek bilgiler: gerçekleri app_config.json dosyasına yazılır.';

  @override
  String get phone => 'Telefon';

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
  String get website => 'Web sitesi';

  @override
  String get enrolEmailSubject => 'Canlı Türkçe dersleri';

  @override
  String myLevelIs(String level) {
    return 'Seviyem: $level';
  }

  @override
  String get openCall => 'Görüşmeyi aç';

  @override
  String get meetingInvalid => 'Bağlantı https:// ile başlamalı';

  @override
  String get roleTutor => 'Eğitmen';

  @override
  String get makeTutor => 'Eğitmen yap';

  @override
  String get removeTutor => 'Eğitmenliği kaldır';

  @override
  String get makeTutorHelp =>
      'Bu kişiye Eğitmen alanını ver (dersler, öğrenciler, canlı ders).';

  @override
  String get isTutorNow => 'Bu kişi bir eğitmen.';

  @override
  String get tutorAdded =>
      'Eğitmen eklendi. /#/tutor adresinden giriş yapabilir';

  @override
  String get tutorRemoved => 'Eğitmenlik kaldırıldı';

  @override
  String get addPoint => 'Dil bilgisi konusu ekle';

  @override
  String get pointHeading => 'Başlık (örn. \"var / yok\")';

  @override
  String get examplesLabel => 'Örnekler';

  @override
  String get addExample => 'Örnek ekle';

  @override
  String get tableField =>
      'Tablo (isteğe bağlı): her satır bir satıra, hücreler | ile ayrılır';

  @override
  String get tableHint => 'kelime | + ek | anlam';

  @override
  String get taskLabel => 'Öğrenciye görev';

  @override
  String get addTurn => 'Cevaplanacak satır ekle';

  @override
  String get numbersField => 'Sayılar: her satıra bir tane, örn. 5 = beş';

  @override
  String get noteLabel => 'Not';

  @override
  String get pairsField =>
      'Eşleştirilecek çiftler: her satıra bir tane, sol = sağ';

  @override
  String get pairsHint => 'Bu ne? = Bu bir simit.';

  @override
  String get pasteList => 'Liste yapıştır';

  @override
  String get pasteListHelp =>
      'Her satıra bir tane: kelime = anlam (sekme de olur). Mevcut satırların sonuna eklenir.';

  @override
  String pasteListAdded(int count) {
    return '$count satır eklendi';
  }

  @override
  String get addLabel => 'Ekle';

  @override
  String get advancedJsonDev =>
      'Gelişmiş (geliştiriciler için): kod olarak düzenle';

  @override
  String get additionalMaterials => 'Ek materyaller';

  @override
  String get additionalMaterialsHelp =>
      'Bu ders için ek alıştırma sayfaları. Açmak için dokunun.';

  @override
  String get noAdditionalMaterials => 'Bu ders için henüz ek materyal yok.';

  @override
  String get additionalMaterialsEditorHelp =>
      'PDF veya Word dosyaları. Derste Ödev\'den sonra son madde olarak görünür.';

  @override
  String get grammarTab => 'Dil bilgisi';

  @override
  String get grammarTabSubtitle => 'Tüm seviyelerdeki tüm dil bilgisi konuları';

  @override
  String get grammarSearch =>
      'Dil bilgisinde ara (örn. -da, var, geçmiş zaman)';

  @override
  String get allLevels => 'Tümü';

  @override
  String grammarCount(int count) {
    return '$count konu';
  }

  @override
  String get openLesson => 'Derse git';

  @override
  String fromLesson(String title) {
    return 'Ders: $title';
  }

  @override
  String get noGrammarFound => 'Aramanızla eşleşen konu yok.';

  @override
  String get backToLesson => 'Derse dön';

  @override
  String get practiceThisGrammar => 'Bu konuyu çalış';

  @override
  String get practice => 'Alıştırma';

  @override
  String get practicePick => 'Doğru kelimeyi seç';

  @override
  String get practiceType => 'Eksik kelimeyi yaz';

  @override
  String get practiceTypeHint => 'Buraya yaz';

  @override
  String get practiceRetryNote => 'Yanlış yaptıklarını bir kez daha deneyelim.';

  @override
  String get practiceDone => 'Tur bitti';

  @override
  String get practiceAgain => 'Yeni tur';

  @override
  String get practiceNone => 'Bu konu için henüz alıştırma sorusu yok.';

  @override
  String practiceTopic(String topic) {
    return 'Konu: $topic';
  }

  @override
  String mixedPracticeLevel(String level) {
    return 'Karışık alıştırma: $level';
  }

  @override
  String get mixedPractice => 'Karışık alıştırma';

  @override
  String get practiceField => 'Alıştırma soruları';

  @override
  String get practiceFieldHint =>
      'Her satıra bir soru. Eksik kelimeyi süslü paranteze yaz, sonra = İngilizcesi, sonra | yanlış seçenekler:';

  @override
  String get lettersHelp => 'Bu harfler nasıl okunur?';

  @override
  String get lettersHelpTitle => 'Özel harfler';

  @override
  String get lettersHelpIntro =>
      'Yazmak için harf tuşuna dokun. Notu görmek için tuşa basılı tut ya da üzerine gel.';

  @override
  String lettersBarNote(String language) {
    return 'Klavyende bu $language harfler olmayabilir (İngilizce klavyede yoktur). Yazmak için birine dokun.';
  }

  @override
  String get dictationTitle => 'Dinle ve kelimeyi yaz';

  @override
  String get listenAgain => 'Dinle';

  @override
  String get speechUnavailable =>
      'Bu cihazda ses çalınamıyor. Canlı derste kelimeyi öğretmenin söyler.';

  @override
  String dictationAnswer(String word) {
    return 'Kelime: $word';
  }

  @override
  String get startLesson => 'Dersi başlat';

  @override
  String get startWithoutCall => 'Görüntülü arama olmadan başlat';

  @override
  String get change => 'Değiştir';

  @override
  String get back => 'Geri';

  @override
  String get startLessonFirst =>
      'İlk seferde görüntülü arama odanı sorarız. Sonrasında tek dokunuş yeter.';

  @override
  String startLessonRoom(String name) {
    return '$name odanı açar ve canlı dersi başlatır.';
  }

  @override
  String get liveForWhom => 'Kimin için:';

  @override
  String get liveForCode => 'Kodu bilen herkes';

  @override
  String liveForGroup(String name) {
    return 'Grup: $name';
  }

  @override
  String liveShareText(String code) {
    return 'Canlı dersime katıl. Kod: $code';
  }

  @override
  String get roomStep1 => 'Görüntülü aramayı nerede yapıyorsun?';

  @override
  String get roomStep2 => 'Görüntülü arama odan';

  @override
  String get roomOther => 'Başka bir hizmet';

  @override
  String get roomPasteHelp =>
      'Bir oda oluştur ya da kendi odanı aç, davet bağlantısını kopyala ve buraya yapıştır.';

  @override
  String get roomJitsiHelp =>
      'Senin için bir oda hazırladık. Olduğu gibi kullanabilirsin.';

  @override
  String roomCreate(String name) {
    return '$name ile oda oluştur';
  }

  @override
  String get roomLink => 'Oda bağlantısı';

  @override
  String get roomRemember => 'Kalıcı odam olarak hatırla';

  @override
  String get joinCall => 'Görüşmeye katıl';

  @override
  String get liveSound => 'Bende de ses';

  @override
  String get liveSoundHelp =>
      'Kayıtlar öğrencinin cihazında çalar. Burada da duymak için aç.';

  @override
  String get liveInvite => 'Kod ve bağlantı';

  @override
  String get liveTapToListen =>
      'Öğretmenin kaydı başlattı. Dinlemek için ▶ simgesine dokun.';

  @override
  String hostingGroup(String name) {
    return '$name grubuna ders veriyorsun';
  }

  @override
  String followingGroup(String name) {
    return '$name grubunun dersi';
  }

  @override
  String groupLessonStarted(String name) {
    return '$name grubunun dersi başladı';
  }

  @override
  String get endClass => 'Dersi bitir';

  @override
  String get play => 'Çal';

  @override
  String get pause => 'Duraklat';

  @override
  String get board => 'Beyaz tahta';

  @override
  String get boardSub => 'Derste çiz ve yaz, sonra kaydet ya da resmi paylaş.';

  @override
  String get boardFree => 'Boş sayfa';

  @override
  String get boardPen => 'Kalem';

  @override
  String get boardText => 'Metin';

  @override
  String get boardEraser => 'Silgi';

  @override
  String boardSize(int n) {
    return 'Boyut $n';
  }

  @override
  String get boardColor => 'Renk';

  @override
  String get boardUndo => 'Geri al';

  @override
  String get boardRedo => 'Yinele';

  @override
  String get boardClear => 'Sayfayı temizle';

  @override
  String get boardPaper => 'Düz, çizgili ya da kareli';

  @override
  String get boardBackground => 'Açık ya da koyu sayfa';

  @override
  String get boardShare => 'Resim olarak paylaş';

  @override
  String get boardSaved => 'Bu cihaza kaydedildi';

  @override
  String get boardSavedList => 'Kayıtlı tahtalar';

  @override
  String get boardNoneSaved => 'Henüz kayıt yok.';

  @override
  String get boardTypeHere => 'Buraya yaz';

  @override
  String get homework => 'Ödev';

  @override
  String get homeworkNote => 'Not (isteğe bağlı)';

  @override
  String get homeworkAnswer => 'Yazılı cevabın';

  @override
  String get homeworkSend => 'Öğretmenime gönder';

  @override
  String get homeworkOtherWays => 'Diğer yollar';

  @override
  String get homeworkEmpty => 'Önce bir görevi işaretle ya da bir cevap yaz.';

  @override
  String get homeworkSent => 'Öğretmenine gönderildi';

  @override
  String homeworkSentOn(String date) {
    return 'Gönderildi: $date';
  }

  @override
  String get homeworkSendAgain => 'Yeniden yap';

  @override
  String get homeworkNoTutor =>
      'Ödevi uygulama içinden göndermek için Hesap sayfasında öğretmeninin kodunu gir.';

  @override
  String get workWaiting => 'Öğretmenini bekliyor';

  @override
  String get workChecked => 'Kontrol edildi';

  @override
  String workCheckedGrade(String grade) {
    return 'Kontrol edildi · not $grade';
  }

  @override
  String get tutorComment => 'Öğretmenin yorumu';

  @override
  String get grade => 'Not';

  @override
  String workCheckedToast(String name) {
    return '$name: kontrol edildi olarak işaretlendi';
  }

  @override
  String get assignTitle => 'Bu ödevi ver';

  @override
  String get assignNoStudents =>
      'Henüz öğrencin yok. Öğrenciler sayfasından davetini gönder.';

  @override
  String get assignNote => 'Öğrenciye mesaj (isteğe bağlı)';

  @override
  String get assignDue => 'Teslim tarihi';

  @override
  String get assign => 'Ödev ver';

  @override
  String assignTo(int count) {
    return '$count öğrenciye ver';
  }

  @override
  String assignDone(int count) {
    return '$count öğrenciye verildi';
  }

  @override
  String dueOn(String date) {
    return 'Teslim: $date';
  }

  @override
  String get inbox => 'Gelen ödevler';

  @override
  String get inboxSub => 'Öğrencilerinin gönderdiği ödevler';

  @override
  String get inboxNew => 'Yeni';

  @override
  String get inboxEmpty => 'Şu anda kontrol edilecek ödev yok.';

  @override
  String get inboxNoneChecked => 'Henüz kontrol edilmiş ödev yok.';

  @override
  String get myTasks => 'Ödevlerim';

  @override
  String get myTasksSub => 'Öğretmeninin verdiği ödevler, notlar ve yorumlar';

  @override
  String get tasksEmpty => 'Henüz ödev yok.';

  @override
  String get sentByMe => 'Gönderdiklerim';

  @override
  String get doTask => 'Ödevi yap';

  @override
  String get tasks => 'Ödevler';

  @override
  String get tasksNone => 'Henüz ödev yok.';

  @override
  String get studentProgress => 'İlerleme';

  @override
  String get progressNone => 'Henüz tamamlanan bölüm yok.';

  @override
  String progressLine(int sections, int lessons) {
    return '$lessons derste $sections bölüm tamamlandı';
  }

  @override
  String progressLast(String lesson) {
    return 'son açılan: $lesson';
  }

  @override
  String inviteTitle(String name) {
    return '$name seni Türkçe öğrenmeye davet ediyor';
  }

  @override
  String inviteBody(String app) {
    return 'Kaydolduktan sonra $app, ilerlemeni ve gönderdiğin ödevleri öğretmenine gösterir.';
  }

  @override
  String inviteDone(String name) {
    return '$name ile kaydın tamam';
  }

  @override
  String get inviteDoneBody =>
      'Öğretmenine ödev gönderebilir ve canlı derslere katılabilirsin.';

  @override
  String get inviteNotFound => 'Bu kodla bir davet yok.';

  @override
  String get inviteIsTutor =>
      'Öğretmen olarak giriş yaptın. Bu bağlantıyı kaydolmak için öğrenciler açar.';

  @override
  String get inviteSwitch =>
      'Zaten bir öğretmenin var. Buraya kaydolursan öğretmenin değişir.';

  @override
  String get enrolWithTutor => 'Kaydol';

  @override
  String get tutorCode => 'Öğretmenin kodu';

  @override
  String get myTutor => 'Öğretmenim';

  @override
  String get haveTutorHelp => 'Öğretmenim var: sana gönderdiği kodu gir.';

  @override
  String haveTutorNow(String name) {
    return 'Öğretmenin: $name';
  }

  @override
  String get otherTutorCode => 'Başka bir kod gir (grup ya da başka öğretmen)';

  @override
  String get iAmTutor => 'Ben öğretmenim';

  @override
  String get tutorRequestHelp =>
      'Türkçe öğretiyor musun? Öğretmen hesabı iste.';

  @override
  String get tutorRequestSent => 'Öğretmen hesabı isteğin yanıt bekliyor.';

  @override
  String get cancelRequest => 'İsteği geri al';

  @override
  String get signUpAsTutor => 'Öğretmenim, burada ders vermek istiyorum';

  @override
  String get myInvite => 'Öğrencilerini davet et';

  @override
  String get myInviteHelp =>
      'Bu bağlantıyı açıp kaydolan herkes senin öğrencin olur.';

  @override
  String inviteShareText(String name, String code) {
    return '$name seni Türkçe öğrenmeye davet ediyor. Kod: $code';
  }

  @override
  String inviteShareGroup(String name, String group, String code) {
    return '$name seni $group grubuna davet ediyor. Kod: $code';
  }

  @override
  String get myContacts => 'Öğrenciler bana nasıl ulaşır';

  @override
  String get myContactsHelp =>
      'Öğrencilerin Telegram ya da WhatsApp seçince ödev bu sohbette açılır.';

  @override
  String get groups => 'Gruplar';

  @override
  String get newGroup => 'Yeni grup';

  @override
  String get groupName => 'Grup adı';

  @override
  String get groupsEmpty =>
      'Henüz grup yok. Her grubun kendi daveti, ödevleri ve canlı dersleri olur.';

  @override
  String get groupInvite => 'Grup daveti';

  @override
  String get groupInviteHelp =>
      'Bununla kaydolan senin öğrencin olur ve gruba katılır.';

  @override
  String get members => 'Üyeler';

  @override
  String membersCount(int count) {
    return '$count öğrenci';
  }

  @override
  String get renameGroup => 'Yeniden adlandır';

  @override
  String get deleteGroup => 'Grubu sil';

  @override
  String deleteGroupConfirm(String name) {
    return '$name grubu silinsin mi? Öğrenciler sende kalır.';
  }

  @override
  String get filterRequests => 'İstekler';

  @override
  String get requestsEmpty => 'İstek yok.';

  @override
  String requestsWaiting(int count) {
    return '$count öğretmen isteği bekliyor';
  }

  @override
  String get studentsSub => 'Davetler, gruplar, ilerleme ve erişim';

  @override
  String get wantsToTeach => 'Öğretmen olmak istiyor';

  @override
  String get requestDeclined => 'İstek reddedildi';

  @override
  String get decline => 'Reddet';

  @override
  String get studentsTutor => 'Öğretmen';

  @override
  String get noTutor => 'yok';

  @override
  String get roleAdmin => 'Yönetici';

  @override
  String get showText => 'Metni göster';

  @override
  String get hideText => 'Metni gizle';

  @override
  String get offlineTitle => 'İnternet bağlantısı yok';

  @override
  String get offlineBody =>
      'Bağlantını kontrol et. Bağlantı gelince sayfa kendiliğinden açılır.';

  @override
  String get retry => 'Tekrar dene';

  @override
  String get workToCheck => 'Kontrol etmeni bekliyor';

  @override
  String get contactSoon => 'İletişim bilgileri yakında buraya eklenecek.';

  @override
  String get noteLoadFailed => 'Not yüklenemedi.';
}
