// App configuration: everything that changes from one tutor app to the next.
//
// The values live in `assets/config/app_config.json`, so a new tutor app is
// mostly a matter of editing that file (name, level system, interface
// languages, colours, fonts, special letters) rather than changing Dart code.

import 'dart:convert';

import 'package:flutter/services.dart' show rootBundle;
import 'package:flutter/widgets.dart';

import '../utils/localized.dart';

/// One level in the tutor's level system (e.g. CEFR "A1", HSK "3", or custom).
class LevelDef {
  final String id;
  final Map<String, dynamic> name; // localized, e.g. {"en": "Beginner"}

  const LevelDef({required this.id, required this.name});

  factory LevelDef.fromJson(Map<String, dynamic> j) =>
      LevelDef(id: j['id'] as String, name: asLocalizedMap(j['name']));
}

/// An interface language the user can switch to.
class UiLanguage {
  final String code; // ISO code, e.g. "en", "tr", "ar"
  final String label; // short label for the switch, e.g. "EN"

  const UiLanguage(this.code, this.label);

  /// Flutter decides text direction from the locale, so Arabic, Persian,
  /// Hebrew and Urdu automatically lay out right-to-left.
  bool get isRtl => const {'ar', 'fa', 'he', 'ur'}.contains(code);
}

/// Colours for one brightness (light or dark). Hex strings in the JSON.
class Palette {
  final Color bg, surface, surface2, ink, muted, line;
  final Color accent, onAccent, accentSoft, heroBlock, good, bad;

  const Palette({
    required this.bg,
    required this.surface,
    required this.surface2,
    required this.ink,
    required this.muted,
    required this.line,
    required this.accent,
    required this.onAccent,
    required this.accentSoft,
    required this.heroBlock,
    required this.good,
    required this.bad,
  });

  static Color _hex(String s) =>
      Color(int.parse('FF${s.replaceFirst('#', '')}', radix: 16));

  factory Palette.fromJson(Map<String, dynamic> j) => Palette(
        bg: _hex(j['bg']),
        surface: _hex(j['surface']),
        surface2: _hex(j['surface2']),
        ink: _hex(j['ink']),
        muted: _hex(j['muted']),
        line: _hex(j['line']),
        accent: _hex(j['accent']),
        onAccent: _hex(j['onAccent']),
        accentSoft: _hex(j['accentSoft']),
        heroBlock: _hex(j['heroBlock']),
        good: _hex(j['good']),
        bad: _hex(j['bad']),
      );
}

/// Manual bank transfer (EFT/IBAN) details shown to students.
class PaymentConfig {
  final String method; // "eft"
  final Map<String, dynamic> price; // localized, e.g. {"en": "50 USD / month"}
  final String bankName;
  final String accountHolder;
  final String iban;
  final Map<String, dynamic> note; // localized extra instructions
  final List<int> accessMonthsOptions; // quick buttons in the tutor's student list

  const PaymentConfig({
    required this.method,
    required this.price,
    required this.bankName,
    required this.accountHolder,
    required this.iban,
    required this.note,
    required this.accessMonthsOptions,
  });

  factory PaymentConfig.fromJson(Map<String, dynamic> j) => PaymentConfig(
        method: (j['method'] ?? 'eft') as String,
        price: asLocalizedMap(j['price']),
        bankName: (j['bankName'] ?? '') as String,
        accountHolder: (j['accountHolder'] ?? '') as String,
        iban: (j['iban'] ?? '') as String,
        note: asLocalizedMap(j['note']),
        accessMonthsOptions: List<int>.from(j['accessMonthsOptions'] ?? const [1, 3, 6]),
      );
}

/// How people reach the tutor. Empty fields are not shown. Every field is
/// turned into a link: email -> mailto:, phone -> tel:, whatsapp -> wa.me,
/// instagram/telegram/youtube/facebook/linkedin -> profile pages.
class ContactConfig {
  final String email, phone, whatsapp, instagram, telegram, youtube, facebook, linkedin, website;
  final String bookingUrl; // e.g. a Calendly page for live classes
  final Map<String, dynamic> location; // localized, e.g. {"en": "Istanbul · online"}
  final Map<String, dynamic> whatsappMessage; // localized first message

  const ContactConfig({
    this.email = '',
    this.phone = '',
    this.whatsapp = '',
    this.instagram = '',
    this.telegram = '',
    this.youtube = '',
    this.facebook = '',
    this.linkedin = '',
    this.website = '',
    this.bookingUrl = '',
    this.location = const {},
    this.whatsappMessage = const {},
  });

  bool get isEmpty => [email, phone, whatsapp, instagram, telegram, youtube, facebook, linkedin, website].every((v) => v.isEmpty);

  factory ContactConfig.fromJson(Map<String, dynamic> j) {
    String s(String k) => ((j[k] ?? '') as String).trim();
    return ContactConfig(
      email: s('email'),
      phone: s('phone'),
      whatsapp: s('whatsapp'),
      instagram: s('instagram'),
      telegram: s('telegram'),
      youtube: s('youtube'),
      facebook: s('facebook'),
      linkedin: s('linkedin'),
      website: s('website'),
      bookingUrl: s('bookingUrl'),
      location: asLocalizedMap(j['location']),
      whatsappMessage: asLocalizedMap(j['whatsappMessage']),
    );
  }

  /// Shown in demo mode while no real details are filled in.
  static const example = ContactConfig(
    email: 'tutor@example.com',
    phone: '+90 555 000 00 00',
    whatsapp: '+90 555 000 00 00',
    instagram: 'example',
    website: 'https://example.com',
  );
}

class AppConfig {
  final String appName;
  final String tutorName;

  /// The language being taught, e.g. "tr". Lesson text in this language is
  /// stored under this key in the content files.
  final String targetLanguageCode;
  final Map<String, dynamic> targetLanguageName;

  /// Letter buttons shown under every text box where students type the
  /// target language (empty list = no letter bar).
  final List<String> specialLettersLower;
  final List<String> specialLettersUpper;

  /// Optional vowel-mark buttons after the letters (e.g. Arabic fatha,
  /// damma, kasra). Shown on a dotted circle so the mark is visible.
  final List<String> specialMarks;

  /// Special letter -> plain letter, e.g. {"ç": "c"}. Lets the write game say
  /// "almost" when only the marks are missing.
  final Map<String, String> letterFold;

  final List<UiLanguage> uiLanguages;
  final String defaultUiLanguage;

  final Map<String, dynamic> levelSystemName;
  final List<LevelDef> levels;

  final Palette light;
  final Palette dark;
  final String displayFont;
  final String bodyFont;

  /// Fonts tried, in order, for characters the main fonts lack (e.g. an
  /// Arabic font behind a Latin/Cyrillic one). All must be bundled.
  final List<String> fontFallback;

  /// Font and size scale for lesson text in the language taught (e.g. a
  /// Naskh face set 25% larger for Arabic). Empty / 1 = same as the body.
  final String targetFont;
  final double targetFontScale;

  /// Show the "vowel marks" switch (Arabic harakat, Hebrew niqqud). Lesson
  /// text is stored fully vowelled; the app removes marks when switched off.
  final bool marksToggle;

  /// Show the "transliteration" switch. Items carry it as
  /// "tl": {"en": "...", "ru": "..."}; levels without it just leave it out.
  final bool transliteration;

  /// Home-page hero texts (localized).
  final Map<String, dynamic> heroEyebrow;
  final Map<String, dynamic> heroHeadline;
  final Map<String, dynamic> heroBody;

  /// Optional home-page photo (an asset path, e.g. "assets/hero/tea.jpg"),
  /// its credit line (required by CC licences) and a link to its source.
  final String heroImage;
  final String heroImageCredit;
  final String heroImageCreditUrl;

  /// "local" = content bundled in the app + edits saved in the browser
  /// (demo / testing, no server needed). "firebase" = Firestore + Storage.
  final String backend;

  /// Only used when backend == "local": password for the demo Tutor area.
  final String demoTutorPassword;

  final bool liveClassMode;
  final bool selfStudyMode;
  final int freeTrialDays;

  /// Optional "join class" links, e.g. {"zoom": "https://...", "meet": "..."}.
  final Map<String, String> classLinks;

  /// Students must sign in (and have a free week or paid access) to open
  /// lessons. Always on with Firebase unless set to false; off in demo mode
  /// unless set to true.
  final bool requireAccount;

  /// How students pay, shown on the access screen. method: "eft" (manual bank
  /// transfer, tutor switches access on) – the only method built so far.
  final PaymentConfig payment;

  /// Contact shown on the privacy notice (data controller), e.g. an email.
  final String privacyContact;

  final ContactConfig contact;

  /// Price line for one-to-one live classes on the "Become a student" page
  /// (localized), e.g. {"en": "20 USD / hour"}. Empty = not shown.
  final Map<String, dynamic> livePrice;

  const AppConfig({
    required this.appName,
    required this.tutorName,
    required this.targetLanguageCode,
    required this.targetLanguageName,
    required this.specialLettersLower,
    required this.specialLettersUpper,
    this.specialMarks = const [],
    required this.letterFold,
    required this.uiLanguages,
    required this.defaultUiLanguage,
    required this.levelSystemName,
    required this.levels,
    required this.light,
    required this.dark,
    required this.displayFont,
    required this.bodyFont,
    this.fontFallback = const [],
    this.targetFont = '',
    this.targetFontScale = 1,
    this.marksToggle = false,
    this.transliteration = false,
    required this.heroEyebrow,
    required this.heroHeadline,
    required this.heroBody,
    this.heroImage = '',
    this.heroImageCredit = '',
    this.heroImageCreditUrl = '',
    required this.backend,
    required this.demoTutorPassword,
    required this.liveClassMode,
    required this.selfStudyMode,
    required this.freeTrialDays,
    required this.classLinks,
    required this.requireAccount,
    required this.payment,
    required this.privacyContact,
    required this.contact,
    required this.livePrice,
  });

  bool get usesFirebase => backend == 'firebase';

  List<Locale> get locales => uiLanguages.map((l) => Locale(l.code)).toList();

  LevelDef? levelById(String id) {
    for (final l in levels) {
      if (l.id == id) return l;
    }
    return null;
  }

  factory AppConfig.fromJson(Map<String, dynamic> j) {
    final letters = (j['specialLetters'] ?? {}) as Map<String, dynamic>;
    final theme = j['theme'] as Map<String, dynamic>;
    final hero = (j['hero'] ?? {}) as Map<String, dynamic>;
    final features = (j['features'] ?? {}) as Map<String, dynamic>;
    final target = j['targetLanguage'] as Map<String, dynamic>;
    final levelSystem = j['levelSystem'] as Map<String, dynamic>;
    return AppConfig(
      appName: j['appName'] as String,
      tutorName: (j['tutorName'] ?? '') as String,
      targetLanguageCode: target['code'] as String,
      targetLanguageName: asLocalizedMap(target['name']),
      specialLettersLower: List<String>.from(letters['lower'] ?? const []),
      specialLettersUpper: List<String>.from(letters['upper'] ?? const []),
      specialMarks: List<String>.from(letters['marks'] ?? const []),
      letterFold: Map<String, String>.from(letters['fold'] ?? const {}),
      uiLanguages: [
        for (final l in (j['interfaceLanguages'] as List))
          UiLanguage(l['code'] as String, l['label'] as String),
      ],
      defaultUiLanguage: j['defaultInterfaceLanguage'] as String,
      levelSystemName: asLocalizedMap(levelSystem['name']),
      levels: [
        for (final l in (levelSystem['levels'] as List))
          LevelDef.fromJson(l as Map<String, dynamic>),
      ],
      light: Palette.fromJson(theme['light'] as Map<String, dynamic>),
      dark: Palette.fromJson(theme['dark'] as Map<String, dynamic>),
      displayFont: (theme['displayFont'] ?? 'Inter') as String,
      bodyFont: (theme['bodyFont'] ?? 'Inter') as String,
      fontFallback: List<String>.from(theme['fontFallback'] ?? const []),
      targetFont: (theme['targetFont'] ?? '') as String,
      targetFontScale: ((theme['targetFontScale'] ?? 1) as num).toDouble(),
      marksToggle: (target['marksToggle'] ?? false) as bool,
      transliteration: (target['transliteration'] ?? false) as bool,
      heroEyebrow: asLocalizedMap(hero['eyebrow']),
      heroHeadline: asLocalizedMap(hero['headline']),
      heroBody: asLocalizedMap(hero['body']),
      heroImage: (hero['image'] ?? '') as String,
      heroImageCredit: (hero['imageCredit'] ?? '') as String,
      heroImageCreditUrl: (hero['imageCreditUrl'] ?? '') as String,
      // `flutter build web --dart-define=BACKEND=local` builds a demo copy
      // without changing this file.
      backend: _backendOverride.isNotEmpty ? _backendOverride : (j['backend'] ?? 'local') as String,
      demoTutorPassword: (j['demoTutorPassword'] ?? 'tutor') as String,
      liveClassMode: (features['liveClass'] ?? true) as bool,
      selfStudyMode: (features['selfStudy'] ?? true) as bool,
      freeTrialDays: (features['freeTrialDays'] ?? 0) as int,
      classLinks: Map<String, String>.from(j['classLinks'] ?? const {}),
      requireAccount: (features['requireAccount'] ??
          ((_backendOverride.isNotEmpty ? _backendOverride : j['backend'] ?? 'local') == 'firebase')) as bool,
      payment: PaymentConfig.fromJson((j['payment'] ?? const {}) as Map<String, dynamic>),
      privacyContact: (j['privacyContact'] ?? '') as String,
      contact: ContactConfig.fromJson((j['contact'] ?? const {}) as Map<String, dynamic>),
      livePrice: asLocalizedMap((j['enrol'] as Map?)?['livePrice']),
    );
  }

  static const _backendOverride = String.fromEnvironment('BACKEND');

  static Future<AppConfig> load() async {
    final raw = await rootBundle.loadString('assets/config/app_config.json');
    return AppConfig.fromJson(jsonDecode(raw) as Map<String, dynamic>);
  }
}
