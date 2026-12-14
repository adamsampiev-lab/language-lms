// The content repository: one interface, two implementations.
//
// * LocalContentRepository  – reads the JSON files bundled in assets/content
//   and keeps tutor edits in the browser/phone storage. Needs no server, so
//   the whole app (Tutor area included) can be tried before Firebase is set up.
// * FirestoreContentRepository – the real backend: Firestore for lessons,
//   Firebase Storage for uploaded audio, pictures and handouts.
//
// Screens only talk to this interface, so switching backend is a one-line
// change in assets/config/app_config.json ("backend": "local" | "firebase").


import 'package:flutter/foundation.dart';

import '../models/content.dart';

/// Result of an upload: a URL the app can play/show/open later.
class UploadedFile {
  final String url;
  final String fileName;
  UploadedFile(this.url, this.fileName);
}

abstract class ContentRepository extends ChangeNotifier {
  int _revision = 0;

  /// Goes up with every change notification; screens use it to know when a
  /// cached load is stale.
  int get revision => _revision;

  @override
  void notifyListeners() {
    _revision++;
    super.notifyListeners();
  }

  /// Loads everything needed for the first screen.
  Future<void> init();

  /// All units, sorted by level order then unit number.
  List<Unit> get units;

  /// Cast of recurring characters (may be empty).
  Map<String, CastMember> get cast;

  /// Lessons of a unit, in the unit's order. Drafts are left out unless
  /// [includeDrafts] is true (Tutor area).
  Future<List<Lesson>> lessonsOfUnit(String unitId, {bool includeDrafts = false});

  Future<Lesson?> lesson(String id);

  /// Grammar sections of all lessons of a level in one read (see
  /// grammarIndexLesson). Null means "not available": the Grammar tab then
  /// loads the lessons one by one.
  Future<List<Lesson>?> grammarLessons(String level) async => null;

  Unit? unitById(String id) {
    for (final u in units) {
      if (u.id == id) return u;
    }
    return null;
  }

  List<Unit> unitsOfLevel(String levelId) =>
      units.where((u) => u.level == levelId).toList()
        ..sort((a, b) => a.number.compareTo(b.number));

  // ----- Tutor area (writes) -----

  Future<void> saveLesson(Lesson lesson);
  Future<void> deleteLesson(String lessonId);
  Future<void> saveUnit(Unit unit);

  /// Stores a file (audio, picture, PDF, Word) and returns its URL.
  /// [folder] groups files, e.g. "media/a1-u01-l01".
  Future<UploadedFile> upload({
    required Uint8List bytes,
    required String fileName,
    required String folder,
    String? contentType,
  });

  /// Copies the lessons bundled with the app (assets/content) into the
  /// database, skipping anything already there. Returns how many items were
  /// written. Only meaningful for a database backend; the demo already
  /// reads the bundled files.
  Future<int> importBundled() async => 0;

  /// True when the backend is a real database that can be empty.
  bool get canImportBundled => false;
}

/// A lesson without its content: what lists and cards need (title, number,
/// minutes, how many sections). Firebase keeps these in lessonCards/{id},
/// readable by everyone, while the full lesson needs access.
Map<String, dynamic> lessonCardJson(Lesson lesson) {
  final d = Map<String, dynamic>.from(lesson.toJson())
    ..remove('handouts')
    ..remove('words');
  d['sections'] = [
    for (final s in lesson.sections)
      {'type': s.data['type'], 'title': s.data['title'], 'visibility': s.data['visibility']},
  ];
  return d;
}

/// A lesson cut down to what the Grammar tab and practice need: its details
/// and its grammar sections. Other sections keep only type and visibility,
/// so section numbers stay the same.
Map<String, dynamic> grammarIndexLesson(Lesson l) {
  final m = Map<String, dynamic>.from(l.toJson())..remove('handouts');
  m['sections'] = [
    for (final s in l.sections)
      s.type == 'grammar' ? s.toJson() : {'type': s.type, if (s.data['visibility'] != null) 'visibility': s.data['visibility']},
  ];
  return m;
}
