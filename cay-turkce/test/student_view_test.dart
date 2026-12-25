import 'dart:convert';
import 'dart:io';

import 'package:cay_turkce/data/content_repository.dart';
import 'package:cay_turkce/data/tutoring_service.dart';
import 'package:cay_turkce/models/content.dart';
import 'package:flutter_test/flutter_test.dart';

Map<String, dynamic> _read(String path) => jsonDecode(File('assets/content/$path').readAsStringSync()) as Map<String, dynamic>;

void main() {
  test('homework is in the list in both modes', () {
    for (final v in [null, 'liveOnly', 'selfStudyOnly']) {
      final s = Section({'type': 'homework', 'visibility': ?v});
      expect(s.visibleIn(live: true) && s.visibleIn(live: false), isTrue);
    }
    expect(Section({'type': 'quiz', 'visibility': 'liveOnly'}).visibleIn(live: false), isFalse);
    expect(Section({'type': 'quiz', 'visibility': 'selfStudyOnly'}).visibleIn(live: true), isFalse);
    expect(Section({'type': 'quiz'}).visibleIn(live: false), isTrue);
  });

  test('an old note is never lost or doubled', () {
    expect(TutoringService.joinNotes('', 'old'), 'old');
    expect(TutoringService.joinNotes('new', ''), 'new');
    expect(TutoringService.joinNotes('new', 'old'), 'new\n\nold');
    expect(TutoringService.joinNotes('new\n\nold', 'old'), 'new\n\nold');
  });

  test('cast-by-lesson.json is up to date (python3 tool/make_cast.py)', () {
    final cast = _read('cast-by-lesson.json');
    final lessons = [for (final p in _read('index.json')['lessons'] as List) Lesson(_read('$p'))];
    expect(cast.keys, [for (final l in lessons) l.id]);
    for (final l in lessons) {
      expect({...cast[l.id] as List}, l.speakers ?? <String>{}, reason: l.id);
      // The card of a saved lesson knows the same people without the content.
      expect(Lesson(lessonCardJson(l)).speakers, l.speakers ?? <String>{});
    }
  });
}
