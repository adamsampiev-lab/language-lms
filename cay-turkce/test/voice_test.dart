// Recordings are found by a key made from the text (lib/data/voice.dart), and
// tool/tts makes the same keys: every text on the voice list must be found.
import 'dart:convert';
import 'dart:io';

import 'package:cay_turkce/data/starter_merge.dart';
import 'package:cay_turkce/data/voice.dart';
import 'package:flutter_test/flutter_test.dart';

Map<String, dynamic> _json(String path) => jsonDecode(File(path).readAsStringSync()) as Map<String, dynamic>;

void main() {
  final lessons = [
    for (final p in _json('assets/content/index.json')['lessons'] as List) _json('assets/content/$p'),
  ];
  final list = {for (final x in jsonDecode(File('tool/tts/all.json').readAsStringSync()) as List) (x as Map)['key'] as String};

  test('every Turkish text of the lessons is on the voice list', () {
    final missing = <String>[];
    void need(String lesson, String key, String text) {
      if (!list.contains(key)) missing.add('$lesson: $text');
    }

    for (final l in lessons) {
      final id = l['id'] as String;
      for (final s in (l['sections'] as List).cast<Map>()) {
        final items = s['items'] as List? ?? const [];
        switch (s['type']) {
          case 'vocabulary':
            for (final w in items) {
              need(id, clipKey('narrator', spokenWord(w['tr'] as String)), w['tr'] as String);
            }
          case 'numbers':
            for (final n in items) {
              need(id, clipKey('narrator', n[1] as String), n[1] as String);
            }
          case 'roleplayDialogue':
            for (final ln in s['lines'] as List) {
              if (!silentSpeakers.contains(ln['speaker'])) need(id, clipKey(ln['speaker'] as String, ln['tr'] as String), ln['tr'] as String);
            }
          case 'reading':
            need(id, clipKey('narrator', s['text'] as String), s['text'] as String);
          case 'listening':
            for (final t in items) {
              need(id, (t['audioFile'] as String).split('/').last.replaceAll('.mp3', ''), t['audioFile'] as String);
            }
          case 'quiz' || 'practice':
            for (final q in items) {
              if (q is Map && q['kind'] == 'dictation') need(id, clipKey('narrator', q['answer'] as String), q['answer'] as String);
            }
        }
      }
    }
    expect(missing, isEmpty, reason: 'run tool/tts/make_list.py all');
  });

  group('new starter content in a saved lesson', () {
    final shipped = _json('assets/content/shipped.json')['lessons'] as Map;
    final l = lessons.firstWhere((x) => x['id'] == 'b1-u02-l02');
    final now = l['sections'] as List;
    final known = {...(shipped['b1-u02-l02']['s'] as List).cast<String>()};
    List copy() => jsonDecode(jsonEncode(now)) as List;

    test('the hash list is up to date', () {
      for (final x in lessons) {
        final s = {...(shipped[x['id']]['s'] as List).cast<String>()};
        for (final sec in x['sections'] as List) {
          expect(s, contains(contentHash(sec)), reason: '${x['id']}: run tool/make_shipped.py');
        }
      }
    });

    test('edited sections and sections of the tutor stay in place', () {
      final saved = copy();
      (saved[1] as Map)['items'] = [
        {'tr': 'iş', 'en': 'job'},
      ];
      saved.insert(4, {'type': 'video', 'title': {'en': 'My video'}});
      final out = mergeSections(saved, now, known, savedRevision: 2);
      expect(jsonEncode(out), jsonEncode(saved));
    });

    test('old listening goes even with an uploaded recording, new listening stays', () {
      final at = now.indexWhere((s) => s['type'] == 'listening');
      final saved = copy();
      saved[at] = {
        'type': 'listening',
        'title': {'en': 'Listen'},
        'items': [
          {'audioFile': 'media/old.mp3', 'audioUrl': 'https://x/old.mp3'},
        ],
      };
      expect(jsonEncode(mergeSections(saved, now, known, savedRevision: 2)), jsonEncode(now));
      expect(mergeSections(saved, now, known, savedRevision: ownVoiceRevision)[at], saved[at]);
    });
  });
}
