// Checks the bundled lesson files: every unit's lessons exist, every
// section type is one the app can show, and no book references slipped in.

import 'dart:convert';
import 'dart:io';

import 'package:cay_turkce/sections/section_labels.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  final root = 'assets/content';
  final index = jsonDecode(File('$root/index.json').readAsStringSync()) as Map<String, dynamic>;
  final cast = jsonDecode(File('$root/${index['cast']}').readAsStringSync()) as Map<String, dynamic>;
  Map<String, dynamic> read(String p) => jsonDecode(File('$root/$p').readAsStringSync()) as Map<String, dynamic>;

  final lessons = {for (final p in index['lessons'] as List) (read(p as String)['id'] as String): read(p)};
  final units = [for (final p in index['units'] as List) read(p as String)];

  test('every lesson of every unit exists', () {
    for (final u in units) {
      for (final id in u['lessons'] as List) {
        expect(lessons.containsKey(id), isTrue, reason: '${u['id']} lists missing lesson $id');
      }
    }
  });

  test('every lesson belongs to a unit', () {
    final inUnits = {for (final u in units) ...(u['lessons'] as List).cast<String>()};
    expect(lessons.keys.where((k) => !inUnits.contains(k)), isEmpty);
  });

  test('section types are known and speakers are in the cast', () {
    for (final l in lessons.values) {
      for (final s in l['sections'] as List) {
        expect(knownSectionTypes.contains(s['type']) || s['type'] == 'dialogue' || s['type'] == 'matching', isTrue,
            reason: '${l['id']}: unknown section ${s['type']}');
      }
      for (final m in RegExp(r'"speaker":\s*"([^"]+)"').allMatches(jsonEncode(l))) {
        expect(cast.containsKey(m.group(1)), isTrue, reason: '${l['id']}: speaker ${m.group(1)} not in cast');
      }
    }
  });

  test('no textbook references or PC paths in the bundled content', () {
    final all = Directory(root).listSync(recursive: true).whereType<File>().where((f) => f.path.endsWith('.json'));
    for (final f in all) {
      final t = f.readAsStringSync();
      expect(RegExp(r'Yedi\s*İklim|YEDİ|bookPage|01_Input|sayfa_|internal(Source|Ref)', caseSensitive: false).hasMatch(t), isFalse,
          reason: f.path);
    }
  });
}
