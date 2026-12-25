/// Splits "left = right" (or "left, tab, right", or "left – right") into two parts.
(String, String)? splitPairLine(String line) {
  final t = line.trim();
  if (t.isEmpty) return null;
  for (final sep in ['=', '\t', ' – ', ' — ', ' - ']) {
    final i = t.indexOf(sep);
    if (i > 0) return (t.substring(0, i).trim(), t.substring(i + sep.length).trim());
  }
  return (t, '');
}
