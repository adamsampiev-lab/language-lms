// Automatically checked questions, used by "quiz", "practice" and the
// questions under a reading text.
//
// Item kinds (field "kind"):
//   mcq        question + options + answer (index)
//   choice     prompt (e.g. "Bu çay ___?") + options + answer (index)
//   trueFalse  statement + answer (true/false)
//   order      words to put in order + answer (the full sentence)
//   dictation  answer (the word or phrase) + optional hint (its meaning) and
//              audioFile/audioUrl. The student listens and types what they
//              hear. Without a recording the device's own voice says it.
// Each item may have "feedback" shown after answering.

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../data/voice.dart';
import '../config/app_config.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../sections/basic_sections.dart' show AudioPlayerTile, stopRecording;
import '../utils/answer_check.dart';
import '../utils/localized.dart';
import '../utils/speak.dart';
import '../widgets/letter_text_field.dart';
import '../widgets/live_sync.dart';

class QuizSection extends StatefulWidget {
  final List<dynamic> items;
  final int sectionKey;
  const QuizSection({super.key, required this.items, required this.sectionKey});
  @override
  State<QuizSection> createState() => _QuizSectionState();
}

class _QuizSectionState extends State<QuizSection> with LiveSync<QuizSection> {
  /// Answer per item: int (option index), bool (true/false) or String (order).
  final Map<int, dynamic> _answers = {};
  int _resetCounter = 0;

  @override
  void initState() {
    super.initState();
    for (var i = 0; i < widget.items.length; i++) {
      onLive('answer$i', (v) => _answers[i] = v);
    }
    onLive('reset', (_) => _reset());
  }

  void _reset() {
    _answers.clear();
    _resetCounter++;
  }

  bool _isCorrect(Map item, dynamic a) {
    if (a == null) return false;
    if (item['kind'] == 'dictation') {
      final cfg = context.read<AppConfig>();
      return checkTypedAnswer(a as String, item['answer'] as String, cfg.targetLanguageCode, cfg.letterFold) ==
          AnswerResult.correct;
    }
    return switch (item['kind']) {
      'trueFalse' => a == item['answer'],
      'order' => _normalize(a as String) == _normalize(item['answer'] as String),
      _ => a == item['answer'],
    };
  }

  static String _normalize(String s) =>
      s.toLowerCase().replaceAll(RegExp(r'[.,!?;:"“”]'), '').replaceAll(RegExp(r'\s+'), ' ').trim();

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final items = widget.items;
    final answered = _answers.length;
    final correct = [for (final e in _answers.entries) if (_isCorrect(items[e.key] as Map, e.value)) 1].length;

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (var i = 0; i < items.length; i++)
        _QuizItem(
          key: ValueKey('$_resetCounter-$i'),
          number: i + 1,
          item: items[i] as Map,
          answer: _answers[i],
          isCorrect: _isCorrect(items[i] as Map, _answers[i]),
          onAnswer: (a) {
            setState(() => _answers[i] = a);
            sendLive('answer$i', a);
          },
        ),
      if (answered > 0)
        Row(children: [
          Text(l.scoreOf(correct, items.length),
              style: TextStyle(fontWeight: FontWeight.w700, color: correct == items.length ? context.c.good : context.c.ink)),
          const Spacer(),
          TextButton.icon(
            icon: const Icon(Icons.refresh, size: 18),
            label: Text(l.reset),
            onPressed: () {
              setState(_reset);
              sendLive('reset', _resetCounter);
            },
          ),
        ]),
    ]);
  }
}

class _QuizItem extends StatefulWidget {
  final int number;
  final Map item;
  final dynamic answer;
  final bool isCorrect;
  final ValueChanged<dynamic> onAnswer;
  const _QuizItem({super.key, required this.number, required this.item, required this.answer, required this.isCorrect, required this.onAnswer});
  @override
  State<_QuizItem> createState() => _QuizItemState();
}

class _QuizItemState extends State<_QuizItem> with LiveSync<_QuizItem> {
  // For "order" items: indexes of the word tiles tapped so far.
  final List<int> _picked = [];

  // For "dictation" items: what the student typed.
  final _typed = TextEditingController();

  @override
  void initState() {
    super.initState();
    final n = widget.number;
    onLive('order$n', (v) => _setPicked((v as List).cast<int>()));
    onLive('typed$n', (v) => showLiveText(_typed, v));
  }

  void _setPicked(List<int> next) {
    final total = (widget.item['words'] as List).length;
    _picked
      ..clear()
      ..addAll(next.where((i) => i >= 0 && i < total));
  }

  void _pick(List<int> next) {
    setState(() => _setPicked(next));
    sendLive('order${widget.number}', next);
  }

  @override
  void dispose() {
    _typed.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final c = context.c;
    final target = cfg.targetLanguageCode;
    final item = widget.item;
    final kind = item['kind'] as String? ?? 'mcq';
    final answered = widget.answer != null;

    // Question text: target language big, interface language small.
    final q = item['question'] ?? item['statement'] ?? item['prompt'];
    final qTarget = q is String ? q : txExact(q, target);
    final qUi = q is String ? '' : tx(q, lang);
    final main = qTarget.isNotEmpty ? qTarget : qUi.isNotEmpty ? qUi : (kind == 'dictation' ? l.dictationTitle : '');
    final sub = qTarget.isNotEmpty && qUi != qTarget && lang != target ? qUi : '';

    Widget body;
    switch (kind) {
      case 'trueFalse':
        body = _options(context, [l.trueLabel, l.falseLabel], (i) => i == 0, answered ? (widget.answer == true ? 0 : 1) : null,
            item['answer'] == true ? 0 : 1);
        break;
      case 'order':
        body = _order(context, List<String>.from(item['words'] as List), item['answer'] as String);
        break;
      case 'dictation':
        body = _dictation(context, item, target);
        break;
      default:
        body = _options(context, [for (final o in item['options'] as List) tx(o, target)], (i) => i,
            widget.answer as int?, item['answer'] as int);
    }

    final feedback = tx(item['feedback'], lang);
    return Padding(
      padding: const EdgeInsets.only(bottom: 22),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text('${widget.number}.', style: TextStyle(fontWeight: FontWeight.w700, color: c.muted, fontSize: 16)),
          const SizedBox(width: 8),
          Expanded(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(main, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w600)),
              if (sub.isNotEmpty) Text(sub, style: TextStyle(color: c.muted)),
              if (kind == 'order') Text(l.putInOrder, style: TextStyle(color: c.muted, fontSize: 13)),
              if (kind == 'dictation' && tx(item['hint'], lang).isNotEmpty)
                Text(tx(item['hint'], lang), style: TextStyle(color: c.muted)),
            ]),
          ),
        ]),
        const SizedBox(height: 10),
        body,
        if (answered) ...[
          const SizedBox(height: 8),
          Row(children: [
            Icon(widget.isCorrect ? Icons.check_circle : Icons.cancel, size: 18, color: widget.isCorrect ? c.good : c.bad),
            const SizedBox(width: 6),
            Expanded(
              child: Text(
                [
                  widget.isCorrect ? l.correct : l.notQuite,
                  if (!widget.isCorrect && kind == 'order') l.answerWas(item['answer'] as String),
                  if (!widget.isCorrect && kind == 'dictation') l.dictationAnswer(item['answer'] as String),
                  feedback,
                ]
                    .where((s) => s.isNotEmpty)
                    .join(' '),
                style: TextStyle(color: widget.isCorrect ? c.good : c.bad),
              ),
            ),
          ]),
        ],
      ]),
    );
  }

  /// Option buttons. Once answered: the right one turns green, a wrong
  /// pick turns red, and the buttons lock.
  Widget _options(BuildContext context, List<String> labels, dynamic Function(int) valueOf, int? picked, int correctIndex) {
    final c = context.c;
    return Wrap(spacing: 8, runSpacing: 8, children: [
      for (var i = 0; i < labels.length; i++)
        Builder(builder: (context) {
          final isPicked = picked == i;
          final showRight = picked != null && i == correctIndex;
          final showWrong = isPicked && i != correctIndex;
          final bg = showRight ? c.good.withValues(alpha: 0.14) : showWrong ? c.bad.withValues(alpha: 0.14) : c.surface;
          final border = showRight ? c.good : showWrong ? c.bad : c.line;
          return InkWell(
            borderRadius: BorderRadius.circular(12),
            onTap: picked != null ? null : () => widget.onAnswer(valueOf(i)),
            child: Container(
              constraints: const BoxConstraints(minWidth: 64, minHeight: 44),
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
              decoration: BoxDecoration(color: bg, border: Border.all(color: border, width: 1.5), borderRadius: BorderRadius.circular(12)),
              child: Text(labels[i], textAlign: TextAlign.center, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w500)),
            ),
          );
        }),
    ]);
  }

  /// "Listen and write": a Listen button, then a box with the letter keys.
  Widget _dictation(BuildContext context, Map item, String target) {
    final l = AppLocalizations.of(context);
    final answered = widget.answer != null;
    final word = item['answer'] as String;
    final audio = context.watch<VoiceClips>().line('narrator', word, uploaded: item['audioUrl'] ?? item['audioFile']);
    void submit() {
      if (answered || _typed.text.trim().isEmpty) return;
      cancelLiveTyping();
      sendLive('typed${widget.number}', _typed.text);
      widget.onAnswer(_typed.text);
    }

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      if (audio.isNotEmpty)
        AudioPlayerTile(url: audio)
      else
        Align(
          alignment: AlignmentDirectional.centerStart,
          child: OutlinedButton.icon(
            icon: const Icon(Icons.volume_up_outlined),
            label: Text(l.listenAgain),
            onPressed: () {
              stopRecording();
              if (!speakWord(word, target)) {
                ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(l.speechUnavailable)));
              }
            },
          ),
        ),
      const SizedBox(height: 10),
      Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Expanded(
          child: LetterTextField(
            controller: _typed,
            enabled: !answered,
            onChanged: (_) => sendLiveTyping('typed${widget.number}', () => _typed.text),
            onSubmitted: (_) => submit(),
          ),
        ),
        if (!answered) ...[
          const SizedBox(width: 10),
          Padding(
            padding: const EdgeInsets.only(top: 4),
            child: FilledButton(onPressed: submit, child: Text(l.check)),
          ),
        ],
      ]),
    ]);
  }

  Widget _order(BuildContext context, List<String> words, String answer) {
    final c = context.c;
    final l = AppLocalizations.of(context);
    final answered = widget.answer != null;
    final sentence = _picked.map((i) => words[i]).join(' ');
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Container(
        constraints: const BoxConstraints(minHeight: 48),
        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
        decoration: BoxDecoration(
          border: Border(bottom: BorderSide(color: c.ink, width: 1.5)),
        ),
        child: Text(sentence, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w600)),
      ),
      const SizedBox(height: 10),
      Wrap(spacing: 8, runSpacing: 8, children: [
        for (var i = 0; i < words.length; i++)
          if (!_picked.contains(i))
            ActionChip(
              label: Text(words[i], style: const TextStyle(fontSize: 16)),
              backgroundColor: c.surface2,
              onPressed: answered ? null : () => _pick([..._picked, i]),
            ),
      ]),
      if (!answered) ...[
        const SizedBox(height: 10),
        Row(children: [
          FilledButton(
            onPressed: _picked.length == words.length ? () => widget.onAnswer(sentence) : null,
            child: Text(l.check),
          ),
          const SizedBox(width: 8),
          TextButton(onPressed: _picked.isEmpty ? null : () => _pick(const []), child: Text(l.reset)),
        ]),
      ],
    ]);
  }
}
