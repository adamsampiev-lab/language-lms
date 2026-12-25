// "Memorize words": three games on a lesson's word list.
//
//  * Review cards – tap to flip.
//  * Speed game   – 10 words, 6 seconds each, pick 1 of 4 meanings.
//  * Write it     – type the answer; forgiving about capitals, punctuation
//                   and brackets, "almost" when only special letters differ.
// One direction switch for all three: target → meaning or meaning → target.
//
// In a live lesson the cards and "write it" are the same on both screens.
// The speed game is not shared: it has its own clock and random words.

import 'dart:async';
import 'dart:math';

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../sections/basic_sections.dart' show PlayButton;
import '../data/voice.dart';
import '../config/app_config.dart';
import '../data/content_repository.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/answer_check.dart';
import '../utils/localized.dart';
import '../widgets/access_gate.dart';
import '../widgets/app_shell.dart';
import '../widgets/common.dart';
import '../widgets/letter_text_field.dart';
import '../widgets/live_sync.dart';
import '../widgets/offline_notice.dart';

enum _Game { cards, speed, write }

const speedRounds = 10;
const speedSeconds = 6;

/// A word reduced to front/back for the current direction.
class _Card {
  final String front, back;
  final String backLang;
  const _Card(this.front, this.back, this.backLang);
}

class MemorizeScreen extends StatefulWidget {
  final String lessonId;
  const MemorizeScreen({super.key, required this.lessonId});
  @override
  State<MemorizeScreen> createState() => _MemorizeScreenState();
}

class _MemorizeScreenState extends State<MemorizeScreen> with LiveSync<MemorizeScreen> {
  Lesson? _lesson;
  _Game _game = _Game.cards;
  bool _targetFirst = true; // true: Türkçe → English
  int _round = 0; // bump to restart the current game

  @override
  void initState() {
    super.initState();
    context.read<VoiceClips>().load();
    _repo.addListener(_load);
    _load();
    onLive('game', (v) {
      _game = _Game.values.byName((v as List)[0] as String);
      _targetFirst = v[1] == true;
      _round = v[2] as int;
    });
  }

  late final _repo = context.read<ContentRepository>();
  bool _loaded = false, _offline = false;

  Future<void> _load() async {
    if (_lesson != null) return; // words don't change during a game
    Lesson? l;
    var offline = false;
    try {
      l = await _repo.lesson(widget.lessonId);
    } on ContentOffline {
      offline = true;
    }
    if (!mounted) return;
    setState(() {
      _lesson = l;
      _offline = offline;
      _loaded = true;
    });
  }

  @override
  void dispose() {
    _repo.removeListener(_load);
    super.dispose();
  }

  /// Opens a game (or turns the direction round) here and on the other side.
  void _open(_Game game, bool targetFirst) {
    setState(() {
      _game = game;
      _targetFirst = targetFirst;
      _round++;
    });
    sendLive('game', [game.name, targetFirst, _round]);
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final blocked = accessBlock(context);
    if (blocked != null) return AppShell(child: blocked);
    final lesson = _lesson;
    if (lesson == null && _offline) return const AppShell(child: PageBody(child: OfflineNotice()));
    if (lesson == null && _loaded) return AppShell(child: PageBody(child: Text(l.notFound)));
    if (lesson == null) {
      return const AppShell(child: Padding(padding: EdgeInsets.all(40), child: Center(child: CircularProgressIndicator())));
    }
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final target = cfg.targetLanguageCode;
    final meaningLang = lang == target ? 'en' : lang;
    final targetName = tx(cfg.targetLanguageName, target);
    final meaningName = meaningLang == 'en' ? 'English' : (cfg.uiLanguages.where((u) => u.code == meaningLang).firstOrNull?.label ?? meaningLang);

    final cards = [
      for (final w in lesson.words)
        _targetFirst
            ? _Card(tx(w[target], target), tx(w[meaningLang] ?? w['en'], meaningLang), meaningLang)
            : _Card(tx(w[meaningLang] ?? w['en'], meaningLang), tx(w[target], target), target),
    ];
    final vocabIndex = lesson.sections.indexWhere((s) => s.type == 'vocabulary');
    final phone = Breakpoints.isPhone(context);

    Widget modeCard(_Game g, IconData icon, String title, String sub) {
      final selected = _game == g;
      return Panel(
        borderColor: selected ? context.c.accent : null,
        padding: EdgeInsets.all(phone ? 12 : 16),
        onTap: () => _open(g, _targetFirst),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Container(
            padding: const EdgeInsets.all(6),
            decoration: BoxDecoration(
                color: selected ? context.c.accent : context.c.surface2, borderRadius: BorderRadius.circular(8)),
            child: Icon(icon, size: 18, color: selected ? context.c.onAccent : context.c.accent),
          ),
          const SizedBox(height: 10),
          Text(title, style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
          if (!phone) Text(sub, style: TextStyle(color: context.c.muted, fontSize: 13)),
        ]),
      );
    }

    return AppShell(
      child: PageBody(
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Breadcrumbs([
            (l.home, () => context.go('/')),
            (l.lessonN(lesson.number), () => context.go('/lesson/${lesson.id}')),
            (l.memorizeWords, null),
          ]),
          const SizedBox(height: 14),
          Wrap(alignment: WrapAlignment.spaceBetween, crossAxisAlignment: WrapCrossAlignment.end, runSpacing: 10, children: [
            Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisSize: MainAxisSize.min, children: [
              Text(l.memorizeWords, style: Theme.of(context).textTheme.displaySmall),
              Text(l.memorizeSubtitle(cards.length, '${l.lessonN(lesson.number)}: ${tx(lesson.title, target)}'),
                  style: TextStyle(color: context.c.muted, fontSize: 16)),
            ]),
            OutlinedButton(
              onPressed: () => context.go('/lesson/${lesson.id}?s=${max(0, vocabIndex)}'),
              child: Text('← ${l.backToWords}'),
            ),
          ]),
          const SizedBox(height: 20),
          Row(children: [
            Expanded(child: modeCard(_Game.cards, Icons.style_outlined, l.reviewCards, l.reviewCardsSub)),
            const SizedBox(width: 10),
            Expanded(child: modeCard(_Game.speed, Icons.timer_outlined, l.speedGame, l.speedGameSub)),
            const SizedBox(width: 10),
            Expanded(child: modeCard(_Game.write, Icons.edit_outlined, l.writeIt, l.writeItSub)),
          ]),
          const SizedBox(height: 14),
          Wrap(crossAxisAlignment: WrapCrossAlignment.center, spacing: 10, children: [
            Text(l.direction, style: TextStyle(color: context.c.muted)),
            PillToggle<bool>(
              options: [(true, '$targetName → $meaningName'), (false, '$meaningName → $targetName')],
              value: _targetFirst,
              onChanged: (v) => _open(_game, v),
            ),
          ]),
          const SizedBox(height: 16),
          Panel(
            padding: EdgeInsets.all(phone ? 16 : 28),
            child: cards.isEmpty
                ? Text(l.noLessonsYet)
                : switch (_game) {
                    _Game.cards => LiveScope(
                        key: ValueKey('c$_round'),
                        id: 'words/${lesson.id}/cards$_round',
                        child: _CardsGame(cards: cards, frontLabel: _targetFirst ? targetName : meaningName),
                      ),
                    _Game.speed => _SpeedGame(key: ValueKey('s$_round'), cards: cards),
                    _Game.write => LiveScope(
                        key: ValueKey('w$_round'),
                        id: 'words/${lesson.id}/write$_round',
                        child: _WriteGame(cards: cards, typeInTarget: !_targetFirst),
                      ),
                  },
          ),
        ]),
      ),
    );
  }
}

// ------------------------------------------------------------ review cards
class _CardsGame extends StatefulWidget {
  final List<_Card> cards;
  final String frontLabel;
  const _CardsGame({required this.cards, required this.frontLabel});
  @override
  State<_CardsGame> createState() => _CardsGameState();
}

class _CardsGameState extends State<_CardsGame> with LiveSync<_CardsGame> {
  late List<_Card> _deck = List.of(widget.cards);
  int _i = 0;
  int _shuffles = 0;
  bool _flipped = false;

  @override
  void initState() {
    super.initState();
    onLive('card', (v) => _show((v as List)[0] as int, v[1] == true, v[2] as int));
  }

  void _show(int i, bool flipped, int shuffles) {
    if (shuffles != _shuffles) _deck = mix(widget.cards, shuffles);
    _shuffles = shuffles;
    _i = i % _deck.length;
    _flipped = flipped;
  }

  void _set(int i, bool flipped, [int? shuffles]) {
    setState(() => _show(i, flipped, shuffles ?? _shuffles));
    sendLive('card', [_i, _flipped, _shuffles]);
  }

  void _go(int d) => _set((_i + d + _deck.length) % _deck.length, false);

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final card = _deck[_i];
    final voice = context.watch<VoiceClips>();
    final targetBack = card.backLang == context.read<AppConfig>().targetLanguageCode;
    return Column(children: [
      GestureDetector(
        onTap: () => _set(_i, !_flipped),
        child: AnimatedSwitcher(
          duration: const Duration(milliseconds: 220),
          transitionBuilder: (child, a) => ScaleTransition(scale: Tween(begin: 0.96, end: 1.0).animate(a), child: FadeTransition(opacity: a, child: child)),
          child: Container(
            key: ValueKey('$_i$_flipped'),
            constraints: const BoxConstraints(maxWidth: 620, minHeight: 260),
            width: double.infinity,
            padding: const EdgeInsets.all(24),
            decoration: BoxDecoration(
              color: _flipped ? c.accentSoft : c.surface,
              border: Border.all(color: _flipped ? c.accent : c.line),
              borderRadius: BorderRadius.circular(18),
            ),
            child: Column(mainAxisAlignment: MainAxisAlignment.center, mainAxisSize: MainAxisSize.min, children: [
              if (!_flipped)
                Text(widget.frontLabel.toUpperCase(),
                    style: TextStyle(fontSize: 11, letterSpacing: 1.2, fontWeight: FontWeight.w700, color: c.muted)),
              const SizedBox(height: 10),
              Text(_flipped ? card.back : card.front,
                  textAlign: TextAlign.center, style: Theme.of(context).textTheme.headlineMedium),
              const SizedBox(height: 10),
              if (!_flipped) Text(l.tapToFlip, style: TextStyle(color: c.muted, fontSize: 13)),
              if (_flipped) Text(card.front, style: TextStyle(color: c.muted)),
              // The word can be heard once its Turkish side shows.
              if (voice.word(targetBack ? card.back : card.front) case final url when url.isNotEmpty && (_flipped || !targetBack))
                PlayButton(key: ValueKey(url), url: url, id: 'say$url'),
            ]),
          ),
        ),
      ),
      const SizedBox(height: 16),
      Row(mainAxisAlignment: MainAxisAlignment.center, children: [
        IconButton.outlined(onPressed: () => _go(-1), icon: const Icon(Icons.chevron_left), tooltip: l.previous),
        const SizedBox(width: 14),
        Text('${_i + 1} / ${_deck.length}', style: const TextStyle(fontWeight: FontWeight.w600)),
        const SizedBox(width: 14),
        IconButton.outlined(onPressed: () => _go(1), icon: const Icon(Icons.chevron_right), tooltip: l.next),
        const SizedBox(width: 20),
        TextButton.icon(
          icon: const Icon(Icons.shuffle, size: 18),
          label: Text(l.shuffle),
          onPressed: () => _set(0, false, _shuffles + 1),
        ),
      ]),
    ]);
  }
}

// --------------------------------------------------------------- speed game
class _SpeedGame extends StatefulWidget {
  final List<_Card> cards;
  const _SpeedGame({super.key, required this.cards});
  @override
  State<_SpeedGame> createState() => _SpeedGameState();
}

class _SpeedGameState extends State<_SpeedGame> with SingleTickerProviderStateMixin {
  final _rnd = Random();
  late final AnimationController _timer =
      AnimationController(vsync: this, duration: const Duration(seconds: speedSeconds))
        ..addStatusListener((s) {
          if (s == AnimationStatus.completed && _picked == null) _answer(-1);
        });
  bool _started = false;
  List<int> _queue = [];
  int _n = 0, _score = 0;
  List<int> _options = [];
  int? _picked; // -1 = time ran out
  final List<int> _missed = [];
  Timer? _advance;

  @override
  void dispose() {
    _timer.dispose();
    _advance?.cancel();
    super.dispose();
  }

  void _start() {
    setState(() {
      _started = true;
      _queue = (List.generate(widget.cards.length, (i) => i)..shuffle(_rnd)).take(speedRounds).toList();
      _n = 0;
      _score = 0;
      _missed.clear();
    });
    _nextWord();
  }

  void _nextWord() {
    if (_n >= _queue.length) return setState(() {});
    final correct = _queue[_n];
    final others = (List.generate(widget.cards.length, (i) => i)..remove(correct)..shuffle(_rnd)).take(3);
    setState(() {
      _options = [correct, ...others]..shuffle(_rnd);
      _picked = null;
    });
    _timer.forward(from: 0);
  }

  void _answer(int i) {
    if (_picked != null) return;
    _timer.stop();
    final correct = _queue[_n];
    setState(() {
      _picked = i;
      if (i == correct) {
        _score++;
      } else {
        _missed.add(correct);
      }
    });
    _advance = Timer(Duration(milliseconds: i == -1 ? 1400 : 900), () {
      if (!mounted) return;
      _n++;
      _nextWord();
    });
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    if (!_started) {
      return _StartCard(
        title: l.speedGame,
        text: l.speedGameSub,
        button: l.start,
        onStart: _start,
      );
    }
    if (_n >= _queue.length) {
      return _EndCard(score: _score, total: _queue.length, missed: _missed.toSet().map((i) => widget.cards[i]).toList(), onAgain: _start);
    }
    final card = widget.cards[_queue[_n]];
    final phone = Breakpoints.isPhone(context);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Row(children: [
        Text('${_n + 1} / ${_queue.length}', style: TextStyle(color: c.muted)),
        const Spacer(),
        Text('$_score', style: TextStyle(color: c.accent, fontWeight: FontWeight.w700)),
      ]),
      const SizedBox(height: 8),
      AnimatedBuilder(
        animation: _timer,
        builder: (_, _) => ClipRRect(
          borderRadius: BorderRadius.circular(99),
          child: LinearProgressIndicator(value: 1 - _timer.value, minHeight: 6, color: c.accent, backgroundColor: c.surface2),
        ),
      ),
      const SizedBox(height: 28),
      Text(card.front, textAlign: TextAlign.center, style: Theme.of(context).textTheme.headlineMedium),
      const SizedBox(height: 28),
      GridView.count(
        shrinkWrap: true,
        physics: const NeverScrollableScrollPhysics(),
        crossAxisCount: phone ? 1 : 2,
        childAspectRatio: phone ? 6 : 5,
        mainAxisSpacing: 10,
        crossAxisSpacing: 10,
        children: [
          for (final o in _options)
            Builder(builder: (context) {
              final correct = _queue[_n];
              final right = _picked != null && o == correct;
              final wrong = _picked == o && o != correct;
              return InkWell(
                borderRadius: BorderRadius.circular(12),
                onTap: _picked == null ? () => _answer(o) : null,
                child: Container(
                  alignment: Alignment.center,
                  padding: const EdgeInsets.symmetric(horizontal: 12),
                  decoration: BoxDecoration(
                    color: right ? c.good.withValues(alpha: 0.14) : wrong ? c.bad.withValues(alpha: 0.14) : c.surface,
                    border: Border.all(color: right ? c.good : wrong ? c.bad : c.line, width: 1.5),
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: Text(widget.cards[o].back, textAlign: TextAlign.center, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w500)),
                ),
              );
            }),
        ],
      ),
      if (_picked == -1) ...[
        const SizedBox(height: 12),
        Text(l.timeUp, textAlign: TextAlign.center, style: TextStyle(color: c.bad, fontWeight: FontWeight.w700)),
      ],
    ]);
  }
}

// ------------------------------------------------------------------ write it
class _WriteGame extends StatefulWidget {
  final List<_Card> cards;
  final bool typeInTarget; // show special-letter buttons
  const _WriteGame({required this.cards, required this.typeInTarget});
  @override
  State<_WriteGame> createState() => _WriteGameState();
}

class _WriteGameState extends State<_WriteGame> with LiveSync<_WriteGame> {
  final _ctrl = TextEditingController();
  late List<int> _queue;
  int _n = 0, _score = 0;
  AnswerResult? _result;
  bool _triedWrong = false;
  bool _shown = false;
  final List<int> _missed = [];

  /// After an answer the text box is locked, so the Next button takes the
  /// keyboard focus: pressing Enter again goes to the next word.
  final _nextFocus = FocusNode();

  void _focusNext() => WidgetsBinding.instance.addPostFrameCallback((_) {
        if (mounted && _finishedWord) _nextFocus.requestFocus();
      });

  /// Which run this is; the word order of a live lesson depends on it.
  int _run = 0;

  @override
  void initState() {
    super.initState();
    _restart(0);
    onLive('typed', (v) => showLiveText(_ctrl, v));
    onLive('state', _takeState);
  }

  /// The whole state travels after each step, so the screens can't drift.
  void _share() {
    cancelLiveTyping();
    sendLive('state', {
      'run': _run,
      'n': _n,
      'score': _score,
      'missed': _missed,
      'result': _result?.name,
      'tried': _triedWrong,
      'shown': _shown,
      'text': _ctrl.text,
    });
  }

  void _takeState(dynamic v) {
    final m = v as Map;
    if (m['run'] != _run) _restart(m['run'] as int);
    if (m['n'] != _n) _resetWord();
    _n = m['n'] as int;
    _score = m['score'] as int;
    _missed
      ..clear()
      ..addAll((m['missed'] as List).cast<int>());
    _result = AnswerResult.values.asNameMap()[m['result']];
    _triedWrong = m['tried'] == true;
    _shown = m['shown'] == true;
    showLiveText(_ctrl, m['text']);
  }

  void _restart(int run) {
    _run = run;
    _queue = mixed(widget.cards.length, run);
    _n = 0;
    _score = 0;
    _missed.clear();
    _resetWord();
  }

  void _resetWord() {
    _ctrl.clear();
    _result = null;
    _triedWrong = false;
    _shown = false;
  }

  @override
  void dispose() {
    _ctrl.dispose();
    _nextFocus.dispose();
    super.dispose();
  }

  void _check() {
    final cfg = context.read<AppConfig>();
    final card = widget.cards[_queue[_n]];
    final r = checkTypedAnswer(_ctrl.text, card.back, card.backLang, cfg.letterFold);
    if (r == AnswerResult.empty) return;
    setState(() {
      if (r == AnswerResult.wrong) {
        // First miss counts as missed; the student may try once more.
        if (!_triedWrong) _missed.add(_queue[_n]);
        _triedWrong = true;
      } else if (!_triedWrong) {
        _score++;
      }
      _result = r;
    });
    _share();
    _focusNext();
  }

  bool get _finishedWord => _shown || _result == AnswerResult.correct || _result == AnswerResult.almost;

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    if (_n >= _queue.length) {
      return _EndCard(
        score: _score,
        total: _queue.length,
        missed: _missed.toSet().map((i) => widget.cards[i]).toList(),
        onAgain: () {
          setState(() => _restart(_run + 1));
          _share();
        },
      );
    }
    final card = widget.cards[_queue[_n]];
    final fb = switch (_result) {
      AnswerResult.correct => (l.correct, c.good),
      AnswerResult.almost => ('${l.almost} ${card.back}', c.good),
      AnswerResult.wrong => ('${l.notQuite} ${l.tryAgain}.', c.bad),
      _ => null,
    };
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Row(children: [
        Text('${_n + 1} / ${_queue.length}', style: TextStyle(color: c.muted)),
        const Spacer(),
        Text('$_score', style: TextStyle(color: c.accent, fontWeight: FontWeight.w700)),
      ]),
      const SizedBox(height: 20),
      Text(card.front, textAlign: TextAlign.center, style: Theme.of(context).textTheme.headlineMedium),
      const SizedBox(height: 20),
      Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 520),
          child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            LetterTextField(
              key: ValueKey(_n),
              controller: _ctrl,
              labelText: l.typeTheMeaning,
              autofocus: true,
              enabled: !_finishedWord,
              showLetters: widget.typeInTarget,
              onChanged: (_) => sendLiveTyping('typed', () => _ctrl.text),
              onSubmitted: (_) => _finishedWord ? _next() : _check(),
            ),
            if (fb != null) ...[
              const SizedBox(height: 10),
              Text(fb.$1, style: TextStyle(color: fb.$2, fontWeight: FontWeight.w600)),
            ],
            if (_shown) ...[
              const SizedBox(height: 10),
              Text(l.answerWas(card.back), style: TextStyle(color: c.bad, fontWeight: FontWeight.w600)),
            ],
            const SizedBox(height: 14),
            Wrap(spacing: 10, runSpacing: 10, children: [
              if (_finishedWord)
                FilledButton(focusNode: _nextFocus, autofocus: true, onPressed: _next, child: Text('${l.next} →'))
              else ...[
                FilledButton(onPressed: _check, child: Text(l.check)),
                OutlinedButton(
                  onPressed: () {
                    setState(() {
                      if (!_triedWrong) _missed.add(_queue[_n]);
                      _shown = true;
                    });
                    _share();
                    _focusNext();
                  },
                  child: Text(l.showAnswer),
                ),
              ],
            ]),
          ]),
        ),
      ),
    ]);
  }

  void _next() {
    setState(() {
      _n++;
      _resetWord();
    });
    _share();
  }
}

// --------------------------------------------------------- start / end cards
class _StartCard extends StatelessWidget {
  final String title, text, button;
  final VoidCallback onStart;
  const _StartCard({required this.title, required this.text, required this.button, required this.onStart});

  @override
  Widget build(BuildContext context) => Padding(
        padding: const EdgeInsets.symmetric(vertical: 30),
        child: Column(children: [
          Text(title, style: Theme.of(context).textTheme.headlineSmall),
          const SizedBox(height: 8),
          Text('$text · $speedRounds × ${speedSeconds}s', textAlign: TextAlign.center, style: TextStyle(color: context.c.muted)),
          const SizedBox(height: 20),
          FilledButton(onPressed: onStart, child: Text(button)),
        ]),
      );
}

class _EndCard extends StatelessWidget {
  final int score, total;
  final List<_Card> missed;
  final VoidCallback onAgain;
  const _EndCard({required this.score, required this.total, required this.missed, required this.onAgain});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 20),
      child: Column(children: [
        Text('$score / $total', style: Theme.of(context).textTheme.displaySmall?.copyWith(color: c.accent)),
        const SizedBox(height: 6),
        Text(score == total ? l.wellDone : l.yourScore(score, total), style: Theme.of(context).textTheme.titleLarge),
        if (missed.isNotEmpty) ...[
          const SizedBox(height: 18),
          ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 480),
            child: Column(children: [
              for (final m in missed)
                Container(
                  padding: const EdgeInsets.symmetric(vertical: 8),
                  decoration: BoxDecoration(border: Border(bottom: BorderSide(color: c.line))),
                  child: Row(children: [
                    Expanded(child: Text(m.front, style: const TextStyle(fontWeight: FontWeight.w700))),
                    Expanded(child: Text(m.back, style: TextStyle(color: c.muted))),
                  ]),
                ),
            ]),
          ),
        ],
        const SizedBox(height: 20),
        FilledButton(onPressed: onAgain, child: Text(l.playAgain)),
      ]),
    );
  }
}
