// Production backend: Cloud Firestore + Firebase Storage.
//
// Firestore layout (one Firebase project per tutor):
//   units/{unitId}     { level, unit, json }        json = the unit as text
//   lessons/{lessonId} { level, unit, lesson, published, updatedAt, json }
//   lessonCards/{id}   { unit, lesson, published, json }  title etc. without
//                       the content, so anyone can browse the lesson list
//                       while the lessons themselves need access
//   settings/cast      { json }
// Storage layout:
//   media/{lessonId}/{timestamp}_{fileName}     audio and pictures
//   handouts/{lessonId}/{timestamp}_{fileName}  PDF / Word handouts
//
// Why a `json` text field? Firestore cannot store a list inside a list, and
// some sections need that (grammar tables, matching pairs, number lists).
// Keeping the lesson as one JSON text also means the file format, the demo
// mode and the database are exactly the same thing.

import 'dart:convert';
import 'dart:typed_data';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_storage/firebase_storage.dart';
import 'package:flutter/services.dart' show rootBundle;

import '../config/app_config.dart';
import '../models/content.dart';
import 'content_repository.dart';
import 'local_content_repository.dart' show guessContentType;

class FirestoreContentRepository extends ContentRepository {
  final AppConfig config;
  FirestoreContentRepository(this.config);

  final _db = FirebaseFirestore.instance;
  final _storage = FirebaseStorage.instance;

  final Map<String, Unit> _units = {};
  final Map<String, CastMember> _cast = {};

  @override
  Map<String, CastMember> get cast => _cast;

  @override
  List<Unit> get units {
    final order = {for (var i = 0; i < config.levels.length; i++) config.levels[i].id: i};
    return _units.values.toList()
      ..sort((a, b) {
        final la = order[a.level] ?? 999, lb = order[b.level] ?? 999;
        return la != lb ? la.compareTo(lb) : a.number.compareTo(b.number);
      });
  }

  @override
  Future<void> init() async {
    // Units change rarely but should appear at once when the tutor edits
    // them, so we listen to the collection.
    final first = _db.collection('units').snapshots().listen((snap) {
      _units
        ..clear()
        ..addEntries(snap.docs.map((d) {
          final u = Unit(jsonDecode(d['json'] as String) as Map<String, dynamic>);
          return MapEntry(u.id, u);
        }));
      notifyListeners();
    });
    // Wait for the first result so the home screen isn't empty.
    final snap = await _db.collection('units').get();
    for (final d in snap.docs) {
      final u = Unit(jsonDecode(d['json'] as String) as Map<String, dynamic>);
      _units[u.id] = u;
    }
    final castDoc = await _db.doc('settings/cast').get();
    if (castDoc.exists) {
      final c = jsonDecode(castDoc['json'] as String) as Map<String, dynamic>;
      c.forEach((id, v) => _cast[id] = CastMember(id, v['name'] as String, v['role']));
    }
    _subscription = first;
  }

  // Kept so the listener lives as long as the repository.
  // ignore: unused_field
  Object? _subscription;

  @override
  Future<List<Lesson>> lessonsOfUnit(String unitId, {bool includeDrafts = false}) async {
    final u = unitById(unitId);
    if (u == null) return [];
    // Students get the light cards (always readable); the tutor gets the
    // full lessons, drafts included.
    final found = await Future.wait([
      for (final id in u.lessonIds) includeDrafts ? lesson(id) : _card(id),
    ]);
    return [
      for (final l in found)
        if (l != null && (includeDrafts || l.published)) l,
    ];
  }

  Future<Lesson?> _card(String id) async {
    try {
      final d = await _db.collection('lessonCards').doc(id).get();
      if (d.exists) return Lesson(jsonDecode(d['json'] as String) as Map<String, dynamic>);
    } on FirebaseException {
      // fall through
    }
    return lesson(id); // older data without cards
  }

  @override
  Future<Lesson?> lesson(String id) async {
    try {
      final d = await _db.collection('lessons').doc(id).get();
      if (!d.exists) return null;
      return Lesson(jsonDecode(d['json'] as String) as Map<String, dynamic>);
    } on FirebaseException {
      // A student may not read draft lessons (see firestore.rules).
      return null;
    }
  }

  @override
  Future<void> saveLesson(Lesson lesson) async {
    final batch = _db.batch()
      ..set(_db.collection('lessons').doc(lesson.id), {
        'level': lesson.level,
        'unit': lesson.unit,
        'lesson': lesson.number,
        'published': lesson.published,
        'updatedAt': FieldValue.serverTimestamp(),
        'json': jsonEncode(lesson.toJson()),
      })
      ..set(_db.collection('lessonCards').doc(lesson.id), {
        'unit': lesson.unit,
        'lesson': lesson.number,
        'published': lesson.published,
        'json': jsonEncode(lessonCardJson(lesson)),
      });
    await batch.commit();
    notifyListeners();
  }

  @override
  Future<void> deleteLesson(String lessonId) async {
    final batch = _db.batch()
      ..delete(_db.collection('lessons').doc(lessonId))
      ..delete(_db.collection('lessonCards').doc(lessonId));
    await batch.commit();
    notifyListeners();
  }

  @override
  bool get canImportBundled => true;

  /// settings/app: read by the server rules (firestore.rules) to decide who
  /// may open lessons. Mirrors "features" in app_config.json.
  Future<void> writeAppSettings() => _db.doc('settings/app').set({
        'requireAccount': config.requireAccount,
        'freeTrialDays': config.freeTrialDays,
      }, SetOptions(merge: true));

  @override
  Future<int> importBundled() async {
    Future<Map<String, dynamic>> read(String path) async =>
        jsonDecode(await rootBundle.loadString('assets/content/$path')) as Map<String, dynamic>;
    final index = jsonDecode(await rootBundle.loadString('assets/content/index.json')) as Map<String, dynamic>;
    var n = 0;
    // Work in small parallel groups: ~130 documents one by one would take minutes.
    Future<void> inGroups(List<Future<bool> Function()> jobs) async {
      for (var i = 0; i < jobs.length; i += 8) {
        final done = await Future.wait(jobs.skip(i).take(8).map((j) => j()));
        n += done.where((w) => w).length;
      }
    }

    await inGroups([
      for (final path in (index['units'] as List? ?? const []))
        () async {
          final u = Unit(await read(path as String));
          if ((await _db.collection('units').doc(u.id).get()).exists) return false;
          await saveUnit(u);
          return true;
        },
    ]);
    await inGroups([
      for (final path in (index['lessons'] as List? ?? const []))
        () async {
          final l = Lesson(await read(path as String));
          if ((await _db.collection('lessons').doc(l.id).get()).exists) return false;
          await saveLesson(l);
          return true;
        },
    ]);
    final castPath = index['cast'] as String?;
    if (castPath != null && !(await _db.doc('settings/cast').get()).exists) {
      final c = await read(castPath);
      await _db.doc('settings/cast').set({'json': jsonEncode(c)});
      c.forEach((id, v) => _cast[id] = CastMember(id, v['name'] as String, v['role']));
      n++;
    }
    await writeAppSettings();
    notifyListeners();
    return n;
  }

  @override
  Future<void> saveUnit(Unit unit) async {
    await _db.collection('units').doc(unit.id).set({
      'level': unit.level,
      'unit': unit.number,
      'json': jsonEncode(unit.toJson()),
    });
    _units[unit.id] = unit;
    notifyListeners();
  }

  @override
  Future<UploadedFile> upload({
    required Uint8List bytes,
    required String fileName,
    required String folder,
    String? contentType,
  }) async {
    final safe = fileName.replaceAll(RegExp(r'[^A-Za-z0-9._-]'), '_');
    final ref = _storage.ref('$folder/${DateTime.now().millisecondsSinceEpoch}_$safe');
    await ref.putData(
      bytes,
      SettableMetadata(contentType: contentType ?? guessContentType(fileName)),
    );
    return UploadedFile(await ref.getDownloadURL(), fileName);
  }
}
