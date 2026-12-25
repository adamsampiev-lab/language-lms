// Grammar sections pasted as code come in many shapes; all must be shown.

import 'dart:convert';
import 'dart:io';

import 'package:cay_turkce/utils/grammar_points.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('sections we ship stay exactly as they are', () {
    var n = 0;
    for (final f in Directory('assets/content').listSync(recursive: true).whereType<File>()) {
      if (!f.path.contains('lesson-')) continue;
      for (final s in jsonDecode(f.readAsStringSync())['sections'] as List) {
        if (s['type'] != 'grammar') continue;
        expect(jsonEncode(grammarPoints(s as Map<String, dynamic>, 'tr')), jsonEncode(s['points']), reason: f.path);
        expect(grammarFormReady(s), isTrue, reason: f.path);
        n++;
      }
    }
    expect(n, greaterThan(90));
  });

  List<Map<String, dynamic>> points(Object? p) => grammarPoints({'type': 'grammar', 'points': p}, 'tr');

  test('examples as plain lines', () {
    expect(points([{'heading': 'Geniş zaman', 'examples': ['Ben gelirim. = I come.', 'Sen gelirsin.']}]).single['examples'], [
      {'tr': 'Ben gelirim.', 'en': 'I come.'},
      {'tr': 'Sen gelirsin.', 'en': ''},
    ]);
  });

  test('uneven tables, tables of maps and of lines', () {
    expect(points([{'table': [['a', 'b', 'c'], ['d', 1], []]}]).single['table'], [['a', 'b', 'c'], ['d', '1', '']]);
    expect(points([{'table': [{'x': 'a', 'y': 'b'}]}]).single['table'], [['x', 'y'], ['a', 'b']]);
    expect(points([{'table': {'headers': ['x', 'y'], 'rows': [['a', 'b']]}}]).single['table'], [['x', 'y'], ['a', 'b']]);
    expect(points([{'table': ['x | y', 'a | b']}]).single['table'], [['x', 'y'], ['a', 'b']]);
  });

  test('points as plain text, one point, text in the section itself', () {
    expect(points(['Verb at the end']).single['explanation'], {'en': 'Verb at the end'});
    expect(points({'heading': 'One'}).single['heading'], 'One');
    expect(grammarPoints({'type': 'grammar', 'title': 'T', 'content': ['a', 'b']}, 'tr').single['explanation'], 'a\nb');
    expect(points(null), isEmpty);
  });

  test('the form converts only what it cannot edit', () {
    Map<String, dynamic> section(Object? p) => {'type': 'grammar', 'points': p};
    expect(grammarFormReady(section([{'examples': [<String, dynamic>{}], 'table': [['a', 'b'], ['c']]}])), isTrue);
    for (final p in [null, 'text', ['text'], [{'examples': ['a = b']}], [{'table': ['a | b']}]]) {
      final s = section(p);
      expect(grammarFormReady(s), isFalse, reason: '$p');
      expect(grammarFormReady({...s, 'points': grammarPoints(s, 'tr')}), isTrue, reason: '$p');
    }
  });
}
