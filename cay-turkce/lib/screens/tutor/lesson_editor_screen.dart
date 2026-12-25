// Lesson editor: details, handouts (PDF/Word) and sections.
//
// Changes are made on a copy of the lesson and go live for students the
// moment the tutor presses Save. Nothing here needs a rebuild of the app.

import 'package:file_picker/file_picker.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/content_repository.dart';
import '../../l10n/app_localizations.dart';
import '../../models/content.dart';
import '../../sections/section_labels.dart';
import '../../sections/section_view.dart';
import '../../state/app_state.dart';
import '../../theme/app_theme.dart';
import '../../utils/localized.dart';
import '../../widgets/back_arrow.dart';
import '../../widgets/common.dart';
import 'editor_fields.dart';
import 'section_editors.dart';
import 'tutor_home_screen.dart' show confirmDialog;
import 'tutor_shell.dart';

class LessonEditorScreen extends StatefulWidget {
  final String lessonId; // "new" for a new lesson
  final String? newInUnit; // unit id when creating
  const LessonEditorScreen({super.key, required this.lessonId, this.newInUnit});

  @override
  State<LessonEditorScreen> createState() => _LessonEditorScreenState();
}

class _LessonEditorScreenState extends State<LessonEditorScreen> {
  Lesson? _draft;
  bool _isNew = false;
  bool _dirty = false;
  bool _saving = false;
  String? _error;
  final Set<int> _expanded = {};
  int _rebuild = 0; // bump to rebuild all fields (after reorder/remove)

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    final repo = context.read<ContentRepository>();
    if (widget.lessonId == 'new') {
      final unit = repo.unitById(widget.newInUnit ?? '');
      if (unit == null) {
        setState(() => _error = 'Unit not found');
        return;
      }
      final existing = await repo.lessonsOfUnit(unit.id, includeDrafts: true);
      var n = existing.length + 1;
      String id() => '${unit.id}-l${n.toString().padLeft(2, '0')}';
      while (await repo.lesson(id()) != null) {
        n++;
      }
      setState(() {
        _isNew = true;
        _dirty = true;
        _draft = Lesson({
          'id': id(),
          'level': unit.level,
          'unit': unit.number,
          'lesson': n,
          'title': <String, dynamic>{},
          'grammarFocus': <dynamic>[],
          'published': false,
          'sections': <dynamic>[],
          'handouts': <dynamic>[],
        });
      });
      return;
    }
    final Lesson? l;
    try {
      l = await repo.lesson(widget.lessonId);
    } on ContentOffline {
      if (mounted) setState(() => _error = AppLocalizations.of(context).errNetwork);
      return;
    }
    if (!mounted) return;
    setState(() {
      if (l == null) {
        _error = 'Lesson not found';
      } else {
        _draft = l.copy();
      }
    });
  }

  void _changed() {
    if (!_dirty) setState(() => _dirty = true);
  }

  Map<String, dynamic> get _d => _draft!.data;
  List get _sections => _d.putIfAbsent('sections', () => <dynamic>[]) as List;
  List get _handouts => _d.putIfAbsent('handouts', () => <dynamic>[]) as List;

  Future<void> _save() async {
    final repo = context.read<ContentRepository>();
    final l = AppLocalizations.of(context);
    setState(() => _saving = true);
    try {
      await repo.saveLesson(Lesson(_d).copy()); // a copy, so later edits stay unsaved
      // A new lesson must also be listed in its unit.
      final unit = repo.units.where((u) => u.level == _draft!.level && u.number == _draft!.unit).firstOrNull;
      if (unit != null && !unit.lessonIds.contains(_draft!.id)) {
        final data = Map<String, dynamic>.from(unit.data);
        data['lessons'] = [...unit.lessonIds, _draft!.id];
        await repo.saveUnit(Unit(data));
      }
      if (!mounted) return;
      setState(() => _dirty = false);
      toast(context, l.saved);
      if (_isNew) context.go('/tutor/lesson/${_draft!.id}');
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    } finally {
      if (mounted) setState(() => _saving = false);
    }
  }

  Future<void> _delete() async {
    final repo = context.read<ContentRepository>();
    final l = AppLocalizations.of(context);
    if (!await confirmDialog(context, l.deleteLessonConfirm, l.delete)) return;
    await repo.deleteLesson(_draft!.id);
    final unit = repo.units.where((u) => u.lessonIds.contains(_draft!.id)).firstOrNull;
    if (unit != null) {
      final data = Map<String, dynamic>.from(unit.data);
      data['lessons'] = unit.lessonIds.where((id) => id != _draft!.id).toList();
      await repo.saveUnit(Unit(data));
    }
    if (mounted) context.go('/tutor');
  }

  Future<void> _back() async {
    final l = AppLocalizations.of(context);
    if (_dirty && !await confirmDialog(context, l.discardChanges, l.leave)) return;
    if (mounted) goBack(context);
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    if (_error != null) return TutorShell(title: l.editLesson, child: Text(_error!));
    if (_draft == null) {
      return TutorShell(title: l.editLesson, child: const Center(child: CircularProgressIndicator()));
    }
    final cfg = context.read<AppConfig>();
    final uiLang = context.select<AppState, String>((s) => s.uiLang);
    final target = cfg.targetLanguageCode;
    final targetName = targetLanguageLabel(context, uiLang);
    final phone = Breakpoints.isPhone(context);

    return PopScope(
      canPop: !_dirty,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop) _back();
      },
      child: TutorShell(
        title: _isNew ? l.newLesson : '${l.editLesson} · ${tx(_d['title'], target)}',
        onBack: _back,
        maxWidth: 980,
        actions: [
          if (!_isNew)
            IconButton(tooltip: l.delete, icon: Icon(Icons.delete_outline, color: context.c.bad), onPressed: _delete),
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 8),
            child: FilledButton.icon(
              onPressed: _dirty && !_saving ? _save : null,
              icon: _saving
                  ? const SizedBox(width: 16, height: 16, child: CircularProgressIndicator(strokeWidth: 2))
                  : const Icon(Icons.check, size: 18),
              label: Text(l.save),
            ),
          ),
        ],
        child: Column(
          key: ValueKey(_rebuild),
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // ---------------- details
            Panel(
              child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                Text(l.lessonDetails, style: Theme.of(context).textTheme.titleLarge),
                const SizedBox(height: 14),
                FieldPair(
                  JsonTextField(map: _d, field: 'title', lang: target, label: l.titleTarget(targetName), letters: true, onChanged: _changed),
                  JsonTextField(map: _d, field: 'title', lang: 'en', label: l.titleUi, onChanged: _changed),
                ),
                const SizedBox(height: 10),
                FieldPair(
                  JsonTextField(map: _d, field: 'estimatedMinutes', label: l.minutesField, number: true, onChanged: _changed),
                  JsonTextField(map: _d, field: 'lesson', label: l.lessonN(0).replaceAll('0', '').trim(), number: true, onChanged: _changed),
                ),
                const SizedBox(height: 10),
                LinesField(map: _d, field: 'grammarFocus', label: l.grammarFocusField, onChanged: _changed),
                const SizedBox(height: 6),
                SwitchListTile(
                  contentPadding: EdgeInsets.zero,
                  activeThumbColor: context.c.accent,
                  value: (_d['published'] ?? true) as bool,
                  title: Text((_d['published'] ?? true) == true ? l.published : l.draft,
                      style: const TextStyle(fontWeight: FontWeight.w700)),
                  subtitle: Text((_d['published'] ?? true) == true ? l.publishedHelp : l.draftHelp),
                  onChanged: (v) {
                    setState(() => _d['published'] = v);
                    _changed();
                  },
                ),
              ]),
            ),
            const SizedBox(height: 16),

            // ---------------- additional materials (handouts)
            Panel(
              child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                Text(l.additionalMaterials, style: Theme.of(context).textTheme.titleLarge),
                const SizedBox(height: 4),
                Text(l.additionalMaterialsEditorHelp, style: TextStyle(color: context.c.muted)),
                const SizedBox(height: 10),
                for (var i = 0; i < _handouts.length; i++)
                  Padding(
                    key: ObjectKey(_handouts[i]),
                    padding: const EdgeInsets.only(bottom: 8),
                    child: Row(children: [
                      Icon(
                          '${_handouts[i]['fileName']}'.toLowerCase().endsWith('.pdf')
                              ? Icons.picture_as_pdf_outlined
                              : Icons.description_outlined,
                          color: context.c.accent),
                      const SizedBox(width: 10),
                      Expanded(
                        child: JsonTextField(
                            map: _handouts[i] as Map<String, dynamic>, field: 'title', label: l.handoutTitle, onChanged: _changed),
                      ),
                      IconButton(
                        tooltip: l.removeItem,
                        icon: Icon(Icons.close, color: context.c.bad),
                        onPressed: () => setState(() {
                          _handouts.removeAt(i);
                          _rebuild++;
                          _dirty = true;
                        }),
                      ),
                    ]),
                  ),
                Align(alignment: AlignmentDirectional.centerStart, child: _HandoutUploadButton(onUploaded: (h) {
                  setState(() {
                    _handouts.add(h);
                    _dirty = true;
                  });
                }, lessonId: _draft!.id)),
              ]),
            ),
            const SizedBox(height: 24),

            // ---------------- sections
            Text(l.sections, style: Theme.of(context).textTheme.headlineSmall),
            const SizedBox(height: 12),
            for (var i = 0; i < _sections.length; i++) ...[
              _sectionCard(context, i, phone),
              const SizedBox(height: 10),
            ],
            Align(alignment: AlignmentDirectional.centerStart, child: _addSectionButton(context)),
            const SizedBox(height: 60),
          ],
        ),
      ),
    );
  }

  Widget _sectionCard(BuildContext context, int i, bool phone) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    final uiLang = context.read<AppState>().uiLang;
    final s = _sections[i] as Map<String, dynamic>;
    final open = _expanded.contains(i);
    final title = tx(s['title'], cfg.targetLanguageCode).isNotEmpty ? tx(s['title'], cfg.targetLanguageCode) : tx(s['title'], uiLang);

    void move(int d) => setState(() {
          final x = _sections.removeAt(i);
          _sections.insert(i + d, x);
          final wasOpen = _expanded.remove(i);
          if (wasOpen) _expanded.add(i + d);
          _rebuild++;
          _dirty = true;
        });

    return Panel(
      padding: EdgeInsets.zero,
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        InkWell(
          onTap: () => setState(() => open ? _expanded.remove(i) : _expanded.add(i)),
          child: Padding(
            padding: const EdgeInsets.fromLTRB(16, 10, 8, 10),
            child: Row(children: [
              Icon(open ? Icons.expand_less : Icons.expand_more, color: context.c.muted),
              const SizedBox(width: 8),
              Expanded(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Eyebrow('${i + 1} · ${sectionTypeLabel(s['type'] as String, l)}'),
                  Text(title, style: const TextStyle(fontWeight: FontWeight.w600), overflow: TextOverflow.ellipsis),
                ]),
              ),
              IconButton(
                tooltip: l.preview,
                icon: const Icon(Icons.visibility_outlined, size: 20),
                onPressed: () => _preview(context, s),
              ),
              if (!phone) ...[
                IconButton(tooltip: l.moveUp, icon: const Icon(Icons.arrow_upward, size: 20), onPressed: i == 0 ? null : () => move(-1)),
                IconButton(
                    tooltip: l.moveDown,
                    icon: const Icon(Icons.arrow_downward, size: 20),
                    onPressed: i == _sections.length - 1 ? null : () => move(1)),
              ],
              PopupMenuButton<String>(
                onSelected: (v) async {
                  if (v == 'up') move(-1);
                  if (v == 'down') move(1);
                  if (v == 'remove') {
                    if (!await confirmDialog(context, '${l.removeSection}?', l.removeSection)) return;
                    setState(() {
                      _sections.removeAt(i);
                      _expanded.clear();
                      _rebuild++;
                      _dirty = true;
                    });
                  }
                },
                itemBuilder: (_) => [
                  if (phone && i > 0) PopupMenuItem(value: 'up', child: Text(l.moveUp)),
                  if (phone && i < _sections.length - 1) PopupMenuItem(value: 'down', child: Text(l.moveDown)),
                  PopupMenuItem(value: 'remove', child: Text(l.removeSection, style: TextStyle(color: context.c.bad))),
                ],
              ),
            ]),
          ),
        ),
        if (open)
          Padding(
            padding: EdgeInsets.fromLTRB(phone ? 12 : 20, 0, phone ? 12 : 20, 16),
            child: SectionEditor(key: ObjectKey(s), section: s, lessonId: _draft!.id, onChanged: _changed),
          ),
      ]),
    );
  }

  Widget _addSectionButton(BuildContext context) {
    final l = AppLocalizations.of(context);
    return PopupMenuButton<String>(
      tooltip: l.addSection,
      onSelected: (type) => setState(() {
        _sections.add(newSection(type));
        _expanded.add(_sections.length - 1);
        _dirty = true;
      }),
      itemBuilder: (_) => [for (final t in knownSectionTypes) PopupMenuItem(value: t, child: Text(sectionTypeLabel(t, l)))],
      child: IgnorePointer(
        child: FilledButton.tonalIcon(onPressed: () {}, icon: const Icon(Icons.add), label: Text(l.addSection)),
      ),
    );
  }

  void _preview(BuildContext context, Map<String, dynamic> s) {
    final l = AppLocalizations.of(context);
    showDialog(
      context: context,
      builder: (ctx) => Dialog(
        insetPadding: const EdgeInsets.all(16),
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 820, maxHeight: 900),
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            Align(
              alignment: AlignmentDirectional.centerEnd,
              child: IconButton(icon: const Icon(Icons.close), tooltip: l.cancel, onPressed: () => Navigator.pop(ctx)),
            ),
            Flexible(
              child: SingleChildScrollView(
                padding: const EdgeInsets.fromLTRB(24, 0, 24, 24),
                child: SectionView(lesson: Lesson(_d), section: Section(s)),
              ),
            ),
          ]),
        ),
      ),
    );
  }
}

/// Uploads a PDF or Word file and returns a handout entry.
class _HandoutUploadButton extends StatefulWidget {
  final String lessonId;
  final ValueChanged<Map<String, dynamic>> onUploaded;
  const _HandoutUploadButton({required this.lessonId, required this.onUploaded});
  @override
  State<_HandoutUploadButton> createState() => _HandoutUploadButtonState();
}

class _HandoutUploadButtonState extends State<_HandoutUploadButton> {
  bool _busy = false;

  Future<void> _pick() async {
    final repo = context.read<ContentRepository>();
    final l = AppLocalizations.of(context);
    final files = await FilePicker.pickFiles(
      type: FileType.custom,
      allowedExtensions: const ['pdf', 'doc', 'docx'],
    );
    final f = files.firstOrNull;
    if (f == null) return;
    setState(() => _busy = true);
    try {
      final up = await repo.upload(bytes: await f.readAsBytes(), fileName: f.name, folder: 'handouts/${widget.lessonId}');
      final title = f.name.replaceAll(RegExp(r'\.(pdf|docx?)$', caseSensitive: false), '');
      widget.onUploaded(<String, dynamic>{'title': title, 'url': up.url, 'fileName': f.name});
    } catch (e) {
      if (mounted) toast(context, l.uploadFailed('$e'));
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return OutlinedButton.icon(
      onPressed: _busy ? null : _pick,
      icon: _busy
          ? const SizedBox(width: 16, height: 16, child: CircularProgressIndicator(strokeWidth: 2))
          : const Icon(Icons.upload_file, size: 18),
      label: Text(_busy ? l.uploading : l.uploadHandout),
    );
  }
}
