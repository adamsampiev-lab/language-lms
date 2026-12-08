// Shows one section: its header, the instruction box for the current mode,
// and the body widget for its type.

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../utils/target_text.dart';
import '../widgets/common.dart';
import 'basic_sections.dart';
import 'dialogue_section.dart';
import 'matching_section.dart';
import 'quiz_section.dart';
import 'section_labels.dart';
import 'text_sections.dart';

class SectionView extends StatefulWidget {
  final Lesson lesson;
  final Section section;
  const SectionView({super.key, required this.lesson, required this.section});

  @override
  State<SectionView> createState() => _SectionViewState();
}

class _SectionViewState extends State<SectionView> {
  // Hides this section's transliteration so the student can try to read
  // first; each item can still be opened with a tap.
  bool _hideTranslit = false;

  Lesson get lesson => widget.lesson;
  Section get section => widget.section;

  @override
  void didUpdateWidget(SectionView old) {
    super.didUpdateWidget(old);
    if (old.section != widget.section) _hideTranslit = false;
  }

  /// True when the section holds transliteration that is shown right now.
  bool _hasTranslit(BuildContext context, String lang, String target) {
    final on = context.select<AppState, bool>((s) => s.showTranslit);
    if (!on || lang == target) return false;
    return _containsKey(section.data, 'tl');
  }

  static bool _containsKey(dynamic v, String key) {
    if (v is Map) return v.containsKey(key) || v.values.any((e) => _containsKey(e, key));
    if (v is List) return v.any((e) => _containsKey(e, key));
    return false;
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final isLive = context.select<AppState, bool>((s) => s.isLive);
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final target = cfg.targetLanguageCode;
    final d = section.data;

    // Title: target-language title big, interface-language title under it.
    final tTarget = txExact(section.title, target);
    final tUi = tx(section.title, lang);
    final big = tTarget.isNotEmpty ? tTarget : tUi;
    final small = tTarget.isNotEmpty && lang != target && tUi != tTarget ? tUi : '';

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Eyebrow(sectionTypeLabel(section.type, l)),
      const SizedBox(height: 6),
      AutoText(big, style: Theme.of(context).textTheme.headlineSmall),
      if (small.isNotEmpty) Text(small, style: TextStyle(color: context.c.muted, fontSize: 16)),
      const SizedBox(height: 16),
      ..._instructions(context, d, isLive, lang, l),
      if (_hasTranslit(context, lang, target)) ...[
        Align(
          alignment: AlignmentDirectional.centerStart,
          child: OutlinedButton.icon(
            icon: Icon(_hideTranslit ? Icons.visibility_outlined : Icons.visibility_off_outlined, size: 18),
            label: Text(_hideTranslit ? l.showTranslitAll : l.hideTranslit),
            onPressed: () => setState(() => _hideTranslit = !_hideTranslit),
          ),
        ),
        const SizedBox(height: 12),
      ],
      TranslitScope(hidden: _hideTranslit, child: _body()),
    ]);
  }

  /// The grey "YOU / TUTOR" box: which text it shows depends on the mode.
  List<Widget> _instructions(BuildContext context, Map<String, dynamic> d, bool live, String lang, AppLocalizations l) {
    final use = d['use'] as Map?;
    String text = '';
    if (live) {
      text = tx(use?['live'] ?? d['live'] ?? d['liveNote'] ?? d['tutorNote'], lang);
    } else {
      final self = use?['selfStudy'] ?? d['selfStudy'] ?? d['selfStudyNote'];
      text = tx(self, lang);
    }
    if (text.isEmpty) return const [];
    return [
      InstructionBox(tag: live ? l.tutorTag : l.youTag, text: text),
      const SizedBox(height: 16),
    ];
  }

  Widget _body() {
    final s = section;
    return switch (s.type) {
      'warmup' => WarmupSection(section: s),
      'vocabulary' => VocabularySection(lesson: lesson, section: s),
      'roleplayDialogue' || 'dialogue' => DialogueSection(section: s),
      'quiz' || 'practice' => QuizSection(items: s.list('items'), sectionKey: s.hashCode),
      'grammar' => GrammarSection(section: s),
      'listening' => ListeningSection(section: s),
      'video' => VideoSection(section: s),
      'reading' => ReadingSection(section: s),
      'speaking' => SpeakingSection(section: s),
      'writing' => WritingSection(section: s),
      'homework' => HomeworkSection(section: s),
      'numbers' => NumbersSection(section: s),
      'unitReview' || 'matching' => MatchingSection(section: s),
      _ => const SizedBox.shrink(),
    };
  }
}

class InstructionBox extends StatelessWidget {
  final String tag;
  final String text;
  const InstructionBox({super.key, required this.tag, required this.text});

  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(color: c.surface2, borderRadius: BorderRadius.circular(12)),
      child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Container(
          padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 3),
          decoration: BoxDecoration(color: c.ink, borderRadius: BorderRadius.circular(5)),
          child: Text(tag, style: TextStyle(color: c.bg, fontSize: 11, fontWeight: FontWeight.w800, letterSpacing: 0.8)),
        ),
        const SizedBox(width: 10),
        Expanded(child: Text(text, style: const TextStyle(height: 1.45))),
      ]),
    );
  }
}
