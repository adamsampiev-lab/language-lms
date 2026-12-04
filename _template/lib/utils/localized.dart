// Helpers for "localized text" in the content files.
//
// Content uses small maps such as {"en": "Hello", "tr": "Merhaba"}. Some
// fields are plain strings. `tx()` picks the right language with a sensible
// fallback so a missing translation never shows an empty box.

/// Normalises a JSON value to a localized map. A plain string becomes
/// {"_": "text"} (language-neutral).
Map<String, dynamic> asLocalizedMap(dynamic v) {
  if (v == null) return <String, dynamic>{};
  if (v is Map) return Map<String, dynamic>.from(v);
  return <String, dynamic>{'_': v.toString()};
}

/// Returns the text for [lang], falling back to English, then to any value.
String tx(dynamic v, String lang, {String fallback = 'en'}) {
  if (v == null) return '';
  if (v is String) return v;
  if (v is Map) {
    final a = v[lang];
    if (a is String && a.isNotEmpty) return a;
    final b = v[fallback];
    if (b is String && b.isNotEmpty) return b;
    final c = v['_'];
    if (c is String && c.isNotEmpty) return c;
    for (final x in v.values) {
      if (x is String && x.isNotEmpty) return x;
    }
  }
  return '';
}

/// Returns only the value stored for exactly [lang] (no fallback).
String txExact(dynamic v, String lang) {
  if (v is Map && v[lang] is String) return v[lang] as String;
  return '';
}
