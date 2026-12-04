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
}
