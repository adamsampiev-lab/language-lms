// The points of a grammar section in the one shape the app can show.
//
// The typing forms always make that shape. A tutor can also paste code into
// "Advanced", and code written elsewhere is often a little different: examples
// as plain lines, a table with uneven rows, the text directly in the section.
// Points that are already right come back unchanged.

import 'pair_line.dart';

List<Map<String, dynamic>> grammarPoints(Map<String, dynamic> section, String target) {
  final raw = section['points'];
  final list = switch (raw) {
    final List l => l,
    null => const [],
    final other => [other],
  };
  // No points at all: the section itself may hold the text.
  if (list.isEmpty && const ['explanation', 'text', 'content', 'examples', 'table'].any((k) => section[k] != null)) {
    return [_point({for (final e in section.entries) if (e.key != 'title') e.key: e.value}, target)];
  }
  return [for (final p in list) if (p != null) _point(p, target)];
}

/// Whether the typing form can edit the points as they are. Rows must stay the
/// same objects while the tutor types, so only other shapes are converted.
bool grammarFormReady(Map<String, dynamic> section) {
  bool rows(Object? v) => v is List && v.every((r) => r is Map<String, dynamic>);
  final points = section['points'];
  return rows(points) &&
      (points as List).every((p) {
        final examples = p['examples'], table = p['table'];
        return (examples == null || rows(examples)) && (table == null || table is List && table.every((r) => r is List));
      });
}

Map<String, dynamic> _point(Object p, String target) {
  if (p is! Map) return {'heading': <String, dynamic>{}, 'explanation': {'en': _text(p)}, 'examples': <dynamic>[]};
  final out = p is Map<String, dynamic> ? p : p.cast<String, dynamic>();
  final heading = out['heading'] ?? out['title'];
  final explanation = out['explanation'] ?? out['text'] ?? out['content'];
  final examples = out['examples'];
  final table = out['table'];
  return {
    ...out,
    if (heading != null) 'heading': _localized(heading),
    if (explanation != null) 'explanation': _localized(explanation),
    if (examples != null) 'examples': [for (final e in examples is List ? examples : [examples]) if (e != null) _example(e, target)],
    if (table != null) 'table': _table(table),
  };
}

Object _localized(Object v) => v is Map || v is String ? v : _text(v);

String _text(Object? v) => switch (v) {
      null => '',
      final List l => l.map(_text).join('\n'),
      final Map m => m.values.map(_text).join('\n'),
      _ => '$v',
    };

Map<String, dynamic> _example(Object e, String target) {
  if (e is Map) return e is Map<String, dynamic> ? e : e.cast<String, dynamic>();
  if (e is List) return {target: e.isEmpty ? '' : _text(e.first), 'en': e.skip(1).map(_text).join(' ')};
  final pair = splitPairLine('$e');
  return {target: pair?.$1 ?? '', 'en': pair?.$2 ?? ''};
}

/// Rows of equal length: a grammar table can't be drawn otherwise.
List<dynamic> _table(Object table) {
  var rows = <List<dynamic>>[];
  if (table is Map) {
    final header = table['headers'] ?? table['header'] ?? table['columns'];
    final body = table['rows'];
    rows = [if (header is List) header, if (body is List) for (final r in body) _row(r)];
  } else if (table is List && table.isNotEmpty && table.every((r) => r is Map)) {
    final keys = [for (final k in (table.first as Map).keys) k];
    rows = [keys, for (final r in table) [for (final k in keys) (r as Map)[k] ?? '']];
  } else if (table is List) {
    rows = [for (final r in table) _row(r)];
  } else {
    rows = [for (final line in '$table'.split('\n')) if (line.trim().isNotEmpty) _row(line)];
  }
  rows = [for (final r in rows) if (r.isNotEmpty) r];
  final width = rows.fold(0, (n, r) => r.length > n ? r.length : n);
  return [
    for (final r in rows)
      r.length == width && r.every((c) => c is String) ? r : [for (var i = 0; i < width; i++) i < r.length ? _text(r[i]) : ''],
  ];
}

List<dynamic> _row(Object? r) => switch (r) {
      final List l => l,
      final Map m => m.values.toList(),
      _ => [for (final c in '${r ?? ''}'.split('|')) c.trim()],
    };
