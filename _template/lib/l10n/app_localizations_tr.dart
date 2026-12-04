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
}
