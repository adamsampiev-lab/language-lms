// Flutter's own texts (dialog buttons, tooltips, date pickers) in the two
// languages of the interface.
//
// GlobalMaterialLocalizations.delegate & co. do the same for about 80
// languages, all of them downloaded and prepared before the first screen.
// A new interface language needs a case in each load() below and its dates in
// [_dates], copied from Flutter's generated_date_localizations.dart.

import 'package:flutter/cupertino.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:intl/date_symbol_data_custom.dart';
import 'package:intl/date_symbols.dart';
import 'package:intl/intl.dart';

const interfaceLanguageDelegates = <LocalizationsDelegate<dynamic>>[_Material(), _Cupertino(), _Widgets()];

abstract class _Delegate<T> extends LocalizationsDelegate<T> {
  const _Delegate();

  T make(String lang);

  @override
  bool isSupported(Locale locale) => const {'en', 'tr'}.contains(locale.languageCode);

  @override
  Future<T> load(Locale locale) {
    _loadDates();
    return SynchronousFuture(make(locale.languageCode));
  }

  @override
  bool shouldReload(_Delegate<T> old) => false;
}

class _Material extends _Delegate<MaterialLocalizations> {
  const _Material();

  @override
  MaterialLocalizations make(String lang) => (lang == 'tr' ? MaterialLocalizationTr.new : MaterialLocalizationEn.new)(
    fullYearFormat: DateFormat.y(lang),
    compactDateFormat: DateFormat.yMd(lang),
    shortDateFormat: DateFormat.yMMMd(lang),
    mediumDateFormat: DateFormat.MMMEd(lang),
    longDateFormat: DateFormat.yMMMMEEEEd(lang),
    yearMonthFormat: DateFormat.yMMMM(lang),
    shortMonthDayFormat: DateFormat.MMMd(lang),
    decimalFormat: NumberFormat.decimalPattern(lang),
    twoDigitZeroPaddedFormat: NumberFormat('00', lang),
  );
}

class _Cupertino extends _Delegate<CupertinoLocalizations> {
  const _Cupertino();

  @override
  CupertinoLocalizations make(String lang) =>
      (lang == 'tr' ? CupertinoLocalizationTr.new : CupertinoLocalizationEn.new)(
        fullYearFormat: DateFormat.y(lang),
        dayFormat: DateFormat.d(lang),
        weekdayFormat: DateFormat.E(lang),
        mediumDateFormat: DateFormat.MMMEd(lang),
        singleDigitHourFormat: DateFormat('HH', lang),
        singleDigitMinuteFormat: DateFormat.m(lang),
        doubleDigitMinuteFormat: DateFormat('mm', lang),
        singleDigitSecondFormat: DateFormat.s(lang),
        decimalFormat: NumberFormat.decimalPattern(lang),
      );
}

class _Widgets extends _Delegate<WidgetsLocalizations> {
  const _Widgets();

  @override
  WidgetsLocalizations make(String lang) =>
      lang == 'tr' ? const WidgetsLocalizationTr() : const WidgetsLocalizationEn();
}

bool _datesLoaded = false;

void _loadDates() {
  if (_datesLoaded) return;
  _datesLoaded = true;
  for (final (symbols, patterns) in _dates) {
    initializeDateFormattingCustom(locale: symbols.NAME, symbols: symbols, patterns: patterns);
  }
}

final _dates = [
  (
    DateSymbols(
      NAME: 'en',
      ERAS: const <String>['BC', 'AD'],
      ERANAMES: const <String>['Before Christ', 'Anno Domini'],
      NARROWMONTHS: const <String>['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D'],
      STANDALONENARROWMONTHS: const <String>['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D'],
      MONTHS: const <String>[
        'January',
        'February',
        'March',
        'April',
        'May',
        'June',
        'July',
        'August',
        'September',
        'October',
        'November',
        'December',
      ],
      STANDALONEMONTHS: const <String>[
        'January',
        'February',
        'March',
        'April',
        'May',
        'June',
        'July',
        'August',
        'September',
        'October',
        'November',
        'December',
      ],
      SHORTMONTHS: const <String>['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
      STANDALONESHORTMONTHS: const <String>[
        'Jan',
        'Feb',
        'Mar',
        'Apr',
        'May',
        'Jun',
        'Jul',
        'Aug',
        'Sep',
        'Oct',
        'Nov',
        'Dec',
      ],
      WEEKDAYS: const <String>['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
      STANDALONEWEEKDAYS: const <String>['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
      SHORTWEEKDAYS: const <String>['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],
      STANDALONESHORTWEEKDAYS: const <String>['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],
      NARROWWEEKDAYS: const <String>['S', 'M', 'T', 'W', 'T', 'F', 'S'],
      STANDALONENARROWWEEKDAYS: const <String>['S', 'M', 'T', 'W', 'T', 'F', 'S'],
      SHORTQUARTERS: const <String>['Q1', 'Q2', 'Q3', 'Q4'],
      QUARTERS: const <String>['1st quarter', '2nd quarter', '3rd quarter', '4th quarter'],
      AMPMS: const <String>['AM', 'PM'],
      DATEFORMATS: const <String>['EEEE, MMMM d, y', 'MMMM d, y', 'MMM d, y', 'M/d/yy'],
      TIMEFORMATS: const <String>['h:mm:ss a zzzz', 'h:mm:ss a z', 'h:mm:ss a', 'h:mm a'],
      FIRSTDAYOFWEEK: 6,
      WEEKENDRANGE: const <int>[5, 6],
      FIRSTWEEKCUTOFFDAY: 5,
      DATETIMEFORMATS: const <String>["{1} 'at' {0}", "{1} 'at' {0}", '{1}, {0}', '{1}, {0}'],
    ),
    const <String, String>{
      'd': 'd',
      'E': 'ccc',
      'EEEE': 'cccc',
      'LLL': 'LLL',
      'LLLL': 'LLLL',
      'M': 'L',
      'Md': 'M/d',
      'MEd': 'EEE, M/d',
      'MMM': 'LLL',
      'MMMd': 'MMM d',
      'MMMEd': 'EEE, MMM d',
      'MMMM': 'LLLL',
      'MMMMd': 'MMMM d',
      'MMMMEEEEd': 'EEEE, MMMM d',
      'QQQ': 'QQQ',
      'QQQQ': 'QQQQ',
      'y': 'y',
      'yM': 'M/y',
      'yMd': 'M/d/y',
      'yMEd': 'EEE, M/d/y',
      'yMMM': 'MMM y',
      'yMMMd': 'MMM d, y',
      'yMMMEd': 'EEE, MMM d, y',
      'yMMMM': 'MMMM y',
      'yMMMMd': 'MMMM d, y',
      'yMMMMEEEEd': 'EEEE, MMMM d, y',
      'yQQQ': 'QQQ y',
      'yQQQQ': 'QQQQ y',
      'H': 'HH',
      'Hm': 'HH:mm',
      'Hms': 'HH:mm:ss',
      'j': 'h a',
      'jm': 'h:mm a',
      'jms': 'h:mm:ss a',
      'jmv': 'h:mm a v',
      'jmz': 'h:mm a z',
      'jz': 'h a z',
      'm': 'm',
      'ms': 'mm:ss',
      's': 's',
      'v': 'v',
      'z': 'z',
      'zzzz': 'zzzz',
      'ZZZZ': 'ZZZZ',
    },
  ),
  (
    DateSymbols(
      NAME: 'tr',
      ERAS: const <String>['MÖ', 'MS'],
      ERANAMES: const <String>['Milattan Önce', 'Milattan Sonra'],
      NARROWMONTHS: const <String>['O', 'Ş', 'M', 'N', 'M', 'H', 'T', 'A', 'E', 'E', 'K', 'A'],
      STANDALONENARROWMONTHS: const <String>['O', 'Ş', 'M', 'N', 'M', 'H', 'T', 'A', 'E', 'E', 'K', 'A'],
      MONTHS: const <String>[
        'Ocak',
        'Şubat',
        'Mart',
        'Nisan',
        'Mayıs',
        'Haziran',
        'Temmuz',
        'Ağustos',
        'Eylül',
        'Ekim',
        'Kasım',
        'Aralık',
      ],
      STANDALONEMONTHS: const <String>[
        'Ocak',
        'Şubat',
        'Mart',
        'Nisan',
        'Mayıs',
        'Haziran',
        'Temmuz',
        'Ağustos',
        'Eylül',
        'Ekim',
        'Kasım',
        'Aralık',
      ],
      SHORTMONTHS: const <String>['Oca', 'Şub', 'Mar', 'Nis', 'May', 'Haz', 'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara'],
      STANDALONESHORTMONTHS: const <String>[
        'Oca',
        'Şub',
        'Mar',
        'Nis',
        'May',
        'Haz',
        'Tem',
        'Ağu',
        'Eyl',
        'Eki',
        'Kas',
        'Ara',
      ],
      WEEKDAYS: const <String>['Pazar', 'Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi'],
      STANDALONEWEEKDAYS: const <String>['Pazar', 'Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi'],
      SHORTWEEKDAYS: const <String>['Paz', 'Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt'],
      STANDALONESHORTWEEKDAYS: const <String>['Paz', 'Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt'],
      NARROWWEEKDAYS: const <String>['P', 'P', 'S', 'Ç', 'P', 'C', 'C'],
      STANDALONENARROWWEEKDAYS: const <String>['P', 'P', 'S', 'Ç', 'P', 'C', 'C'],
      SHORTQUARTERS: const <String>['Ç1', 'Ç2', 'Ç3', 'Ç4'],
      QUARTERS: const <String>['1. çeyrek', '2. çeyrek', '3. çeyrek', '4. çeyrek'],
      AMPMS: const <String>['ÖÖ', 'ÖS'],
      DATEFORMATS: const <String>['d MMMM y EEEE', 'd MMMM y', 'd MMM y', 'd.MM.y'],
      TIMEFORMATS: const <String>['HH:mm:ss zzzz', 'HH:mm:ss z', 'HH:mm:ss', 'HH:mm'],
      FIRSTDAYOFWEEK: 0,
      WEEKENDRANGE: const <int>[5, 6],
      FIRSTWEEKCUTOFFDAY: 6,
      DATETIMEFORMATS: const <String>['{1} {0}', '{1} {0}', '{1} {0}', '{1} {0}'],
    ),
    const <String, String>{
      'd': 'd',
      'E': 'ccc',
      'EEEE': 'cccc',
      'LLL': 'LLL',
      'LLLL': 'LLLL',
      'M': 'L',
      'Md': 'd/M',
      'MEd': 'd/MM EEE',
      'MMM': 'LLL',
      'MMMd': 'd MMM',
      'MMMEd': 'd MMMM EEE',
      'MMMM': 'LLLL',
      'MMMMd': 'd MMMM',
      'MMMMEEEEd': 'd MMMM EEEE',
      'QQQ': 'QQQ',
      'QQQQ': 'QQQQ',
      'y': 'y',
      'yM': 'MM/y',
      'yMd': 'dd.MM.y',
      'yMEd': 'd.M.y EEE',
      'yMMM': 'MMM y',
      'yMMMd': 'd MMM y',
      'yMMMEd': 'd MMM y EEE',
      'yMMMM': 'MMMM y',
      'yMMMMd': 'd MMMM y',
      'yMMMMEEEEd': 'd MMMM y EEEE',
      'yQQQ': 'y QQQ',
      'yQQQQ': 'y QQQQ',
      'H': 'HH',
      'Hm': 'HH:mm',
      'Hms': 'HH:mm:ss',
      'j': 'HH',
      'jm': 'HH:mm',
      'jms': 'HH:mm:ss',
      'jmv': 'HH:mm v',
      'jmz': 'HH:mm z',
      'jz': 'HH z',
      'm': 'm',
      'ms': 'mm:ss',
      's': 's',
      'v': 'v',
      'z': 'z',
      'zzzz': 'zzzz',
      'ZZZZ': 'ZZZZ',
    },
  ),
];
