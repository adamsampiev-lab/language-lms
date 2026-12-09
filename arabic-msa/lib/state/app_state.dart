// User preferences and progress, saved on the device.
//
// Interface language, light/dark choice, live-class vs self-study mode,
// which sections the student has finished and the last lesson opened.

import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../config/app_config.dart';

enum StudyMode { live, selfStudy }

class AppState extends ChangeNotifier {
  final AppConfig config;
  final SharedPreferences _prefs;

  AppState(this.config, this._prefs) {
    final savedLang = _prefs.getString('uiLang');
    _uiLang = config.uiLanguages.any((l) => l.code == savedLang)
        ? savedLang!
        : config.defaultUiLanguage;
    _themeMode = ThemeMode.values.byName(_prefs.getString('themeMode') ?? 'system');
    final defaultMode = config.selfStudyMode ? 'selfStudy' : 'live';
    _mode = StudyMode.values.byName(_prefs.getString('studyMode') ?? defaultMode);
    _done = (_prefs.getStringList('doneSections') ?? const []).toSet();
    _lastLessonId = _prefs.getString('lastLesson');
    _showMarks = _prefs.getBool('showMarks') ?? true;
    _showTranslit = _prefs.getBool('showTranslit') ?? true;
  }

  static Future<AppState> load(AppConfig config) async =>
      AppState(config, await SharedPreferences.getInstance());

  // ---- interface language ----
  late String _uiLang;
  String get uiLang => _uiLang;
  Locale get locale => Locale(_uiLang);
  void setUiLang(String code) {
    _uiLang = code;
    _prefs.setString('uiLang', code);
    notifyListeners();
  }

  // ---- light / dark (follows the phone unless the user picks one) ----
  late ThemeMode _themeMode;
  ThemeMode get themeMode => _themeMode;
  void setThemeMode(ThemeMode m) {
    _themeMode = m;
    _prefs.setString('themeMode', m.name);
    notifyListeners();
  }

  // ---- live class / self-study ----
  late StudyMode _mode;
  StudyMode get mode => _mode;
  bool get isLive => _mode == StudyMode.live;
  void setMode(StudyMode m) {
    _mode = m;
    _prefs.setString('studyMode', m.name);
    notifyListeners();
  }

  // ---- vowel marks (harakat) and transliteration ----
  // Both on by default; each learner can switch them off (lesson header).
  late bool _showMarks;
  bool get showMarks => _showMarks;
  void setShowMarks(bool v) {
    if (_showMarks == v) return;
    _showMarks = v;
    _prefs.setBool('showMarks', v);
    notifyListeners();
  }

  late bool _showTranslit;
  bool get showTranslit => _showTranslit;
  void setShowTranslit(bool v) {
    _showTranslit = v;
    _prefs.setBool('showTranslit', v);
    notifyListeners();
  }

  // ---- progress ----
  late Set<String> _done;
  bool isDone(String lessonId, int sectionIndex) => _done.contains('$lessonId#$sectionIndex');
  int doneCount(String lessonId) => _done.where((k) => k.startsWith('$lessonId#')).length;
  void setDone(String lessonId, int sectionIndex, bool value) {
    final k = '$lessonId#$sectionIndex';
    value ? _done.add(k) : _done.remove(k);
    _prefs.setStringList('doneSections', _done.toList());
    notifyListeners();
  }

  String? _lastLessonId;
  String? get lastLessonId => _lastLessonId;
  void setLastLesson(String id) {
    if (_lastLessonId == id) return;
    _lastLessonId = id;
    _prefs.setString('lastLesson', id);
    // No notifyListeners: avoids rebuilding while a lesson screen builds.
  }
}
