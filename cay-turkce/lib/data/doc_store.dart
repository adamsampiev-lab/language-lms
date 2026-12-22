// A very small "documents in collections" layer.
//
// Live classes, groups, invitations and homework only need a handful of
// database operations, so they are written once against this class and work
// with two storages:
//   FirebaseDocStore – Firestore
//   DemoDocStore     – the browser's local storage (demo mode). It is read
//                      again every few hundred milliseconds, so two tabs of
//                      the same browser see each other's changes.
//
// Dates come back as DateTime from both. Use [DocStore.now] to write "now"
// (the server's clock in Firestore).

import 'dart:async';
import 'dart:convert';
import 'dart:math';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../config/app_config.dart';

typedef Doc = Map<String, dynamic>;

/// A document with its id.
class DocRow {
  final String id;
  final Doc data;
  const DocRow(this.id, this.data);
}

class _Now {
  const _Now();
}

class _Remove {
  const _Remove();
}

abstract class DocStore {
  /// Write this value to store the current time.
  static const Object now = _Now();

  /// Write this value to delete one field.
  static const Object remove = _Remove();

  Future<Doc?> get(String path);
  Future<void> set(String path, Doc data);

  /// Changes some fields of a document that exists.
  Future<void> update(String path, Doc data);
  Future<void> delete(String path);
  Stream<Doc?> watch(String path);

  /// Documents of a collection whose fields equal the [where] values.
  Stream<List<DocRow>> watchWhere(String collection, Map<String, Object?> where);
  Future<List<DocRow>> findWhere(String collection, Map<String, Object?> where);

  /// A new random document id.
  String newId() {
    const chars = 'abcdefghijkmnpqrstuvwxyz23456789';
    final r = Random.secure();
    return List.generate(20, (_) => chars[r.nextInt(chars.length)]).join();
  }

  /// Demo only: open a second tab with "?tab=2" in the address and it keeps
  /// its own sign-in, so one browser can be the tutor and the student.
  static final String demoTab = Uri.base.queryParameters['tab'] ?? '';

  static DocStore create(AppConfig config) => config.usesFirebase ? FirebaseDocStore() : DemoDocStore();
}

// =====================================================================
// Firestore
// =====================================================================
class FirebaseDocStore extends DocStore {
  final _db = FirebaseFirestore.instance;

  static Object? _in(Object? v) => switch (v) {
        _Now() => FieldValue.serverTimestamp(),
        _Remove() => FieldValue.delete(),
        final DateTime d => Timestamp.fromDate(d),
        final Map m => m.map((k, x) => MapEntry('$k', _in(x))),
        final List l => [for (final x in l) _in(x)],
        _ => v,
      };

  static Object? _out(Object? v) => switch (v) {
        final Timestamp t => t.toDate(),
        final Map m => m.map((k, x) => MapEntry('$k', _out(x))),
        final List l => [for (final x in l) _out(x)],
        _ => v,
      };

  static Doc _doc(Map<String, dynamic> m) => Map<String, dynamic>.from(_out(m)! as Map);
  static Map<String, dynamic> _enc(Doc m) => Map<String, dynamic>.from(_in(m)! as Map);

  Query<Map<String, dynamic>> _query(String collection, Map<String, Object?> where) {
    Query<Map<String, dynamic>> q = _db.collection(collection);
    for (final e in where.entries) {
      q = q.where(e.key, isEqualTo: e.value);
    }
    return q;
  }

  static List<DocRow> _rows(QuerySnapshot<Map<String, dynamic>> s) => [for (final d in s.docs) DocRow(d.id, _doc(d.data()))];

  @override
  Future<Doc?> get(String path) async {
    final d = await _db.doc(path).get();
    return d.exists ? _doc(d.data()!) : null;
  }

  @override
  Future<void> set(String path, Doc data) => _db.doc(path).set(_enc(data));
  @override
  Future<void> update(String path, Doc data) => _db.doc(path).update(_enc(data));
  @override
  Future<void> delete(String path) => _db.doc(path).delete();
  @override
  Stream<Doc?> watch(String path) => _db.doc(path).snapshots().map((d) => d.exists ? _doc(d.data()!) : null);
  @override
  Stream<List<DocRow>> watchWhere(String collection, Map<String, Object?> where) =>
      _query(collection, where).snapshots().map(_rows);
  @override
  Future<List<DocRow>> findWhere(String collection, Map<String, Object?> where) async =>
      _rows(await _query(collection, where).get());
}

// =====================================================================
// Demo: local storage, one entry per document
// =====================================================================
class DemoDocStore extends DocStore {
  static const _prefix = 'demo_db/';
  static const _every = Duration(milliseconds: 350);
  final _prefs = SharedPreferencesAsync();

  static Object? _toJson(Object? v) => switch (v) {
        _Now() => {r'$t': DateTime.now().millisecondsSinceEpoch},
        final DateTime d => {r'$t': d.millisecondsSinceEpoch},
        final Map m => m.map((k, x) => MapEntry('$k', _toJson(x))),
        final List l => [for (final x in l) _toJson(x)],
        _ => v,
      };

  static Object? _fromJson(Object? v) => switch (v) {
        final Map m when m.length == 1 && m[r'$t'] is int => DateTime.fromMillisecondsSinceEpoch(m[r'$t'] as int),
        final Map m => <String, dynamic>{for (final e in m.entries) '${e.key}': _fromJson(e.value)},
        final List l => [for (final x in l) _fromJson(x)],
        _ => v,
      };

  static Doc _decode(String raw) => _fromJson(jsonDecode(raw))! as Doc;

  Future<String?> _raw(String path) => _prefs.getString('$_prefix$path');

  @override
  Future<Doc?> get(String path) async {
    final raw = await _raw(path);
    return raw == null ? null : _decode(raw);
  }

  @override
  Future<void> set(String path, Doc data) => _prefs.setString('$_prefix$path', jsonEncode(_toJson(data)));

  Future<void> _queue = Future.value();

  /// One update at a time, so quick changes don't overwrite each other.
  @override
  Future<void> update(String path, Doc data) {
    final next = _queue.then((_) => _update(path, data));
    _queue = next.catchError((_) {});
    return next;
  }

  Future<void> _update(String path, Doc data) async {
    final d = await get(path);
    if (d == null) throw StateError('No document $path');
    for (final e in data.entries) {
      e.value is _Remove ? d.remove(e.key) : d[e.key] = e.value;
    }
    await set(path, d);
  }

  @override
  Future<void> delete(String path) => _prefs.remove('$_prefix$path');

  /// Runs [read] at once and then again and again; emits when it changed.
  Stream<T> _poll<T>(Future<(String, T)> Function() read) {
    late final StreamController<T> out;
    Timer? timer;
    String? last;
    Future<void> tick() async {
      final (key, value) = await read();
      if (out.isClosed || key == last) return;
      last = key;
      out.add(value);
    }

    out = StreamController<T>(
      onListen: () {
        tick();
        timer = Timer.periodic(_every, (_) => tick());
      },
      onCancel: () {
        timer?.cancel();
        out.close();
      },
    );
    return out.stream;
  }

  @override
  Stream<Doc?> watch(String path) => _poll(() async {
        final raw = await _raw(path);
        return (raw ?? '', raw == null ? null : _decode(raw));
      });

  @override
  Stream<List<DocRow>> watchWhere(String collection, Map<String, Object?> where) => _poll(() async {
        final rows = await findWhere(collection, where);
        return (jsonEncode([for (final r in rows) [r.id, _toJson(r.data)]]), rows);
      });

  @override
  Future<List<DocRow>> findWhere(String collection, Map<String, Object?> where) async {
    final start = '$_prefix$collection/';
    final keys = (await _prefs.getKeys()).where((k) => k.startsWith(start)).toList()..sort();
    final out = <DocRow>[];
    for (final k in keys) {
      final raw = await _prefs.getString(k);
      if (raw == null) continue;
      final d = _decode(raw);
      if (where.entries.every((e) => d[e.key] == e.value)) out.add(DocRow(k.substring(start.length), d));
    }
    return out;
  }
}
