// Reading, speaking and writing sections.

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../data/voice.dart';
import '../config/app_config.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../screens/unit_screen.dart' show SpeakerAvatar;
import '../data/content_repository.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../widgets/letter_text_field.dart';
import '../widgets/live_sync.dart';
import 'basic_sections.dart' show AudioPlayerTile, PlayButton, isUsableUrl, smartImage;
import 'quiz_section.dart';

/// Word list used under reading texts and writing tasks.
class Glossary extends StatelessWidget {
  final List<dynamic> items;
  const Glossary({super.key, required this.items});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final target = cfg.targetLanguageCode;
    final meaningLang = lang == target ? 'en' : lang;
    if (items.isEmpty) return const SizedBox.shrink();
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(l.glossary, style: const TextStyle(fontWeight: FontWeight.w700)),
      const SizedBox(height: 8),
      Wrap(spacing: 8, runSpacing: 8, children: [
        for (final g in items)
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
            decoration: BoxDecoration(color: context.c.surface2, borderRadius: BorderRadius.circular(99)),
            child: Text.rich(TextSpan(children: [
              TextSpan(text: tx(g[target], target), style: const TextStyle(fontWeight: FontWeight.w700)),
              TextSpan(text: '  ${tx(g[meaningLang] ?? g['en'], meaningLang)}', style: TextStyle(color: context.c.muted)),
            ])),
          ),
      ]),
    ]);
  }
}

// ------------------------------------------------------------------ reading
class ReadingSection extends StatefulWidget {
  final Section section;
  const ReadingSection({super.key, required this.section});
  @override
  State<ReadingSection> createState() => _ReadingSectionState();
}

class _ReadingSectionState extends State<ReadingSection> with LiveSync<ReadingSection> {
  bool _showTranslation = false;

  @override
  void initState() {
    super.initState();
    onLive('translation', (v) => _showTranslation = v == true);
  }

  @override
  Widget build(BuildContext context) {
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final cfg = context.read<AppConfig>();
    final l = AppLocalizations.of(context);
    final c = context.c;
    final d = widget.section.data;
    final translation = tx(d['translation'], lang == cfg.targetLanguageCode ? 'en' : lang);

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      if (isUsableUrl(d['imageUrl'] as String?)) ...[
        ClipRRect(borderRadius: BorderRadius.circular(12), child: smartImage(d['imageUrl'] as String, height: 260, fit: BoxFit.cover)),
        const SizedBox(height: 14),
      ],
      if (context.watch<VoiceClips>().line('narrator', '${d['text'] ?? ''}', uploaded: d['audioUrl']) case final url when isUsableUrl(url)) ...[
        AudioPlayerTile(url: url),
        const SizedBox(height: 10),
      ],
      Container(
        padding: const EdgeInsets.all(18),
        decoration: BoxDecoration(color: c.surface2, borderRadius: BorderRadius.circular(12)),
        child: SelectableText(tx(d['text'], cfg.targetLanguageCode), style: const TextStyle(fontSize: 18, height: 1.65)),
      ),
      if (translation.isNotEmpty) ...[
        Align(
          alignment: AlignmentDirectional.centerStart,
          child: TextButton.icon(
            icon: const Icon(Icons.translate, size: 18),
            label: Text(_showTranslation ? l.hideTranslation : l.showTranslation),
            onPressed: () {
              setState(() => _showTranslation = !_showTranslation);
              sendLive('translation', _showTranslation);
            },
          ),
        ),
        if (_showTranslation) Text(translation, style: TextStyle(color: c.muted, height: 1.55, fontSize: 15)),
      ],
      const SizedBox(height: 16),
      Glossary(items: widget.section.list('glossary')),
      if (widget.section.list('questions').isNotEmpty) ...[
        const SizedBox(height: 24),
        Text(l.questions, style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.w700)),
        const SizedBox(height: 12),
        QuizSection(items: widget.section.list('questions'), sectionKey: widget.section.hashCode),
      ],
    ]);
  }
}

// ----------------------------------------------------------------- speaking
/// Each turn: the other person's line, then the student answers aloud and
/// taps to compare with a model answer.
class SpeakingSection extends StatefulWidget {
  final Section section;
  const SpeakingSection({super.key, required this.section});
  @override
  State<SpeakingSection> createState() => _SpeakingSectionState();
}

class _SpeakingSectionState extends State<SpeakingSection> with LiveSync<SpeakingSection> {
  final Set<int> _revealed = {};

  @override
  void initState() {
    super.initState();
    onLive('reveal', (v) => _revealed.add(v as int));
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final cast = context.read<ContentRepository>().cast;
    final isLive = context.select<AppState, bool>((s) => s.isLive);
    final uiLang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final c = context.c;
    final target = cfg.targetLanguageCode;
    final d = widget.section.data;
    final turns = widget.section.list('turns');
    final voice = context.watch<VoiceClips>();

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(tx(d['task'], uiLang), style: const TextStyle(fontSize: 16, height: 1.5)),
      const SizedBox(height: 16),
      if (!isLive && turns.isNotEmpty) ...[
        Text(l.sayAloudThenReveal, style: TextStyle(color: c.muted)),
        const SizedBox(height: 12),
      ],
      for (var i = 0; i < turns.length; i++) ...[
        Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          SpeakerAvatar(
              name: cast[turns[i]['speaker']]?.name ?? '${turns[i]['speaker'] ?? '?'}',
              id: '${turns[i]['speaker'] ?? ''}',
              size: 32),
          const SizedBox(width: 10),
          Flexible(
            child: Container(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
              decoration: BoxDecoration(color: c.surface2, borderRadius: BorderRadius.circular(14)),
              child: Text(tx(turns[i][target], target), style: const TextStyle(fontSize: 17)),
            ),
          ),
          if (voice.line('${turns[i]['speaker'] ?? 'narrator'}', tx(turns[i][target], target)) case final url when url.isNotEmpty)
            PlayButton(url: url, id: 'turn$i'),
        ]),
        Padding(
          padding: const EdgeInsetsDirectional.only(start: 42, top: 8, bottom: 16),
          child: _revealed.contains(i)
              ? Container(
                  padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
                  decoration: BoxDecoration(
                    color: c.accentSoft,
                    borderRadius: BorderRadius.circular(14),
                  ),
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Text(l.modelAnswer, style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700, color: c.accent)),
                    Text('${turns[i]['modelAnswer'] ?? ''}', style: const TextStyle(fontSize: 17)),
                  ]),
                )
              : Align(
                  alignment: AlignmentDirectional.centerStart,
                  child: OutlinedButton.icon(
                    icon: const Icon(Icons.record_voice_over_outlined, size: 18),
                    label: Text(l.showModelAnswer),
                    onPressed: () {
                      setState(() => _revealed.add(i));
                      sendLive('reveal', i);
                    },
                  ),
                ),
        ),
      ],
    ]);
  }
}

// ------------------------------------------------------------------ writing
/// Student writes, then taps once to see the model answer and ticks the
/// self-check list (no AI or tutor checking needed).
class WritingSection extends StatefulWidget {
  final Section section;
  const WritingSection({super.key, required this.section});
  @override
  State<WritingSection> createState() => _WritingSectionState();
}

class _WritingSectionState extends State<WritingSection> with LiveSync<WritingSection> {
  final _ctrl = TextEditingController();
  bool _showModel = false;
  final Set<int> _ticked = {};

  @override
  void initState() {
    super.initState();
    onLive('text', (v) => showLiveText(_ctrl, v));
    onLive('model', (v) => _showModel = v == true);
    onLive('tick', (v) => _tick((v as List)[0] as int, v[1] == true));
  }

  void _tick(int i, bool on) => on ? _ticked.add(i) : _ticked.remove(i);

  @override
  void dispose() {
    _ctrl.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final c = context.c;
    final d = widget.section.data;
    final checks = widget.section.list('selfCheckList');

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(tx(d['prompt'], lang), style: const TextStyle(fontSize: 16, height: 1.5)),
      const SizedBox(height: 14),
      Glossary(items: widget.section.list('glossary')),
      const SizedBox(height: 14),
      LetterTextField(
        controller: _ctrl,
        hintText: l.writeHere,
        minLines: 5,
        maxLines: 12,
        onChanged: (_) => sendLiveTyping('text', () => _ctrl.text),
      ),
      const SizedBox(height: 14),
      if ((d['modelAnswer'] ?? '').toString().isNotEmpty)
        Align(
          alignment: AlignmentDirectional.centerStart,
          child: FilledButton.tonal(
            onPressed: () {
              setState(() => _showModel = !_showModel);
              sendLive('model', _showModel);
            },
            child: Text(_showModel ? l.hideModelAnswer : l.showModelAnswer),
          ),
        ),
      if (_showModel) ...[
        const SizedBox(height: 12),
        Container(
          padding: const EdgeInsets.all(16),
          decoration: BoxDecoration(color: c.accentSoft, borderRadius: BorderRadius.circular(12)),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(l.modelAnswer, style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700, color: c.accent)),
            const SizedBox(height: 4),
            SelectableText('${d['modelAnswer']}', style: const TextStyle(fontSize: 17, height: 1.5)),
          ]),
        ),
      ],
      if (checks.isNotEmpty) ...[
        const SizedBox(height: 18),
        Text(l.checkYourText, style: const TextStyle(fontWeight: FontWeight.w700)),
        for (var i = 0; i < checks.length; i++)
          CheckboxListTile(
            contentPadding: EdgeInsets.zero,
            controlAffinity: ListTileControlAffinity.leading,
            activeColor: c.accent,
            value: _ticked.contains(i),
            onChanged: (v) {
              setState(() => _tick(i, v == true));
              sendLive('tick', [i, v == true]);
            },
            title: Text(tx(checks[i], lang)),
          ),
      ],
    ]);
  }
}
