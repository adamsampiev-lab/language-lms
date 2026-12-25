// Unit editor: level, number, title, short description, goals and the
// order of the unit's lessons.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../config/app_config.dart';
import '../../data/content_repository.dart';
import '../../l10n/app_localizations.dart';
import '../../models/content.dart';
import '../../state/app_state.dart';
import '../../theme/app_theme.dart';
import '../../utils/localized.dart';
import '../../widgets/back_arrow.dart';
import '../../widgets/common.dart';
import 'editor_fields.dart';
import 'tutor_home_screen.dart' show confirmDialog;
import 'tutor_shell.dart';

class UnitEditorScreen extends StatefulWidget {
  final String unitId; // "new" for a new unit
  final String? level; // level id when creating
  const UnitEditorScreen({super.key, required this.unitId, this.level});

  @override
  State<UnitEditorScreen> createState() => _UnitEditorScreenState();
}

class _UnitEditorScreenState extends State<UnitEditorScreen> {
  Map<String, dynamic>? _d;
  bool _isNew = false;
  bool _dirty = false;
  Map<String, String> _lessonTitles = {};

  @override
  void initState() {
    super.initState();
    final repo = context.read<ContentRepository>();
    if (widget.unitId == 'new') {
      final level = widget.level ?? context.read<AppConfig>().levels.first.id;
      final n = repo.unitsOfLevel(level).length + 1;
      final slug = level.toLowerCase().replaceAll(RegExp(r'[^a-z0-9]+'), '-');
      var id = '$slug-u${n.toString().padLeft(2, '0')}';
      var k = n;
      while (repo.unitById(id) != null) {
        k++;
        id = '$slug-u${k.toString().padLeft(2, '0')}';
      }
      _isNew = true;
      _dirty = true;
      _d = {
        'id': id,
        'level': level,
        'unit': k,
        'title': <String, dynamic>{},
        'summary': <String, dynamic>{},
        'canDo': <dynamic>[],
        'lessons': <dynamic>[],
      };
    } else {
      final u = repo.unitById(widget.unitId);
      if (u != null) {
        _d = deepCopyJson(u.data) as Map<String, dynamic>;
        repo.lessonsOfUnit(u.id, includeDrafts: true).then((ls) {
          if (!mounted) return;
          final target = context.read<AppConfig>().targetLanguageCode;
          setState(() => _lessonTitles = {for (final l in ls) l.id: tx(l.title, target)});
        });
      }
    }
  }

  void _changed() {
    if (!_dirty) setState(() => _dirty = true);
  }

  Future<void> _save() async {
    final l = AppLocalizations.of(context);
    try {
      await context.read<ContentRepository>().saveUnit(Unit(deepCopyJson(_d) as Map<String, dynamic>));
      if (!mounted) return;
      setState(() => _dirty = false);
      toast(context, l.saved);
      if (_isNew) context.go('/tutor');
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    }
  }

  Future<void> _back() async {
    final l = AppLocalizations.of(context);
    if (_dirty && !await confirmDialog(context, l.discardChanges, l.leave)) return;
    if (mounted) goBack(context);
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final d = _d;
    if (d == null) return TutorShell(title: l.editUnit, child: Text(l.notFound));
    final cfg = context.read<AppConfig>();
    final uiLang = context.select<AppState, String>((s) => s.uiLang);
    final target = cfg.targetLanguageCode;
    final targetName = targetLanguageLabel(context, uiLang);
    final lessons = d['lessons'] as List;

    return TutorShell(
      title: _isNew ? l.newUnit : l.editUnit,
      onBack: _back,
      maxWidth: 820,
      actions: [
        Padding(
          padding: const EdgeInsets.symmetric(vertical: 8),
          child: FilledButton.icon(onPressed: _dirty ? _save : null, icon: const Icon(Icons.check, size: 18), label: Text(l.save)),
        ),
      ],
      child: Panel(
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          FieldPair(
            DropdownButtonFormField<String>(
              initialValue: d['level'] as String,
              decoration: InputDecoration(labelText: l.level),
              items: [for (final lv in cfg.levels) DropdownMenuItem(value: lv.id, child: Text('${lv.id} · ${tx(lv.name, uiLang)}'))],
              // Changing the level of an existing unit would orphan its lesson ids.
              onChanged: _isNew
                  ? (v) {
                      d['level'] = v;
                      _changed();
                    }
                  : null,
            ),
            JsonTextField(map: d, field: 'unit', label: l.unitNumber, number: true, onChanged: _changed),
          ),
          const SizedBox(height: 10),
          FieldPair(
            JsonTextField(map: d, field: 'title', lang: target, label: l.unitTitleTarget(targetName), letters: true, onChanged: _changed),
            JsonTextField(map: d, field: 'title', lang: 'en', label: l.titleUi, onChanged: _changed),
          ),
          const SizedBox(height: 10),
          JsonTextField(map: d, field: 'summary', lang: 'en', label: l.unitSummary, minLines: 2, maxLines: 5, onChanged: _changed),
          const SizedBox(height: 10),
          LinesField(map: d, field: 'canDo', lang: 'en', label: l.canDoField, onChanged: _changed),
          if (lessons.isNotEmpty) ...[
            FieldLabel(l.lessons),
            for (var i = 0; i < lessons.length; i++)
              ListTile(
                contentPadding: EdgeInsets.zero,
                leading: Text('${i + 1}', style: TextStyle(color: context.c.accent, fontWeight: FontWeight.w700)),
                title: Text(_lessonTitles[lessons[i]] ?? '${lessons[i]}'),
                trailing: Row(mainAxisSize: MainAxisSize.min, children: [
                  IconButton(
                    tooltip: l.moveUp,
                    icon: const Icon(Icons.arrow_upward, size: 18),
                    onPressed: i == 0
                        ? null
                        : () => setState(() {
                              lessons.insert(i - 1, lessons.removeAt(i));
                              _dirty = true;
                            }),
                  ),
                  IconButton(
                    tooltip: l.moveDown,
                    icon: const Icon(Icons.arrow_downward, size: 18),
                    onPressed: i == lessons.length - 1
                        ? null
                        : () => setState(() {
                              lessons.insert(i + 1, lessons.removeAt(i));
                              _dirty = true;
                            }),
                  ),
                ]),
              ),
          ],
        ]),
      ),
    );
  }
}
