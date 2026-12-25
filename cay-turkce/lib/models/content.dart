// Content models: units, lessons and sections.
//
// Lessons are stored as JSON (bundled files in demo mode, Firestore documents
// in production). Sections keep their raw JSON map so new section types can
// be added in the content without changing these classes; the widgets in
// `lib/sections/` know how to show each type.

/// A section inside a lesson ("vocabulary", "reading", "quiz", ...).
class Section {
  final Map<String, dynamic> data;
  Section(this.data);

  String get type => (data['type'] ?? 'unknown') as String;
  dynamic get title => data['title'];

  /// "liveAndSelfStudy" (default), "liveOnly" or "selfStudyOnly".
  String get visibility => (data['visibility'] ?? 'liveAndSelfStudy') as String;

  /// Whether the section is in the list in this mode. Homework always is:
  /// tutors give it as a task.
  bool visibleIn({required bool live}) => switch (visibility) {
        _ when type == 'homework' => true,
        'liveOnly' => live,
        'selfStudyOnly' => !live,
        _ => true,
      };

  List<dynamic> list(String key) => (data[key] as List?) ?? const [];

  Map<String, dynamic> toJson() => data;
}

/// A file the tutor attached to a lesson (PDF or Word), shown read-only.
class Handout {
  final String title;
  final String url;
  final String fileName;

  Handout({required this.title, required this.url, required this.fileName});

  bool get isPdf => fileName.toLowerCase().endsWith('.pdf');
  bool get isWord =>
      fileName.toLowerCase().endsWith('.docx') ||
      fileName.toLowerCase().endsWith('.doc');

  factory Handout.fromJson(Map<String, dynamic> j) => Handout(
        title: (j['title'] ?? j['fileName'] ?? '') as String,
        url: (j['url'] ?? '') as String,
        fileName: (j['fileName'] ?? '') as String,
      );

  Map<String, dynamic> toJson() =>
      {'title': title, 'url': url, 'fileName': fileName};
}

class Lesson {
  final Map<String, dynamic> data;
  Lesson(this.data);

  String get id => data['id'] as String;
  String get level => (data['level'] ?? '') as String;
  int get unit => (data['unit'] ?? 0) as int;
  int get number => (data['lesson'] ?? 0) as int;
  dynamic get title => data['title'];
  List<String> get grammarFocus =>
      List<String>.from(data['grammarFocus'] ?? const []);
  int? get minutes => data['estimatedMinutes'] as int?;

  /// Draft lessons are visible only in the Tutor area.
  bool get published => (data['published'] ?? true) as bool;

  List<Section> get sections => [
        for (final s in (data['sections'] as List? ?? const []))
          Section(Map<String, dynamic>.from(s as Map)),
      ];

  List<Handout> get handouts => [
        for (final h in (data['handouts'] as List? ?? const []))
          Handout.fromJson(Map<String, dynamic>.from(h as Map)),
      ];

  /// All words from the lesson's vocabulary sections (for "Memorize words").
  List<Map<String, dynamic>> get words => [
        for (final s in sections)
          if (s.type == 'vocabulary')
            for (final w in s.list('items')) Map<String, dynamic>.from(w as Map),
      ];

  /// Ids of everyone who speaks in the lesson. Lesson cards carry the list
  /// as "cast", because they have no content; null means it is not known.
  Set<String>? get speakers {
    if (data['cast'] case final List known) return {...known.cast<String>()};
    final found = <String>{};
    void look(dynamic v) {
      if (v is Map) {
        if (v['speaker'] case final String who) found.add(who);
        v.values.forEach(look);
      } else if (v is List) {
        v.forEach(look);
      }
    }

    look(data['sections']);
    return found.isEmpty ? null : found;
  }

  Map<String, dynamic> toJson() => data;

  /// Deep copy, so the editor can change a lesson without touching the
  /// version the student screens are showing.
  Lesson copy() => Lesson(_deepCopy(data) as Map<String, dynamic>);
}

class Unit {
  final Map<String, dynamic> data;
  Unit(this.data);

  String get id => data['id'] as String;
  String get level => (data['level'] ?? '') as String;
  int get number => (data['unit'] ?? 0) as int;
  dynamic get title => data['title'];
  dynamic get summary => data['summary'];
  List<dynamic> get canDo => (data['canDo'] as List?) ?? const [];
  List<String> get lessonIds => List<String>.from(data['lessons'] ?? const []);

  Map<String, dynamic> toJson() => data;
}

/// A recurring character in dialogues (optional per app).
class CastMember {
  final String id;
  final String name;
  final dynamic role;
  CastMember(this.id, this.name, this.role);
}

dynamic _deepCopy(dynamic v) {
  if (v is Map) {
    return <String, dynamic>{
      for (final e in v.entries) e.key as String: _deepCopy(e.value)
    };
  }
  if (v is List) return [for (final x in v) _deepCopy(x)];
  return v;
}

dynamic deepCopyJson(dynamic v) => _deepCopy(v);
