// Brings new versions of our starter lessons into lessons that are already
// in the database, without touching what the tutor changed.
//
// assets/content/shipped.json (made by tool/make_shipped.py) holds a short
// hash of every version of every section we ever shipped. A saved section
// with a known hash was never edited, so the new version may replace it (or
// drop it, if the new lesson has none). Anything else is the tutor's work and
// stays where it was.

import 'dart:convert';

import 'package:crypto/crypto.dart';

/// Lessons from this revision on have our own recordings. Listening sections
/// from before it belong to the old recordings and go, edited or not.
const ownVoiceRevision = 10;

Object? _sorted(Object? v) => switch (v) {
      final Map m => {for (final k in m.keys.map((k) => '$k').toList()..sort()) k: _sorted(m[k])},
      final List l => [for (final x in l) _sorted(x)],
      _ => v,
    };

String contentHash(Object? v) {
  final x = v is Map ? ({...v}..remove('starterRevision')) : v;
  return sha1.convert(utf8.encode(jsonEncode(_sorted(x)))).toString().substring(0, 8);
}

String _title(Map s) => '${s['type']}|${(s['title'] as Map?)?['en'] ?? ''}';

bool _oldListening(Map s) =>
    (s['type'] == 'listening' && (s['items'] as List? ?? const []).any((i) => i is Map && '${i['audioFile'] ?? ''}'.isNotEmpty)) ||
    (const {'quiz', 'matching'}.contains(s['type']) && _title(s).split('|').last.startsWith('Listening'));

/// The sections the lesson should have now.
List<dynamic> mergeSections(List saved, List bundled, Set<String> shipped, {required int savedRevision}) {
  final kept = <int>[
    for (final (i, s) in saved.indexed)
      if (!shipped.contains(contentHash(s)) && !(savedRevision < ownVoiceRevision && _oldListening(s as Map))) i,
  ];
  final out = [...bundled];
  final where = <int, Object?>{}; // saved index -> the section now in its place
  for (final i in kept) {
    final s = saved[i] as Map;
    // The tutor's version of one of our sections takes that section's place.
    final at = out.indexWhere((b) => _title(b as Map) == _title(s) && !where.containsValue(b));
    if (at >= 0) {
      out[at] = s;
    } else {
      // A section of their own: after the section it followed before.
      var insertAt = 0;
      for (var j = i - 1; j >= 0; j--) {
        final before = out.indexWhere((b) => identical(b, where[j]) || _title(b as Map) == _title(saved[j] as Map));
        if (before >= 0) {
          insertAt = before + 1;
          break;
        }
      }
      out.insert(insertAt, s);
    }
    where[i] = s;
  }
  return out;
}
