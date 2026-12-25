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

import 'dart:async';
import 'dart:convert';
import 'dart:typed_data';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_storage/firebase_storage.dart';
import 'package:flutter/foundation.dart' show debugPrint;
import 'package:flutter/services.dart' show rootBundle;

import '../config/app_config.dart';
import '../models/content.dart';
import '../utils/online.dart';
import 'content_repository.dart';
import 'starter_merge.dart';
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

  bool _ready = false;
  late final Future<void> _castLoaded;
  @override
  bool get ready => _ready;

  @override
  Future<void> init() async {
    _castLoaded = _loadCast();
    _watchUnits();
  }

  // Units change rarely but should appear at once when the tutor edits them,
  // so we listen to the collection. The first snapshot doubles as the initial
  // load (one request, not a listener plus a second read).
  void _watchUnits() {
    _subscription = _db.collection('units').snapshots().listen((snap) async {
      // Without a connection Firestore first answers "nothing" from its empty
      // memory; the real answer follows.
      if (snap.docs.isEmpty && snap.metadata.isFromCache) return;
      _units
        ..clear()
        ..addEntries(snap.docs.map((d) {
          final u = Unit(jsonDecode(d['json'] as String) as Map<String, dynamic>);
          return MapEntry(u.id, u);
        }));
      await _castLoaded;
      _ready = true;
      notifyListeners();
    }, onError: (Object e) {
      // An error ends the subscription.
      debugPrint('units: $e');
      Timer(const Duration(seconds: 5), _watchUnits);
    });
  }

  // Names for the dialogues.
  Future<void> _loadCast() async {
    try {
      final d = await _db.doc('settings/cast').get().timeout(const Duration(seconds: 10));
      if (!d.exists) return;
      final c = jsonDecode(d['json'] as String) as Map<String, dynamic>;
      c.forEach((id, v) => _cast[id] = CastMember(id, v['name'] as String, v['role']));
    } catch (_) {
      // Dialogues show the speakers' ids until the next visit.
    }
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

  // Lesson cards (titles for lists) are small and rarely change: keep them
  // for a few minutes so going back to a unit does not read them again.
  final Map<String, (DateTime, Lesson?)> _cardCache = {};

  @override
  void notifyListeners() {
    _cardCache.clear(); // any content change (save, delete, import) drops the cache
    super.notifyListeners();
  }

  Future<Lesson?> _card(String id) async {
    final hit = _cardCache[id];
    if (hit != null && DateTime.now().difference(hit.$1) < const Duration(minutes: 10)) return hit.$2;
    Lesson? found;
    try {
      final d = await _db.collection('lessonCards').doc(id).get();
      if (d.exists) found = Lesson(jsonDecode(d['json'] as String) as Map<String, dynamic>);
    } on FirebaseException {
      // fall through
    }
    found ??= await lesson(id); // older data without cards
    _cardCache[id] = (DateTime.now(), found);
    return found;
  }

  @override
  Future<Lesson?> lesson(String id) async {
    if (!isOnline) throw const ContentOffline();
    try {
      final d = await _db.collection('lessons').doc(id).get().timeout(const Duration(seconds: 20));
      if (!d.exists) return null;
      return Lesson(jsonDecode(d['json'] as String) as Map<String, dynamic>);
    } on FirebaseException catch (e) {
      // A student may not read draft lessons (see firestore.rules).
      if (e.code == 'permission-denied') return null;
      throw const ContentOffline();
    } on TimeoutException {
      throw const ContentOffline();
    }
  }

  // ----- Grammar index -----
  // One document per level, lessons/_grammar_<level>, holding the grammar
  // sections of every lesson of that level (see grammarIndexLesson). The
  // Grammar tab reads 1 document per level instead of every lesson.
  // It lives in "lessons" with published: true, so the existing rules
  // (students with access, tutors) apply without changes. The Tutor area
  // keeps it up to date on every save and delete. Drafts are left out.
  DocumentReference<Map<String, dynamic>> _grammarDoc(String level) => _db.collection('lessons').doc('_grammar_$level');

  @override
  Future<List<Lesson>?> grammarLessons(String level) async {
    try {
      final d = await _grammarDoc(level).get();
      if (!d.exists) return null;
      return [for (final m in jsonDecode(d['json'] as String) as List) Lesson(Map<String, dynamic>.from(m as Map))];
    } on FirebaseException {
      return null;
    }
  }

  bool _batchImport = false;

  Future<void> _updateGrammarIndex(String level, {Lesson? put, String? removeId}) async {
    if (_batchImport) return;
    try {
      final old = await grammarLessons(level) ?? const <Lesson>[];
      final id = put?.id ?? removeId;
      await _writeGrammarIndex(level, [
        for (final l in old)
          if (l.id != id) grammarIndexLesson(l),
        if (put != null && put.published) grammarIndexLesson(put),
      ]);
    } on FirebaseException {
      // The index is only a speed-up; the Grammar tab falls back to lessons.
    }
  }

  Future<void> _writeGrammarIndex(String level, List<Map<String, dynamic>> list) => _grammarDoc(level).set({
        'level': level,
        'published': true,
        'updatedAt': FieldValue.serverTimestamp(),
        'json': jsonEncode(list),
      });

  /// Rebuilds every level's grammar index from the lessons (Tutor area).
  Future<void> rebuildGrammarIndex() async {
    final byLevel = <String, List<Map<String, dynamic>>>{};
    for (final u in units) {
      for (final id in u.lessonIds) {
        final l = await lesson(id);
        if (l != null && l.published) (byLevel[l.level] ??= []).add(grammarIndexLesson(l));
      }
    }
    for (final e in byLevel.entries) {
      await _writeGrammarIndex(e.key, e.value);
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
    await _updateGrammarIndex(lesson.level, put: lesson);
    notifyListeners();
  }

  @override
  Future<void> deleteLesson(String lessonId) async {
    final old = await lesson(lessonId);
    final batch = _db.batch()
      ..delete(_db.collection('lessons').doc(lessonId))
      ..delete(_db.collection('lessonCards').doc(lessonId));
    await batch.commit();
    if (old != null) await _updateGrammarIndex(old.level, removeId: lessonId);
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
    final shipped = await read('shipped.json');
    var n = 0;
    // Saves below skip the grammar index; it is rebuilt once at the end.
    _batchImport = true;
    // Units already there keep their content, but get any new starter
    // lessons (e.g. the alphabet lesson at the start of A1 Unit 1) in the
    // bundled order; they are merged in after the lessons below.
    final unitsToMerge = <Unit>[];
    for (final path in (index['units'] as List? ?? const [])) {
      final u = Unit(await read(path as String));
      if ((await _db.collection('units').doc(u.id).get()).exists) {
        unitsToMerge.add(u);
        continue;
      }
      await saveUnit(u);
      n++;
    }
    for (final path in (index['lessons'] as List? ?? const [])) {
      final l = Lesson(await read(path as String));
      final existing = await lesson(l.id);
      if (existing == null) {
        await saveLesson(l);
        n++;
        continue;
      }
      // Lesson already there (maybe edited by the tutor): keep it, but add any
      // new starter "Additional materials" PDFs it doesn't have yet.
      final have = {for (final h in existing.data['handouts'] as List? ?? const []) (h as Map)['url']};
      final missing = [
        for (final h in l.data['handouts'] as List? ?? const [])
          if ((h as Map)['starter'] == true && !have.contains(h['url'])) h,
      ];
      // Also add starter grammar practice to grammar sections that have none.
      final updated = existing.copy();
      var practiceAdded = false;
      final newGrammar = [for (final s in l.data['sections'] as List? ?? const []) if ((s as Map)['type'] == 'grammar') s];
      var g = 0;
      for (final s in updated.data['sections'] as List? ?? const []) {
        if ((s as Map)['type'] != 'grammar') continue;
        if (g < newGrammar.length && (s['practice'] as List? ?? const []).isEmpty && newGrammar[g]['practice'] != null) {
          s['practice'] = newGrammar[g]['practice'];
          practiceAdded = true;
        }
        g++;
      }
      // A bundled lesson with a higher "starterRevision" than the saved one
      // brings its new texts over; sections the tutor edited stay.
      final newRev = (l.data['starterRevision'] as int?) ?? 1;
      final oldRev = (updated.data['starterRevision'] as int?) ?? 1;
      var revised = false;
      if (newRev > oldRev) {
        final known = shipped['lessons']?[l.id] as Map? ?? const {};
        updated.data['sections'] = mergeSections(
          updated.data['sections'] as List? ?? const [],
          l.data['sections'] as List? ?? const [],
          {...(known['s'] as List? ?? const []).cast<String>()},
          savedRevision: oldRev,
        );
        if ((known['t'] as List? ?? const []).contains(contentHash(updated.data['title']))) {
          updated.data['title'] = l.data['title'];
        }
        updated.data['starterRevision'] = newRev;
        revised = true;
      }
      if (missing.isEmpty && !practiceAdded && !revised) continue;
      updated.data['handouts'] = [...missing, ...(existing.data['handouts'] as List? ?? const [])];
      await saveLesson(updated);
      n++;
    }
    final castPath = index['cast'] as String?;
    if (castPath != null) {
      // New people are added; names the tutor changed stay.
      final ours = await read(castPath);
      final saved = (await _db.doc('settings/cast').get()).data();
      final cast = saved == null ? <String, dynamic>{} : jsonDecode(saved['json'] as String) as Map<String, dynamic>;
      final added = [for (final id in ours.keys) if (!cast.containsKey(id)) id];
      if (added.isNotEmpty) {
        for (final id in added) {
          cast[id] = ours[id];
          _cast[id] = CastMember(id, ours[id]['name'] as String, ours[id]['role']);
        }
        await _db.doc('settings/cast').set({'json': jsonEncode(cast)});
        n++;
      }
    }
    for (final bundled in unitsToMerge) {
      final existing = unitById(bundled.id);
      if (existing == null) continue;
      final have = existing.lessonIds;
      final newTitle = ((shipped['units'] as Map)[bundled.id] as List? ?? const []).contains(contentHash(existing.data['title'])) &&
          contentHash(existing.data['title']) != contentHash(bundled.data['title']);
      if (newTitle) {
        await saveUnit(Unit(Map<String, dynamic>.from(existing.data)..['title'] = bundled.data['title']));
        n++;
      }
      if (bundled.lessonIds.every(have.contains)) continue;
      // Bundled order first, then lessons the tutor added.
      final order = [...bundled.lessonIds, ...have.where((id) => !bundled.lessonIds.contains(id))];
      final updated = Unit(Map<String, dynamic>.from(unitById(bundled.id)!.data)..['lessons'] = order);
      await saveUnit(updated);
      n++;
      // Number the lessons 1, 2, 3 … in their new order.
      for (var i = 0; i < order.length; i++) {
        final l = await lesson(order[i]);
        if (l == null || l.number == i + 1) continue;
        final c = l.copy()..data['lesson'] = i + 1;
        await saveLesson(c);
      }
    }
    _batchImport = false;
    await rebuildGrammarIndex();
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
