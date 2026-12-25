// Shows one section: its header, the instruction box for the current mode,
// and the body widget for its type.

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../data/auth_service.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../widgets/common.dart';
import 'basic_sections.dart';
import 'dialogue_section.dart';
import 'homework_section.dart';
import 'matching_section.dart';
import 'quiz_section.dart';
import 'section_labels.dart';
import 'text_sections.dart';

class SectionView extends StatelessWidget {
  final Lesson lesson;
  final Section section;
  /// Position in lesson.sections and in the student's visible list (for the
  /// grammar "Practice" button); null in the tutor's preview.
  final int? sectionIndex;
  final int? visibleIndex;
  const SectionView({super.key, required this.lesson, required this.section, this.sectionIndex, this.visibleIndex});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final isLive = context.select<AppState, bool>((s) => s.isLive);
    final isTutor = context.select<AuthService, bool>((a) => a.isTutor);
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
      Text(big, style: Theme.of(context).textTheme.headlineSmall),
      if (small.isNotEmpty) Text(small, style: TextStyle(color: context.c.muted, fontSize: 16)),
      const SizedBox(height: 16),
      ..._instructions(context, d, isLive, isTutor, lang, l),
      _body(),
    ]);
  }

  /// The grey "YOU / TUTOR" box. The teaching note is only for the tutor;
  /// a student in a live lesson has the tutor to tell them what to do.
  List<Widget> _instructions(BuildContext context, Map<String, dynamic> d, bool live, bool tutor, String lang, AppLocalizations l) {
    final use = d['use'] as Map?;
    String text = '';
    if (live && !tutor) return const [];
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
      'grammar' => GrammarSection(
          section: s,
          practicePath: sectionIndex == null || s.list('practice').isEmpty
              ? null
              : '/practice/${lesson.id}/$sectionIndex?back=${Uri.encodeComponent('/lesson/${lesson.id}?s=${visibleIndex ?? 0}')}',
        ),
      'listening' => ListeningSection(section: s),
      'video' => VideoSection(section: s),
      'reading' => ReadingSection(section: s),
      'speaking' => SpeakingSection(section: s),
      'writing' => WritingSection(section: s),
      'homework' => HomeworkSection(lesson: lesson, section: s, sectionIndex: sectionIndex ?? 0, visibleIndex: visibleIndex ?? 0),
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
