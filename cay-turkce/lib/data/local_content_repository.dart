// Demo backend: bundled JSON + edits saved on this device.
//
// Good for: trying the app, testing the Tutor area, working offline.
// Not for real students: edits stay on the one device/browser that made them.

import 'dart:convert';
import 'dart:typed_data';

import 'package:flutter/services.dart' show rootBundle;
import 'package:shared_preferences/shared_preferences.dart';

import '../config/app_config.dart';
import '../models/content.dart';
import 'content_repository.dart';

class LocalContentRepository extends ContentRepository {
  final AppConfig config;
  LocalContentRepository(this.config);

  static const _prefsKey = 'local_content_overrides_v1';

  /// Uploads are kept as data: URLs inside device storage, which is small,
  /// so the demo refuses big files. Firebase mode has no such limit.
  static const maxDemoUploadBytes = 4 * 1024 * 1024;

  final Map<String, Unit> _units = {};
  final Map<String, Lesson> _lessons = {};
  final Map<String, CastMember> _cast = {};

  @override
  Map<String, CastMember> get cast => _cast;

  @override
  List<Unit> get units {
    final order = {for (var i = 0; i < config.levels.length; i++) config.levels[i].id: i};
    final list = _units.values.toList()
      ..sort((a, b) {
        final la = order[a.level] ?? 999, lb = order[b.level] ?? 999;
        return la != lb ? la.compareTo(lb) : a.number.compareTo(b.number);
      });
    return list;
  }

  @override
  Future<void> init() async {
    // 1. Bundled seed content, listed in assets/content/index.json.
    final index = jsonDecode(await rootBundle.loadString('assets/content/index.json'))
        as Map<String, dynamic>;
    for (final path in (index['units'] as List? ?? const [])) {
      final u = Unit(jsonDecode(await rootBundle.loadString('assets/content/$path')));
      _units[u.id] = u;
    }
    for (final path in (index['lessons'] as List? ?? const [])) {
      final l = Lesson(jsonDecode(await rootBundle.loadString('assets/content/$path')));
      _lessons[l.id] = l;
    }
    final castPath = index['cast'] as String?;
    if (castPath != null) {
      final c = jsonDecode(await rootBundle.loadString('assets/content/$castPath'))
          as Map<String, dynamic>;
      c.forEach((id, v) => _cast[id] = CastMember(id, v['name'] as String, v['role']));
    }

    // 2. Tutor edits made on this device override the seed.
    final prefs = await SharedPreferences.getInstance();
    final raw = prefs.getString(_prefsKey);
    if (raw != null) {
      final o = jsonDecode(raw) as Map<String, dynamic>;
      final deleted = {...(o['deletedLessons'] as List? ?? const [])};
      (o['units'] as Map? ?? {}).forEach((id, j) {
        final saved = Unit(Map<String, dynamic>.from(j));
        final bundled = _units[id];
        // A unit saved on this device before new starter lessons were added
        // (e.g. the A1 alphabet lesson): add them back, in the starter order,
        // then the lessons the tutor added.
        if (bundled != null) {
          final have = saved.lessonIds;
          final missing = bundled.lessonIds.where((l) => !have.contains(l) && !deleted.contains(l));
          if (missing.isNotEmpty) {
            final order = [
              for (final l in bundled.lessonIds)
                if (have.contains(l) || !deleted.contains(l)) l,
              ...have.where((l) => !bundled.lessonIds.contains(l)),
            ];
            saved.data['lessons'] = order;
          }
        }
        _units[id] = saved;
      });
      (o['lessons'] as Map? ?? {}).forEach((id, j) => _lessons[id] = Lesson(Map<String, dynamic>.from(j)));
      for (final id in deleted) {
        _lessons.remove(id);
      }
    }
  }

  @override
  Future<List<Lesson>> lessonsOfUnit(String unitId, {bool includeDrafts = false}) async {
    final u = _units[unitId];
    if (u == null) return [];
    return [
      for (final id in u.lessonIds)
        if (_lessons[id] != null && (includeDrafts || _lessons[id]!.published)) _lessons[id]!,
    ];
  }

  @override
  Future<Lesson?> lesson(String id) async => _lessons[id];

  // ----- writes: kept in device storage -----

  Future<Map<String, dynamic>> _readOverrides(SharedPreferences prefs) async {
    final raw = prefs.getString(_prefsKey);
    return raw == null
        ? {'units': {}, 'lessons': {}, 'deletedLessons': []}
        : jsonDecode(raw) as Map<String, dynamic>;
  }

  Future<void> _write(void Function(Map<String, dynamic> o) change) async {
    final prefs = await SharedPreferences.getInstance();
    final o = await _readOverrides(prefs);
    o['units'] ??= {};
    o['lessons'] ??= {};
    o['deletedLessons'] ??= [];
    change(o);
    await prefs.setString(_prefsKey, jsonEncode(o));
    notifyListeners();
  }

  @override
  Future<void> saveLesson(Lesson lesson) async {
    _lessons[lesson.id] = lesson.copy();
    await _write((o) {
      (o['lessons'] as Map)[lesson.id] = lesson.toJson();
      (o['deletedLessons'] as List).remove(lesson.id);
    });
  }

  @override
  Future<void> deleteLesson(String lessonId) async {
    _lessons.remove(lessonId);
    await _write((o) {
      (o['lessons'] as Map).remove(lessonId);
      (o['deletedLessons'] as List).add(lessonId);
    });
  }

  @override
  Future<void> saveUnit(Unit unit) async {
    _units[unit.id] = unit;
    await _write((o) => (o['units'] as Map)[unit.id] = unit.toJson());
  }

  @override
  Future<UploadedFile> upload({
    required Uint8List bytes,
    required String fileName,
    required String folder,
    String? contentType,
  }) async {
    if (bytes.length > maxDemoUploadBytes) {
      throw Exception('Demo mode keeps files on this device and allows up to 4 MB. '
          'Switch the app to Firebase for bigger files.');
    }
    final type = contentType ?? guessContentType(fileName);
    return UploadedFile('data:$type;base64,${base64Encode(bytes)}', fileName);
  }

  /// Forget all edits made on this device (Tutor area → "Reset demo").
  Future<void> resetDemo() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(_prefsKey);
    _units.clear();
    _lessons.clear();
    _cast.clear();
    await init();
    notifyListeners();
  }
}

String guessContentType(String fileName) {
  final f = fileName.toLowerCase();
  if (f.endsWith('.mp3')) return 'audio/mpeg';
  if (f.endsWith('.m4a')) return 'audio/mp4';
  if (f.endsWith('.wav')) return 'audio/wav';
  if (f.endsWith('.ogg')) return 'audio/ogg';
  if (f.endsWith('.png')) return 'image/png';
  if (f.endsWith('.jpg') || f.endsWith('.jpeg')) return 'image/jpeg';
  if (f.endsWith('.webp')) return 'image/webp';
  if (f.endsWith('.pdf')) return 'application/pdf';
  if (f.endsWith('.docx')) {
    return 'application/vnd.openxmlformats-officedocument.wordprocessingml.document';
  }
  if (f.endsWith('.doc')) return 'application/msword';
  if (f.endsWith('.mp4')) return 'video/mp4';
  return 'application/octet-stream';
}
