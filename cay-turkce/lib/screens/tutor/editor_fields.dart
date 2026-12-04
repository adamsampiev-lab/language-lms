// Form building blocks for the lesson editor.
//
// The editor edits the lesson JSON directly: every field below reads its
// value from a Map and writes the new value straight back into it, then
// calls onChanged so the editor knows there are unsaved changes.

import 'package:file_picker/file_picker.dart';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/content_repository.dart';
import '../../l10n/app_localizations.dart';
import '../../sections/basic_sections.dart' show AudioPlayerTile, isUsableUrl, smartImage;
import '../../theme/app_theme.dart';
import '../../widgets/common.dart';
import '../../widgets/letter_text_field.dart';

/// Writes [value] for [lang] into a localized field ({"en": .., "tr": ..}).
void setLocalized(Map<String, dynamic> map, String field, String lang, String value) {
  final cur = map[field];
  final m = cur is Map ? Map<String, dynamic>.from(cur) : <String, dynamic>{if (cur is String && cur.isNotEmpty) '_': cur};
  if (value.isEmpty) {
    m.remove(lang);
  } else {
    m[lang] = value;
  }
  if (m.isEmpty) {
    map.remove(field);
  } else {
    map[field] = m;
  }
}

String readField(Map<String, dynamic> map, String field, String? lang) {
  final v = map[field];
  if (lang == null) return v == null ? '' : '$v';
  if (v is Map) return (v[lang] ?? (lang == 'en' ? v['_'] : null) ?? '').toString();
  if (v is String && lang == 'en') return v;
  return '';
}

/// A text field bound to map[field] (plain) or map[field][lang] (localized).
class JsonTextField extends StatefulWidget {
  final Map<String, dynamic> map;
  final String field;
  final String? lang;
  final String label;
  final int minLines;
  final int maxLines;
  final bool letters; // show special-letter buttons (target-language text)
  final bool number;
  final VoidCallback onChanged;

  const JsonTextField({
    super.key,
    required this.map,
    required this.field,
    required this.label,
    required this.onChanged,
    this.lang,
    this.minLines = 1,
    this.maxLines = 1,
    this.letters = false,
    this.number = false,
  });

  @override
  State<JsonTextField> createState() => _JsonTextFieldState();
}

class _JsonTextFieldState extends State<JsonTextField> {
  late final TextEditingController _c = TextEditingController(text: readField(widget.map, widget.field, widget.lang));

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  void _write(String v) {
    if (widget.number) {
      final n = int.tryParse(v.trim());
      if (n == null) {
        widget.map.remove(widget.field);
      } else {
        widget.map[widget.field] = n;
      }
    } else if (widget.lang == null) {
      widget.map[widget.field] = v;
    } else {
      setLocalized(widget.map, widget.field, widget.lang!, v);
    }
    widget.onChanged();
  }

  @override
  Widget build(BuildContext context) {
    if (widget.letters) {
      return LetterTextField(
        controller: _c,
        labelText: widget.label,
        minLines: widget.minLines,
        maxLines: widget.maxLines,
        onChanged: _write,
        lettersOnlyWhenFocused: true,
      );
    }
    return TextField(
      controller: _c,
      minLines: widget.minLines,
      maxLines: widget.maxLines,
      keyboardType: widget.number ? TextInputType.number : null,
      decoration: InputDecoration(labelText: widget.label),
      onChanged: _write,
    );
  }
}

/// Edits a list as one-item-per-line text.
/// [lang] null: list of strings. Otherwise list of {lang: text} maps.
class LinesField extends StatefulWidget {
  final Map<String, dynamic> map;
  final String field;
  final String? lang;
  final String label;
  final VoidCallback onChanged;
  const LinesField({super.key, required this.map, required this.field, required this.label, required this.onChanged, this.lang});

  @override
  State<LinesField> createState() => _LinesFieldState();
}

class _LinesFieldState extends State<LinesField> {
  late final TextEditingController _c;

  @override
  void initState() {
    super.initState();
    final items = (widget.map[widget.field] as List?) ?? const [];
    _c = TextEditingController(
      text: [for (final i in items) widget.lang == null ? '$i' : (i is Map ? (i[widget.lang] ?? i['en'] ?? '') : '$i')].join('\n'),
    );
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => TextField(
        controller: _c,
        minLines: 2,
        maxLines: 8,
        decoration: InputDecoration(labelText: widget.label),
        onChanged: (v) {
          final lines = v.split('\n').map((s) => s.trim()).where((s) => s.isNotEmpty);
          widget.map[widget.field] = [for (final s in lines) widget.lang == null ? s : {widget.lang!: s}];
          widget.onChanged();
        },
      );
}

/// A list of rows (words, dialogue lines, questions ...) with add, remove
/// and move buttons. [rowBuilder] builds the fields for one row map.
class RowListEditor extends StatefulWidget {
  final List<dynamic> rows; // list of Map<String, dynamic>, edited in place
  final Widget Function(BuildContext context, Map<String, dynamic> row, int index) rowBuilder;
  final Map<String, dynamic> Function() newRow;
  final String addLabel;
  final VoidCallback onChanged;
  final bool compact;

  const RowListEditor({
    super.key,
    required this.rows,
    required this.rowBuilder,
    required this.newRow,
    required this.addLabel,
    required this.onChanged,
    this.compact = false,
  });

  @override
  State<RowListEditor> createState() => _RowListEditorState();
}

class _RowListEditorState extends State<RowListEditor> {
  void _changed() {
    setState(() {});
    widget.onChanged();
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final rows = widget.rows;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (var i = 0; i < rows.length; i++)
        Container(
          key: ObjectKey(rows[i]),
          margin: const EdgeInsets.only(bottom: 10),
          padding: EdgeInsets.all(widget.compact ? 8 : 12),
          decoration: BoxDecoration(border: Border.all(color: context.c.line), borderRadius: BorderRadius.circular(12)),
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Padding(
              padding: const EdgeInsets.only(top: 14, right: 8),
              child: Text('${i + 1}', style: TextStyle(color: context.c.muted, fontWeight: FontWeight.w700)),
            ),
            Expanded(child: widget.rowBuilder(context, rows[i] as Map<String, dynamic>, i)),
            Column(children: [
              IconButton(
                visualDensity: VisualDensity.compact,
                tooltip: l.moveUp,
                icon: const Icon(Icons.arrow_upward, size: 18),
                onPressed: i == 0
                    ? null
                    : () {
                        final r = rows.removeAt(i);
                        rows.insert(i - 1, r);
                        _changed();
                      },
              ),
              IconButton(
                visualDensity: VisualDensity.compact,
                tooltip: l.removeItem,
                icon: Icon(Icons.close, size: 18, color: context.c.bad),
                onPressed: () {
                  rows.removeAt(i);
                  _changed();
                },
              ),
            ]),
          ]),
        ),
      Align(
        alignment: AlignmentDirectional.centerStart,
        child: TextButton.icon(
          icon: const Icon(Icons.add, size: 18),
          label: Text(widget.addLabel),
          onPressed: () {
            rows.add(widget.newRow());
            _changed();
          },
        ),
      ),
    ]);
  }
}

/// Upload button bound to map[field]. Shows a player / picture preview.
class UploadField extends StatefulWidget {
  final Map<String, dynamic> map;
  final String field;
  final String folder;
  final String label;
  final FileType type; // FileType.audio, FileType.image or FileType.custom
  final List<String>? extensions;
  final VoidCallback onChanged;

  const UploadField({
    super.key,
    required this.map,
    required this.field,
    required this.folder,
    required this.label,
    required this.type,
    required this.onChanged,
    this.extensions,
  });

  @override
  State<UploadField> createState() => _UploadFieldState();
}

class _UploadFieldState extends State<UploadField> {
  bool _busy = false;

  Future<void> _pick() async {
    final l = AppLocalizations.of(context);
    final repo = context.read<ContentRepository>();
    final files = await FilePicker.pickFiles(
      type: widget.type,
      allowedExtensions: widget.extensions,
    );
    final f = files.firstOrNull;
    if (f == null) return;
    setState(() => _busy = true);
    try {
      final up = await repo.upload(bytes: await f.readAsBytes(), fileName: f.name, folder: widget.folder);
      widget.map[widget.field] = up.url;
      widget.onChanged();
    } catch (e) {
      if (mounted) toast(context, l.uploadFailed('$e'));
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final url = widget.map[widget.field] as String?;
    final has = isUsableUrl(url);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      if (has && widget.type == FileType.audio) AudioPlayerTile(key: ValueKey(url), url: url!),
      if (has && widget.type == FileType.image)
        Align(
          alignment: AlignmentDirectional.centerStart,
          child: ClipRRect(borderRadius: BorderRadius.circular(8), child: smartImage(url!, height: 120)),
        ),
      Wrap(spacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
        OutlinedButton.icon(
          onPressed: _busy ? null : _pick,
          icon: _busy
              ? const SizedBox(width: 16, height: 16, child: CircularProgressIndicator(strokeWidth: 2))
              : Icon(widget.type == FileType.audio ? Icons.upload_file : Icons.add_photo_alternate_outlined, size: 18),
          label: Text(_busy ? l.uploading : widget.label),
        ),
        if (has)
          TextButton(
            onPressed: () {
              widget.map.remove(widget.field);
              widget.onChanged();
              setState(() {});
            },
            child: Text(l.removeItem),
          ),
      ]),
    ]);
  }
}

/// Two fields side by side on wide screens, stacked on phones.
class FieldPair extends StatelessWidget {
  final Widget a, b;
  const FieldPair(this.a, this.b, {super.key});
  @override
  Widget build(BuildContext context) => LayoutBuilder(builder: (context, box) {
        if (box.maxWidth < 520) return Column(children: [a, const SizedBox(height: 8), b]);
        return Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Expanded(child: a),
          const SizedBox(width: 10),
          Expanded(child: b),
        ]);
      });
}

/// Small bold label above a group of fields.
class FieldLabel extends StatelessWidget {
  final String text;
  const FieldLabel(this.text, {super.key});
  @override
  Widget build(BuildContext context) => Padding(
        padding: const EdgeInsets.only(top: 14, bottom: 8),
        child: Text(text, style: const TextStyle(fontWeight: FontWeight.w700)),
      );
}

/// The target language name in the interface language, e.g. "Turkish".
String targetLanguageLabel(BuildContext context, String uiLang) {
  final cfg = context.read<AppConfig>();
  final n = cfg.targetLanguageName;
  return (n[uiLang] ?? n['en'] ?? cfg.targetLanguageCode).toString();
}
