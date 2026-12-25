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
    for (final e in _prefs.getStringList('practiceBest') ?? const <String>[]) {
      final i = e.lastIndexOf('=');
      if (i > 0) _practiceBest[e.substring(0, i)] = int.tryParse(e.substring(i + 1)) ?? 0;
    }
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

  /// Outside a live lesson only a tutor works in live-class mode (and has the
  /// switch, to see what students see). Students always study alone, so their
  /// progress is saved; joining a live lesson turns live mode on.
  void setModeFor({required bool tutor}) {
    if (!config.liveClassMode || !config.selfStudyMode) return;
    setMode(tutor ? StudyMode.live : StudyMode.selfStudy);
  }

  void setMode(StudyMode m) {
    if (_mode == m) return;
    _mode = m;
    _prefs.setString('studyMode', m.name);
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

  Set<String> get doneSections => _done;

  /// Progress saved in the account [uid]. It is added to what this device
  /// has, or replaces it when the device last belonged to someone else.
  void takeProgress(String uid, List<String> done, String last) {
    final owner = _prefs.getString('progressOwner');
    if (owner != null && owner != uid) {
      _done.clear();
      _lastLessonId = null;
    }
    _prefs.setString('progressOwner', uid);
    _done.addAll(done);
    _prefs.setStringList('doneSections', _done.toList());
    if (_lastLessonId == null && last.isNotEmpty) _lastLessonId = last;
    notifyListeners();
  }

  // ---- grammar practice: best score (0-100) per topic key ----
  final Map<String, int> _practiceBest = {};
  int? practiceBest(String key) => _practiceBest[key];
  void savePractice(String key, int percent) {
    if ((_practiceBest[key] ?? -1) >= percent) return;
    _practiceBest[key] = percent;
    _prefs.setStringList('practiceBest', [for (final e in _practiceBest.entries) '${e.key}=${e.value}']);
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
