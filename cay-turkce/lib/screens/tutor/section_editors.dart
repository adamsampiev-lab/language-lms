// One form per section type. Each edits the section's JSON map in place.
//
// Every section type has a typing form, so the tutor never needs to edit
// code. The raw JSON editor stays available under "Advanced (for
// developers)" and opens by itself only for an unknown section type.

import 'dart:convert';

import 'package:file_picker/file_picker.dart';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../l10n/app_localizations.dart';
import '../../state/app_state.dart';
import '../../theme/app_theme.dart';
import '../../widgets/letter_text_field.dart';
import '../../widgets/common.dart';
import 'editor_fields.dart';

/// A new, empty section of [type], ready to fill in.
Map<String, dynamic> newSection(String type) => switch (type) {
      'warmup' => {'type': type, 'title': {'en': 'Warm-up'}, 'prompts': <dynamic>[]},
      'vocabulary' => {'type': type, 'title': {'en': 'Words for this lesson'}, 'items': <dynamic>[]},
      'roleplayDialogue' => {'type': type, 'title': <String, dynamic>{}, 'lines': <dynamic>[]},
      'reading' => {'type': type, 'title': <String, dynamic>{}, 'text': '', 'glossary': <dynamic>[], 'questions': <dynamic>[]},
      'listening' => {'type': type, 'title': {'en': 'Listen'}, 'items': <dynamic>[]},
      'video' => {'type': type, 'title': {'en': 'Watch'}, 'items': <dynamic>[]},
      'quiz' => {'type': type, 'title': {'en': 'Did you understand?'}, 'check': 'automatic', 'items': <dynamic>[]},
      'practice' => {'type': type, 'title': {'en': 'Practice'}, 'check': 'automatic', 'items': <dynamic>[]},
      'writing' => {'type': type, 'title': {'en': 'Write'}, 'check': 'selfCheck', 'prompt': <String, dynamic>{}, 'modelAnswer': '', 'selfCheckList': <dynamic>[]},
      'homework' => {'type': type, 'optional': true, 'title': {'en': 'Homework'}, 'task': <String, dynamic>{}},
      'grammar' => {'type': type, 'title': {'en': 'Grammar'}, 'points': [
          {'heading': {'en': ''}, 'explanation': {'en': ''}, 'examples': <dynamic>[]}
        ]},
      'speaking' => {'type': type, 'title': {'en': 'Speaking'}, 'task': {'en': ''}, 'turns': <dynamic>[]},
      'numbers' => {'type': type, 'title': {'en': 'Numbers'}, 'items': <dynamic>[]},
      'unitReview' => {'type': type, 'title': {'en': 'Match'}, 'check': 'automatic', 'style': 'matching', 'pairs': <dynamic>[]},
      _ => {'type': type, 'title': {'en': ''}},
    };

/// Types that have a real form (others use the JSON editor).
const formSectionTypes = {
  'warmup', 'vocabulary', 'roleplayDialogue', 'dialogue', 'reading', 'listening', 'video', 'quiz', 'practice', 'writing',
  'homework', 'grammar', 'speaking', 'numbers', 'unitReview', 'matching',
};

class SectionEditor extends StatelessWidget {
  final Map<String, dynamic> section;
  final String lessonId;
  final VoidCallback onChanged;
  const SectionEditor({super.key, required this.section, required this.lessonId, required this.onChanged});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final uiLang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final target = cfg.targetLanguageCode;
    final targetName = targetLanguageLabel(context, uiLang);
    final type = section['type'] as String;
    final media = 'media/$lessonId';

    // Shared top part: titles, who sees it, instructions.
    final common = <Widget>[
      FieldPair(
        JsonTextField(map: section, field: 'title', lang: target, label: l.titleTarget(targetName), letters: true, onChanged: onChanged),
        JsonTextField(map: section, field: 'title', lang: 'en', label: l.titleUi, onChanged: onChanged),
      ),
      const SizedBox(height: 10),
      _VisibilityPicker(section: section, onChanged: onChanged),
      const SizedBox(height: 10),
      FieldPair(
        _InstructionField(section: section, live: false, label: l.instructions, onChanged: onChanged),
        _InstructionField(section: section, live: true, label: l.tutorNote, onChanged: onChanged),
      ),
    ];

    final body = <Widget>[];
    switch (type) {
      case 'warmup':
        body.add(LinesField(map: section, field: 'prompts', lang: 'en', label: l.questions, onChanged: onChanged));
      case 'homework':
        body.add(JsonTextField(map: section, field: 'task', lang: 'en', label: l.prompt, minLines: 2, maxLines: 6, onChanged: onChanged));
      case 'vocabulary':
        body.add(_wordRows(context, section.putIfAbsent('items', () => <dynamic>[]) as List, target, targetName, l.addWord));
      case 'roleplayDialogue':
      case 'dialogue':
        body.addAll([
          JsonTextField(map: section, field: 'setting', lang: 'en', label: l.setting, onChanged: onChanged),
          const SizedBox(height: 10),
          UploadField(map: section, field: 'audioUrl', folder: media, label: l.uploadAudio, type: FileType.audio, onChanged: onChanged),
          FieldLabel(l.secDialogue),
          RowListEditor(
            rows: section.putIfAbsent('lines', () => <dynamic>[]) as List,
            addLabel: l.addLine,
            onChanged: onChanged,
            newRow: () => <String, dynamic>{'speaker': '', target: '', 'en': ''},
            rowBuilder: (context, row, _) => Column(children: [
              JsonTextField(map: row, field: 'speaker', label: l.speaker, onChanged: onChanged),
              const SizedBox(height: 8),
              FieldPair(
                JsonTextField(map: row, field: target, label: '${l.line} ($targetName)', letters: true, onChanged: onChanged),
                JsonTextField(map: row, field: 'en', label: l.translation, onChanged: onChanged),
              ),
            ]),
          ),
        ]);
      case 'reading':
        body.addAll([
          JsonTextField(map: section, field: 'text', label: '${l.text} ($targetName)', minLines: 5, maxLines: 16, letters: true, onChanged: onChanged),
          const SizedBox(height: 10),
          JsonTextField(map: section, field: 'translation', lang: 'en', label: l.translation, minLines: 3, maxLines: 10, onChanged: onChanged),
          const SizedBox(height: 10),
          FieldPair(
            UploadField(map: section, field: 'imageUrl', folder: media, label: l.uploadPicture, type: FileType.image, onChanged: onChanged),
            UploadField(map: section, field: 'audioUrl', folder: media, label: l.uploadAudio, type: FileType.audio, onChanged: onChanged),
          ),
          FieldLabel(l.glossary),
          _wordRows(context, section.putIfAbsent('glossary', () => <dynamic>[]) as List, target, targetName, l.addWord),
          FieldLabel(l.questions),
          QuestionsEditor(items: section.putIfAbsent('questions', () => <dynamic>[]) as List, onChanged: onChanged),
        ]);
      case 'listening':
        body.add(RowListEditor(
          rows: section.putIfAbsent('items', () => <dynamic>[]) as List,
          addLabel: l.addTrack,
          onChanged: onChanged,
          newRow: () => <String, dynamic>{'title': <String, dynamic>{}},
          rowBuilder: (context, row, _) => Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            JsonTextField(map: row, field: 'title', lang: target, label: l.trackTitle, letters: true, onChanged: onChanged),
            const SizedBox(height: 8),
            UploadField(map: row, field: 'audioUrl', folder: media, label: l.uploadAudio, type: FileType.audio, onChanged: onChanged),
            const SizedBox(height: 8),
            UploadField(map: row, field: 'imageUrl', folder: media, label: l.uploadPicture, type: FileType.image, onChanged: onChanged),
          ]),
        ));
      case 'video':
        body.add(RowListEditor(
          rows: section.putIfAbsent('items', () => <dynamic>[]) as List,
          addLabel: l.addVideo,
          onChanged: onChanged,
          newRow: () => <String, dynamic>{'title': <String, dynamic>{}, 'url': ''},
          rowBuilder: (context, row, _) => Column(children: [
            JsonTextField(map: row, field: 'title', lang: 'en', label: l.videoTitle, onChanged: onChanged),
            const SizedBox(height: 8),
            JsonTextField(map: row, field: 'url', label: l.videoLink, onChanged: onChanged),
          ]),
        ));
      case 'quiz':
      case 'practice':
        body.add(QuestionsEditor(items: section.putIfAbsent('items', () => <dynamic>[]) as List, onChanged: onChanged));
      case 'writing':
        body.addAll([
          JsonTextField(map: section, field: 'prompt', lang: 'en', label: l.prompt, minLines: 2, maxLines: 6, onChanged: onChanged),
          const SizedBox(height: 10),
          JsonTextField(map: section, field: 'modelAnswer', label: l.modelAnswer, minLines: 3, maxLines: 10, letters: true, onChanged: onChanged),
          const SizedBox(height: 10),
          LinesField(map: section, field: 'selfCheckList', lang: 'en', label: l.checklistField, onChanged: onChanged),
          FieldLabel(l.glossary),
          _wordRows(context, section.putIfAbsent('glossary', () => <dynamic>[]) as List, target, targetName, l.addWord),
        ]);
      case 'grammar':
        body.add(RowListEditor(
          rows: section.putIfAbsent('points', () => <dynamic>[]) as List,
          addLabel: l.addPoint,
          onChanged: onChanged,
          newRow: () => <String, dynamic>{'heading': <String, dynamic>{}, 'explanation': <String, dynamic>{}, 'examples': <dynamic>[]},
          rowBuilder: (context, row, _) => Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            JsonTextField(map: row, field: 'heading', lang: 'en', label: l.pointHeading, letters: true, onChanged: onChanged),
            const SizedBox(height: 8),
            JsonTextField(map: row, field: 'explanation', lang: 'en', label: l.explanation, minLines: 3, maxLines: 12, letters: true, onChanged: onChanged),
            FieldLabel(l.examplesLabel),
            _wordRows(context, row.putIfAbsent('examples', () => <dynamic>[]) as List, target, targetName, l.addExample, example: true),
            const SizedBox(height: 8),
            _TableField(row: row, onChanged: onChanged),
          ]),
        ));
        body.addAll([
          FieldLabel(l.practiceField),
          PracticeLinesField(section: section, target: target, hint: '${l.practiceFieldHint}\nHer gece {okurum}. = I read every night. | okursun, okur', onChanged: onChanged),
        ]);
      case 'speaking':
        body.addAll([
          JsonTextField(map: section, field: 'task', lang: 'en', label: l.taskLabel, minLines: 2, maxLines: 6, onChanged: onChanged),
          FieldLabel(l.secSpeaking),
          RowListEditor(
            rows: section.putIfAbsent('turns', () => <dynamic>[]) as List,
            addLabel: l.addTurn,
            onChanged: onChanged,
            newRow: () => <String, dynamic>{'speaker': '', target: '', 'modelAnswer': ''},
            rowBuilder: (context, row, _) => Column(children: [
              JsonTextField(map: row, field: 'speaker', label: l.speaker, onChanged: onChanged),
              const SizedBox(height: 8),
              FieldPair(
                JsonTextField(map: row, field: target, label: '${l.line} ($targetName)', letters: true, onChanged: onChanged),
                JsonTextField(map: row, field: 'modelAnswer', label: l.modelAnswer, letters: true, onChanged: onChanged),
              ),
            ]),
          ),
        ]);
      case 'numbers':
        body.addAll([
          PairLinesField(map: section, field: 'items', label: l.numbersField, hint: '5 = beş', onChanged: onChanged),
          const SizedBox(height: 10),
          JsonTextField(map: section, field: 'note', lang: 'en', label: l.noteLabel, minLines: 1, maxLines: 4, onChanged: onChanged),
        ]);
      case 'unitReview':
      case 'matching':
        body.add(PairLinesField(map: section, field: 'pairs', label: l.pairsField, hint: l.pairsHint, onChanged: onChanged));
    }

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      ...common,
      const SizedBox(height: 14),
      ...body,
      const SizedBox(height: 8),
      _JsonEditor(section: section, onChanged: onChanged, startOpen: !formSectionTypes.contains(type)),
    ]);
  }

  /// Word / meaning rows (vocabulary, glossary, grammar examples) with a
  /// "Paste a list" button, so a whole list can be typed in one go.
  Widget _wordRows(BuildContext context, List rows, String target, String targetName, String addLabel, {bool example = false}) {
    final l = AppLocalizations.of(context);
    return _PasteableRows(
      rows: rows,
      target: target,
      onChanged: onChanged,
      builder: (key) => RowListEditor(
        key: key,
        rows: rows,
        compact: true,
        addLabel: addLabel,
        onChanged: onChanged,
        newRow: () => <String, dynamic>{target: '', 'en': ''},
        rowBuilder: (context, row, _) => FieldPair(
          JsonTextField(map: row, field: target, label: '${example ? l.example : l.word} ($targetName)', letters: true, onChanged: onChanged),
          JsonTextField(map: row, field: 'en', label: example ? l.translation : l.meaning, onChanged: onChanged),
        ),
      ),
    );
  }
}

/// Wraps a word list and adds "Paste a list": the tutor pastes lines like
/// "kedi = cat" and each line becomes a row.
class _PasteableRows extends StatefulWidget {
  final List rows;
  final String target;
  final VoidCallback onChanged;
  final Widget Function(Key key) builder;
  const _PasteableRows({required this.rows, required this.target, required this.onChanged, required this.builder});
  @override
  State<_PasteableRows> createState() => _PasteableRowsState();
}

class _PasteableRowsState extends State<_PasteableRows> {
  int _gen = 0; // bumped after a paste so the row list rebuilds

  Future<void> _paste() async {
    final l = AppLocalizations.of(context);
    final c = TextEditingController();
    final text = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(l.pasteList),
        content: SizedBox(
          width: 520,
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            Text(l.pasteListHelp, style: TextStyle(color: ctx.c.muted)),
            const SizedBox(height: 10),
            LetterTextField(controller: c, labelText: 'kedi = cat', minLines: 6, maxLines: 14, lettersOnlyWhenFocused: true),
          ]),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: Text(l.cancel)),
          FilledButton(onPressed: () => Navigator.pop(ctx, c.text), child: Text(l.addLabel)),
        ],
      ),
    );
    c.dispose();
    if (text == null) return;
    var n = 0;
    for (final line in text.split('\n')) {
      final pair = splitPairLine(line);
      if (pair == null) continue;
      widget.rows.add(<String, dynamic>{widget.target: pair.$1, 'en': pair.$2});
      n++;
    }
    if (n == 0) return;
    setState(() => _gen++);
    widget.onChanged();
    if (mounted) toast(context, l.pasteListAdded(n));
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      widget.builder(ValueKey(_gen)),
      Align(
        alignment: AlignmentDirectional.centerStart,
        child: TextButton.icon(icon: const Icon(Icons.content_paste, size: 18), label: Text(l.pasteList), onPressed: _paste),
      ),
    ]);
  }
}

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

/// A list of `[left, right]` pairs edited as "left = right" lines
/// (numbers, matching games).
class PairLinesField extends StatefulWidget {
  final Map<String, dynamic> map;
  final String field;
  final String label;
  final String hint;
  final VoidCallback onChanged;
  const PairLinesField({super.key, required this.map, required this.field, required this.label, required this.hint, required this.onChanged});
  @override
  State<PairLinesField> createState() => _PairLinesFieldState();
}

class _PairLinesFieldState extends State<PairLinesField> {
  late final _c = TextEditingController(text: [
    for (final p in (widget.map[widget.field] as List? ?? const []))
      if (p is List && p.length >= 2) '${p[0]} = ${p[1]}',
  ].join('\n'));

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => LetterTextField(
        controller: _c,
        labelText: widget.label,
        hintText: widget.hint,
        minLines: 6,
        maxLines: 24,
        lettersOnlyWhenFocused: true,
        onChanged: (v) {
          widget.map[widget.field] = [
            for (final line in v.split('\n'))
              if (splitPairLine(line) case final p?) [p.$1, p.$2],
          ];
          widget.onChanged();
        },
      );
}

/// One practice line: "Her gece {okurum}. = I read every night. | okursun, okur".
/// The English and the wrong options are optional. Null when the line has
/// no gap in curly brackets.
Map<String, dynamic>? parsePracticeLine(String line, String target) {
  var rest = line.trim();
  var wrong = <String>[];
  final bar = rest.lastIndexOf('|');
  if (bar >= 0) {
    wrong = [for (final w in rest.substring(bar + 1).split(',')) if (w.trim().isNotEmpty) w.trim()];
    rest = rest.substring(0, bar).trim();
  }
  var en = '';
  final eq = rest.lastIndexOf('=');
  if (eq >= 0) {
    en = rest.substring(eq + 1).trim();
    rest = rest.substring(0, eq).trim();
  }
  if (!RegExp(r'\{[^}]+\}').hasMatch(rest)) return null;
  return {target: rest, if (en.isNotEmpty) 'en': en, 'wrong': wrong};
}

/// The section's practice questions typed as lines (see parsePracticeLine).
class PracticeLinesField extends StatefulWidget {
  final Map<String, dynamic> section;
  final String target;
  final String hint;
  final VoidCallback onChanged;
  const PracticeLinesField({super.key, required this.section, required this.target, required this.hint, required this.onChanged});
  @override
  State<PracticeLinesField> createState() => _PracticeLinesFieldState();
}

class _PracticeLinesFieldState extends State<PracticeLinesField> {
  late final _c = TextEditingController(text: [
    for (final p in (widget.section['practice'] as List? ?? const []))
      if (p is Map)
        [
          p[widget.target] ?? '',
          if ((p['en'] ?? '').toString().isNotEmpty) ' = ${p['en']}',
          if ((p['wrong'] as List? ?? const []).isNotEmpty) ' | ${(p['wrong'] as List).join(', ')}',
        ].join(),
  ].join('\n'));

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => LetterTextField(
        controller: _c,
        hintText: widget.hint,
        minLines: 6,
        maxLines: 30,
        lettersOnlyWhenFocused: true,
        onChanged: (v) {
          // Edited questions lose the "auto" mark, so the starter tool
          // never overwrites them.
          widget.section['practice'] = [
            for (final line in v.split('\n'))
              if (parsePracticeLine(line, widget.target) case final p?) p,
          ];
          widget.onChanged();
        },
      );
}

/// Grammar table typed as text: one row per line, cells separated by "|".
/// The first line is the header row.
class _TableField extends StatefulWidget {
  final Map<String, dynamic> row;
  final VoidCallback onChanged;
  const _TableField({required this.row, required this.onChanged});
  @override
  State<_TableField> createState() => _TableFieldState();
}

class _TableFieldState extends State<_TableField> {
  late final _c = TextEditingController(text: [
    for (final r in (widget.row['table'] as List? ?? const [])) (r as List).join(' | '),
  ].join('\n'));

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return LetterTextField(
      controller: _c,
      labelText: l.tableField,
      hintText: l.tableHint,
      minLines: 2,
      maxLines: 12,
      lettersOnlyWhenFocused: true,
      onChanged: (v) {
        final rows = [
          for (final line in v.split('\n'))
            if (line.trim().isNotEmpty) [for (final cell in line.split('|')) cell.trim()],
        ];
        if (rows.isEmpty) {
          widget.row.remove('table');
        } else {
          widget.row['table'] = rows;
        }
        widget.onChanged();
      },
    );
  }
}

/// Where the section shows: both modes, live class only, self-study only.
class _VisibilityPicker extends StatelessWidget {
  final Map<String, dynamic> section;
  final VoidCallback onChanged;
  const _VisibilityPicker({required this.section, required this.onChanged});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return DropdownButtonFormField<String>(
      initialValue: (section['visibility'] ?? 'liveAndSelfStudy') as String,
      decoration: InputDecoration(labelText: l.visibility),
      items: [
        DropdownMenuItem(value: 'liveAndSelfStudy', child: Text(l.visBoth)),
        DropdownMenuItem(value: 'liveOnly', child: Text(l.visLive)),
        DropdownMenuItem(value: 'selfStudyOnly', child: Text(l.visSelf)),
      ],
      onChanged: (v) {
        if (v == null || v == 'liveAndSelfStudy') {
          section.remove('visibility');
        } else {
          section['visibility'] = v;
        }
        onChanged();
      },
    );
  }
}

/// Instructions are stored as use.selfStudy / use.live (dialogues) or as
/// selfStudyNote / tutorNote / liveNote (other sections). This field edits
/// whichever the section already uses.
class _InstructionField extends StatelessWidget {
  final Map<String, dynamic> section;
  final bool live;
  final String label;
  final VoidCallback onChanged;
  const _InstructionField({required this.section, required this.live, required this.label, required this.onChanged});

  @override
  Widget build(BuildContext context) {
    Map<String, dynamic> map;
    String field;
    if (section['use'] is Map) {
      map = section['use'] as Map<String, dynamic>;
      field = live ? 'live' : 'selfStudy';
    } else if (section['selfStudy'] is Map || section['live'] is Map) {
      map = section;
      field = live ? 'live' : 'selfStudy';
    } else {
      map = section;
      field = live ? (section.containsKey('liveNote') ? 'liveNote' : 'tutorNote') : 'selfStudyNote';
    }
    return JsonTextField(map: map, field: field, lang: 'en', label: label, minLines: 1, maxLines: 4, onChanged: onChanged);
  }
}

/// Multiple choice, true/false and word-order questions.
class QuestionsEditor extends StatelessWidget {
  final List items;
  final VoidCallback onChanged;
  const QuestionsEditor({super.key, required this.items, required this.onChanged});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return RowListEditor(
      rows: items,
      addLabel: l.addQuestion,
      onChanged: onChanged,
      newRow: () => <String, dynamic>{'kind': 'mcq', 'question': <String, dynamic>{}, 'options': <dynamic>['', ''], 'answer': 0},
      rowBuilder: (context, row, _) => _QuestionRow(row: row, onChanged: onChanged),
    );
  }
}

class _QuestionRow extends StatefulWidget {
  final Map<String, dynamic> row;
  final VoidCallback onChanged;
  const _QuestionRow({required this.row, required this.onChanged});
  @override
  State<_QuestionRow> createState() => _QuestionRowState();
}

class _QuestionRowState extends State<_QuestionRow> {
  void _changed() {
    setState(() {});
    widget.onChanged();
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final uiLang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final target = cfg.targetLanguageCode;
    final targetName = targetLanguageLabel(context, uiLang);
    final row = widget.row;
    var kind = (row['kind'] ?? 'mcq') as String;
    if (kind == 'choice') kind = 'mcq'; // same form; prompt is shown as the question

    void switchKind(String k) {
      // Keep the question text, reset the answer fields for the new kind.
      final q = row['question'] ?? row['statement'] ?? row['prompt'];
      row
        ..clear()
        ..['kind'] = k;
      if (k == 'trueFalse') {
        row['statement'] = q is Map ? q : <String, dynamic>{};
        row['answer'] = true;
      } else if (k == 'order') {
        row['prompt'] = q is Map ? q : <String, dynamic>{};
        row['words'] = <dynamic>[];
        row['answer'] = '';
      } else if (k == 'dictation') {
        row['answer'] = '';
        row['hint'] = <String, dynamic>{};
      } else {
        row['question'] = q is Map ? q : <String, dynamic>{};
        row['options'] = <dynamic>['', ''];
        row['answer'] = 0;
      }
      _changed();
    }

    final qField = row.containsKey('statement') ? 'statement' : row.containsKey('prompt') ? 'prompt' : 'question';
    final children = <Widget>[
      DropdownButtonFormField<String>(
        initialValue: kind,
        decoration: InputDecoration(labelText: l.questionKind),
        items: [
          DropdownMenuItem(value: 'mcq', child: Text(l.multipleChoice)),
          DropdownMenuItem(value: 'trueFalse', child: Text(l.trueFalse)),
          DropdownMenuItem(value: 'order', child: Text(l.putInOrder)),
          DropdownMenuItem(value: 'dictation', child: Text(l.dictationTitle)),
        ],
        onChanged: (v) => v == null || v == kind ? null : switchKind(v),
      ),
      const SizedBox(height: 8),
    ];

    if (kind == 'dictation') {
      // "Listen and write": the word the app says aloud, and its meaning.
      row.putIfAbsent('hint', () => <String, dynamic>{});
      children.addAll([
        JsonTextField(key: ValueKey('$kind-a'), map: row, field: 'answer', label: '${l.correctAnswer} ($targetName)', letters: true, onChanged: widget.onChanged),
        const SizedBox(height: 8),
        JsonTextField(key: ValueKey('$kind-h'), map: row, field: 'hint', lang: 'en', label: '${l.translation} (English)', onChanged: widget.onChanged),
        const SizedBox(height: 8),
        JsonTextField(key: ValueKey('$kind-fb'), map: row, field: 'feedback', lang: 'en', label: l.feedback, onChanged: widget.onChanged),
      ]);
      return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: children);
    }

    if (row[qField] is String) {
      // e.g. a "choice" prompt like "Bu çay ___?"
      children.add(JsonTextField(key: ValueKey('$kind-q'), map: row, field: qField, label: l.question, letters: true, onChanged: widget.onChanged));
    } else {
      children.add(FieldPair(
        JsonTextField(key: ValueKey('$kind-qt'), map: row, field: qField, lang: target, label: '${kind == 'trueFalse' ? l.statement : l.question} ($targetName)', letters: true, onChanged: widget.onChanged),
        JsonTextField(key: ValueKey('$kind-qe'), map: row, field: qField, lang: 'en', label: '${kind == 'trueFalse' ? l.statement : l.question} (English)', onChanged: widget.onChanged),
      ));
    }
    children.add(const SizedBox(height: 8));

    if (kind == 'trueFalse') {
      children.add(SegmentedButton<bool>(
        segments: [ButtonSegment(value: true, label: Text(l.trueLabel)), ButtonSegment(value: false, label: Text(l.falseLabel))],
        selected: {row['answer'] == true},
        onSelectionChanged: (s) {
          row['answer'] = s.first;
          _changed();
        },
      ));
    } else if (kind == 'order') {
      // The tutor types the correct sentence; the app splits it into tiles
      // and shows them shuffled.
      children.add(_OrderSentenceField(row: row, onChanged: widget.onChanged));
    } else {
      final options = row.putIfAbsent('options', () => <dynamic>[]) as List;
      children.add(Text(l.correctAnswer, style: TextStyle(color: context.c.muted, fontSize: 13)));
      final optionRows = <Widget>[];
      for (var i = 0; i < options.length; i++) {
        optionRows.add(Padding(
          key: ObjectKey('opt$i${options.length}'),
          padding: const EdgeInsets.only(top: 6),
          child: Row(children: [
            Radio<int>(value: i),
            Expanded(child: _OptionField(options: options, index: i, label: l.option(i + 1), onChanged: widget.onChanged)),
            IconButton(
              icon: const Icon(Icons.remove_circle_outline, size: 18),
              tooltip: l.removeItem,
              onPressed: options.length <= 2
                  ? null
                  : () {
                      options.removeAt(i);
                      final a = row['answer'] as int? ?? 0;
                      row['answer'] = a == i ? 0 : (a > i ? a - 1 : a);
                      _changed();
                    },
            ),
          ]),
        ));
      }
      // The radio button marks the correct option.
      children.add(RadioGroup<int>(
        groupValue: row['answer'] as int?,
        onChanged: (v) {
          row['answer'] = v;
          _changed();
        },
        child: Column(children: optionRows),
      ));
      children.add(Align(
        alignment: AlignmentDirectional.centerStart,
        child: TextButton.icon(
          icon: const Icon(Icons.add, size: 18),
          label: Text(l.addOption),
          onPressed: () {
            options.add('');
            _changed();
          },
        ),
      ));
    }
    children.addAll([
      const SizedBox(height: 8),
      JsonTextField(key: ValueKey('$kind-fb'), map: row, field: 'feedback', lang: 'en', label: l.feedback, onChanged: widget.onChanged),
    ]);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: children);
  }
}

class _OptionField extends StatefulWidget {
  final List options;
  final int index;
  final String label;
  final VoidCallback onChanged;
  const _OptionField({required this.options, required this.index, required this.label, required this.onChanged});
  @override
  State<_OptionField> createState() => _OptionFieldState();
}

class _OptionFieldState extends State<_OptionField> {
  late final _c = TextEditingController(text: '${widget.options[widget.index]}');
  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => TextField(
        controller: _c,
        decoration: InputDecoration(labelText: widget.label, isDense: true),
        onChanged: (v) {
          widget.options[widget.index] = v;
          widget.onChanged();
        },
      );
}

class _OrderSentenceField extends StatefulWidget {
  final Map<String, dynamic> row;
  final VoidCallback onChanged;
  const _OrderSentenceField({required this.row, required this.onChanged});
  @override
  State<_OrderSentenceField> createState() => _OrderSentenceFieldState();
}

class _OrderSentenceFieldState extends State<_OrderSentenceField> {
  late final _c = TextEditingController(text: '${widget.row['answer'] ?? ''}');
  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return LetterTextField(
      controller: _c,
      labelText: l.correctAnswer,
      lettersOnlyWhenFocused: true,
      onChanged: (v) {
        widget.row['answer'] = v.trim();
        final words = v.trim().split(RegExp(r'\s+')).where((w) => w.isNotEmpty).toList()..shuffle();
        widget.row['words'] = words;
        widget.onChanged();
      },
    );
  }
}

/// "Advanced: edit as JSON" – raw editing for any section type.
class _JsonEditor extends StatefulWidget {
  final Map<String, dynamic> section;
  final VoidCallback onChanged;
  final bool startOpen;
  const _JsonEditor({required this.section, required this.onChanged, required this.startOpen});
  @override
  State<_JsonEditor> createState() => _JsonEditorState();
}

class _JsonEditorState extends State<_JsonEditor> {
  late bool _open = widget.startOpen;
  TextEditingController? _c;
  String? _error;

  @override
  void dispose() {
    _c?.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    if (!_open) {
      return Align(
        alignment: AlignmentDirectional.centerStart,
        child: TextButton.icon(
          icon: const Icon(Icons.data_object, size: 18),
          label: Text(l.advancedJsonDev),
          onPressed: () => setState(() => _open = true),
        ),
      );
    }
    _c ??= TextEditingController(text: const JsonEncoder.withIndent('  ').convert(widget.section));
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      FieldLabel(l.advancedJsonDev),
      if (!formSectionTypes.contains(widget.section['type']))
        Padding(padding: const EdgeInsets.only(bottom: 8), child: Text(l.jsonEditorHelp, style: TextStyle(color: context.c.muted))),
      TextField(
        controller: _c,
        minLines: 8,
        maxLines: 30,
        style: const TextStyle(fontFamily: 'monospace', fontSize: 13),
        decoration: InputDecoration(errorText: _error, errorMaxLines: 3),
        onChanged: (v) {
          try {
            final m = jsonDecode(v);
            if (m is! Map<String, dynamic> || m['type'] is! String) throw const FormatException('needs "type"');
            widget.section
              ..clear()
              ..addAll(m);
            setState(() => _error = null);
            widget.onChanged();
          } catch (e) {
            setState(() => _error = l.jsonInvalid('$e'));
          }
        },
      ),
    ]);
  }
}
