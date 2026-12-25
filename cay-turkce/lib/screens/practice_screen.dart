// Grammar practice: short rounds of about 10 questions for one grammar
// topic (a lesson's grammar section) or for a whole level ("mixed").
//
// The questions come from the section's "practice" list. Each item is one
// sentence with the gap in curly brackets plus wrong options:
//   {"tr": "Her gece {okurum}.", "en": "I read every night.", "wrong": ["okursun", "okur"]}
// One round goes from easy to harder:
//   1. pick the word (answer + wrong options),
//   2. type the word (special letters matter: a wrong ı/i is a mistake),
//   3. put the words of a sentence in order.
// Questions answered wrongly come back once at the end. The best score is
// saved on the device (AppState.practiceBest) and shown on the Grammar list.

import 'dart:math';

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../data/content_repository.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/answer_check.dart';
import '../utils/localized.dart';
import '../widgets/access_gate.dart';
import '../widgets/app_shell.dart';
import '../widgets/common.dart';
import '../widgets/offline_notice.dart';
import '../widgets/letter_text_field.dart';
import '../widgets/live_sync.dart';
import 'grammar_screen.dart';

/// One practice sentence with one gap.
class PracticeItem {
  final String before, answer, after, en, topic;
  final List<String> wrong;
  const PracticeItem(this.before, this.answer, this.after, this.en, this.topic, this.wrong);

  String get sentence => '$before$answer$after';

  /// Table drills ("oku- · ben → {okurum}") are not real sentences.
  bool get isDrill => before.contains('→');

  /// Words for "put in order", or null when the sentence doesn't suit.
  List<String>? get orderWords {
    if (isDrill) return null;
    final w = sentence.trim().split(RegExp(r'\s+'));
    if (w.length < 3 || w.length > 8 || sentence.contains('"') || sentence.contains('…')) return null;
    return w;
  }

  static final _gap = RegExp(r'\{([^}]*)\}');

  static PracticeItem? parse(dynamic raw, String target, String topic) {
    if (raw is! Map) return null;
    final t = (raw[target] ?? '').toString();
    final m = _gap.firstMatch(t);
    if (m == null || m.group(1)!.trim().isEmpty) return null;
    return PracticeItem(
      t.substring(0, m.start),
      m.group(1)!.trim(),
      t.substring(m.end),
      (raw['en'] ?? '').toString(),
      topic,
      [for (final w in (raw['wrong'] as List? ?? const [])) w.toString()]..removeWhere((w) => w.trim().isEmpty),
    );
  }
}

/// Practice key for a topic: "lessonId#sectionIndex", or "level:B1".
String practiceKey(String lessonId, int sectionIndex) => '$lessonId#$sectionIndex';

enum _Kind { pick, type, order }

class _Q {
  final PracticeItem item;
  final _Kind kind;
  final bool retry;
  const _Q(this.item, this.kind, {this.retry = false});
}

/// Builds one round: easy questions first.
/// [items] come in the order they should be picked.
List<_Q> _buildRound(List<PracticeItem> items, {int size = 10}) {
  final n = min(size, items.length);
  var needOrder = (n * .3).round(), needType = (n * .3).round();
  var needPick = n - needOrder - needType;
  final out = <_Q>[];
  for (final it in items.take(n)) {
    _Kind k;
    if (needPick > 0 && it.wrong.isNotEmpty) {
      k = _Kind.pick;
      needPick--;
    } else if (needOrder > 0 && it.orderWords != null) {
      k = _Kind.order;
      needOrder--;
    } else if (needType > 0) {
      k = _Kind.type;
      needType--;
    } else {
      k = it.wrong.isNotEmpty ? _Kind.pick : _Kind.type;
    }
    out.add(_Q(it, k));
  }
  out.sort((a, b) => a.kind.index.compareTo(b.kind.index));
  return out;
}

/// Practice for one topic (lessonId + sectionIndex) or a whole level.
class PracticeScreen extends StatelessWidget {
  final String? lessonId;
  final int sectionIndex;
  final String? level;
  /// Opened from a lesson: where "Back" goes (a /lesson/… path).
  final String? back;
  const PracticeScreen.topic({super.key, required String this.lessonId, required this.sectionIndex, this.back})
      : level = null;
  const PracticeScreen.level({super.key, required String this.level})
      : lessonId = null,
        sectionIndex = 0,
        back = null;

  String get key_ => level != null ? 'level:$level' : practiceKey(lessonId!, sectionIndex);

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final blocked = accessBlock(context);
    if (blocked != null) return AppShell(child: blocked);
    final cfg = context.read<AppConfig>();
    final repo = context.watch<ContentRepository>();
    final lang = context.select<AppState, String>((s) => s.uiLang);

    return AppShell(
      child: PageBody(
        maxWidth: 760,
        child: FutureBuilder<List<GrammarTopic>>(
          future: GrammarIndex.load(repo, cfg),
          builder: (context, snap) {
            if (snap.error is ContentOffline && snap.data == null) return const OfflineNotice();
            if (snap.data == null) {
              return const Padding(padding: EdgeInsets.all(40), child: Center(child: CircularProgressIndicator()));
            }
            // One entry per grammar section (topics are per point).
            final seen = <String>{};
            final pool = <PracticeItem>[];
            String title = '';
            String? lvl = level;
            for (final t in snap.data!) {
              final k = practiceKey(t.lesson.id, t.sectionIndex);
              final match = level != null ? t.level == level : k == key_;
              if (!match || !seen.add(k)) continue;
              final sec = t.lesson.sections[t.sectionIndex];
              final topic = tx(sec.title, lang);
              if (level == null) {
                title = topic;
                lvl = t.level;
              }
              for (final raw in sec.list('practice')) {
                final it = PracticeItem.parse(raw, cfg.targetLanguageCode, topic);
                if (it != null) pool.add(it);
              }
            }
            if (level != null) title = l.mixedPracticeLevel(level!);
            final fromLesson = back != null && back!.startsWith('/lesson/') ? back : null;
            return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              Breadcrumbs([
                (l.home, () => context.go('/')),
                if (fromLesson != null)
                  (l.backToLesson, () => context.go(fromLesson))
                else
                  (l.grammarTab, () => context.go(lvl == null ? '/grammar' : '/grammar?level=$lvl')),
                (l.practice, null),
              ]),
              const SizedBox(height: 14),
              Row(children: [
                if (lvl != null) ...[LevelBadge(lvl), const SizedBox(width: 10)],
                Expanded(child: Text(title, style: Theme.of(context).textTheme.headlineSmall)),
              ]),
              const SizedBox(height: 18),
              if (pool.isEmpty)
                Panel(child: Text(l.practiceNone))
              else
                _PracticeRun(key: ValueKey(key_), pool: pool, saveKey: key_,
                    backTo: fromLesson ?? (lvl == null ? '/grammar' : '/grammar?level=$lvl'),
                    backLabel: fromLesson != null ? l.backToLesson : null),
            ]);
          },
        ),
      ),
    );
  }
}

class _PracticeRun extends StatefulWidget {
  final List<PracticeItem> pool;
  final String saveKey;
  final String backTo;
  final String? backLabel;
  const _PracticeRun({super.key, required this.pool, required this.saveKey, required this.backTo, this.backLabel});
  @override
  State<_PracticeRun> createState() => _PracticeRunState();
}

class _PracticeRunState extends State<_PracticeRun> with LiveSync<_PracticeRun> {
  int _round = 0;
  late List<_Q> _queue;
  int _n = 0, _score = 0, _firstTotal = 0;
  final List<_Q> _missed = [];
  bool _retried = false;

  // State of the current question.
  bool? _right; // null = not answered yet
  bool _almost = false;
  String? _picked;
  late List<String> _options;
  final _ctrl = TextEditingController();
  final List<int> _tapped = [];
  late List<String> _tiles;

  @override
  void initState() {
    super.initState();
    _restart(0);
    onLive('typed', (v) => showLiveText(_ctrl, v));
    onLive('state', _takeState);
  }

  /// Live lesson: the whole state travels after each step.
  void _share() {
    cancelLiveTyping();
    sendLive('state', {
      'round': _round,
      'n': _n,
      'score': _score,
      'missed': [for (final q in _missed) _queue.indexOf(q)],
      'retried': _retried,
      'right': _right,
      'almost': _almost,
      'picked': _picked,
      'tapped': _tapped,
      'text': _ctrl.text,
    });
  }

  void _takeState(dynamic v) {
    final m = v as Map;
    if (m['round'] != _round) _restart(m['round'] as int);
    _missed
      ..clear()
      ..addAll([for (final i in m['missed'] as List) _queue[i as int]]);
    if (m['retried'] == true) _retry();
    if (m['n'] != _n) {
      _n = m['n'] as int;
      _prepare();
    }
    _score = m['score'] as int;
    _right = m['right'] as bool?;
    _almost = m['almost'] == true;
    _picked = m['picked'] as String?;
    _tapped
      ..clear()
      ..addAll((m['tapped'] as List).cast<int>());
    showLiveText(_ctrl, m['text']);
    if (_n >= _queue.length) _save();
  }

  /// Missed questions come once more at the end.
  void _retry() {
    if (_retried) return;
    _retried = true;
    _queue.addAll([for (final m in _missed) _Q(m.item, m.kind, retry: true)]);
  }

  void _save() {
    // After the frame: this may run while the screen is being built.
    final state = context.read<AppState>();
    final percent = (_score * 100 / max(1, _firstTotal)).round();
    WidgetsBinding.instance.addPostFrameCallback((_) => state.savePractice(widget.saveKey, percent));
  }

  @override
  void dispose() {
    _ctrl.dispose();
    super.dispose();
  }

  void _restart(int round) {
    _round = round;
    _queue = _buildRound(mix(widget.pool, round));
    _firstTotal = _queue.length;
    _n = 0;
    _score = 0;
    _missed.clear();
    _retried = false;
    _prepare();
  }

  void _prepare() {
    _right = null;
    _almost = false;
    _picked = null;
    _ctrl.clear();
    _tapped.clear();
    if (_n >= _queue.length) return;
    final q = _queue[_n];
    _options = mix([q.item.answer, ...q.item.wrong], '$_round o$_n');
    _tiles = mix([...?q.item.orderWords], '$_round t$_n');
    // Don't start with the tiles already in order.
    if (_tiles.length > 2 && _tiles.join(' ') == q.item.orderWords!.join(' ')) {
      _tiles = [..._tiles.skip(1), _tiles.first];
    }
  }

  void _answer(bool right, {bool almost = false}) {
    final q = _queue[_n];
    setState(() {
      _right = right;
      _almost = almost;
      if (!q.retry) {
        if (right) {
          _score++;
        } else {
          _missed.add(q);
        }
      }
    });
    _share();
  }

  void _next() {
    setState(() {
      _n++;
      if (_n >= _queue.length && _missed.isNotEmpty) _retry();
      if (_n >= _queue.length) _save();
      _prepare();
    });
    _share();
  }

  String _norm(String s) => lowerFor(s, 'tr').replaceAll(RegExp(r'''[.,!?;:'’"“”…–-]'''), ' ').replaceAll(RegExp(r'\s+'), ' ').trim();

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    if (_n >= _queue.length) return _results(context);
    final q = _queue[_n];
    final firstRetry = q.retry && (_n == 0 || !_queue[_n - 1].retry);

    final Widget body = switch (q.kind) {
      _Kind.pick => _pick(context, q),
      _Kind.type => _type(context, q),
      _Kind.order => _order(context, q),
    };
    final shown = q.retry ? _queue.length : _firstTotal;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Row(children: [
        Expanded(
          child: ClipRRect(
            borderRadius: BorderRadius.circular(99),
            child: LinearProgressIndicator(
              value: (_n + (_right == null ? 0 : 1)) / shown,
              minHeight: 8,
              backgroundColor: c.surface2,
              color: c.accent,
            ),
          ),
        ),
        const SizedBox(width: 12),
        Text('${min(_n + 1, shown)} / $shown', style: TextStyle(color: c.muted, fontSize: 13)),
      ]),
      const SizedBox(height: 16),
      if (firstRetry) ...[
        Text(l.practiceRetryNote, style: TextStyle(color: c.accent, fontWeight: FontWeight.w600)),
        const SizedBox(height: 10),
      ],
      Panel(
        padding: const EdgeInsets.all(22),
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Text(
            switch (q.kind) { _Kind.pick => l.practicePick, _Kind.type => l.practiceType, _Kind.order => l.putInOrder },
            style: TextStyle(color: c.muted, fontSize: 13, fontWeight: FontWeight.w600),
          ),
          const SizedBox(height: 12),
          body,
          if (_right != null) ...[const SizedBox(height: 16), _feedback(context, q)],
        ]),
      ),
      const SizedBox(height: 14),
      if (_right != null)
        Align(
          alignment: Alignment.centerRight,
          child: FilledButton.icon(
            autofocus: true,
            onPressed: _next,
            icon: const Icon(Icons.arrow_forward, size: 18),
            label: Text(l.next),
          ),
        ),
    ]);
  }

  /// The sentence with the gap drawn as a line (or filled in once answered).
  Widget _sentence(BuildContext context, PracticeItem it, {String? fill}) {
    final c = context.c;
    const size = 20.0;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text.rich(
        TextSpan(style: TextStyle(fontSize: size, height: 1.5, color: c.ink), children: [
          TextSpan(text: it.before),
          fill == null
              ? TextSpan(text: '  ______  ', style: TextStyle(color: c.accent, fontWeight: FontWeight.w700))
              : TextSpan(text: fill, style: TextStyle(color: c.accent, fontWeight: FontWeight.w800)),
          TextSpan(text: it.after),
        ]),
      ),
      if (it.en.isNotEmpty) ...[
        const SizedBox(height: 4),
        Text(it.en, style: TextStyle(color: c.muted, fontSize: 14)),
      ],
    ]);
  }

  Widget _pick(BuildContext context, _Q q) {
    final c = context.c;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      _sentence(context, q.item, fill: _right == null ? null : q.item.answer),
      const SizedBox(height: 16),
      Wrap(spacing: 10, runSpacing: 10, children: [
        for (final o in _options)
          Builder(builder: (context) {
            final isAnswer = o == q.item.answer;
            final done = _right != null;
            final color = done && isAnswer
                ? c.good
                : done && o == _picked
                    ? c.bad
                    : c.line;
            return OutlinedButton(
              style: OutlinedButton.styleFrom(
                minimumSize: const Size(64, 48),
                padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 12),
                side: BorderSide(color: color, width: done && (isAnswer || o == _picked) ? 2 : 1),
                foregroundColor: c.ink,
                textStyle: Theme.of(context).textTheme.labelLarge?.copyWith(fontSize: 17, fontWeight: FontWeight.w600),
              ),
              onPressed: done
                  ? null
                  : () {
                      _picked = o;
                      _answer(isAnswer);
                    },
              child: Text(o, style: TextStyle(color: c.ink)),
            );
          }),
      ]),
    ]);
  }

  Widget _type(BuildContext context, _Q q) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    void check() {
      if (_right != null) return;
      final r = checkTypedAnswer(_ctrl.text, q.item.answer, cfg.targetLanguageCode, cfg.letterFold);
      if (r == AnswerResult.empty) return;
      _answer(r == AnswerResult.correct, almost: r == AnswerResult.almost);
    }

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      _sentence(context, q.item, fill: _right == null ? null : q.item.answer),
      const SizedBox(height: 16),
      Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Expanded(
          child: LetterTextField(
            key: ValueKey('type$_n'),
            controller: _ctrl,
            autofocus: true,
            enabled: _right == null,
            hintText: l.practiceTypeHint,
            onChanged: (_) => sendLiveTyping('typed', () => _ctrl.text),
            onSubmitted: (_) => check(),
          ),
        ),
        const SizedBox(width: 10),
        if (_right == null) FilledButton(onPressed: check, child: Text(l.check)),
      ]),
    ]);
  }

  Widget _order(BuildContext context, _Q q) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final words = q.item.orderWords!;
    final built = [for (final i in _tapped) _tiles[i]];
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      if (q.item.en.isNotEmpty) Text(q.item.en, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w600)),
      const SizedBox(height: 14),
      Container(
        constraints: const BoxConstraints(minHeight: 56),
        padding: const EdgeInsets.symmetric(vertical: 8),
        decoration: BoxDecoration(border: Border(bottom: BorderSide(color: c.ink, width: 1.5))),
        child: Wrap(spacing: 8, runSpacing: 8, children: [
          for (var k = 0; k < _tapped.length; k++)
            ActionChip(
              label: Text(built[k], style: const TextStyle(fontSize: 16)),
              onPressed: _right != null
                  ? null
                  : () {
                      setState(() => _tapped.removeAt(k));
                      _share();
                    },
            ),
        ]),
      ),
      const SizedBox(height: 14),
      Wrap(spacing: 8, runSpacing: 8, children: [
        for (var i = 0; i < _tiles.length; i++)
          if (!_tapped.contains(i))
            ActionChip(
              label: Text(_tiles[i], style: const TextStyle(fontSize: 16)),
              onPressed: _right != null
                  ? null
                  : () {
                      setState(() => _tapped.add(i));
                      _share();
                    },
            ),
      ]),
      if (_right == null) ...[
        const SizedBox(height: 14),
        Align(
          alignment: Alignment.centerRight,
          child: FilledButton(
            onPressed: _tapped.length == words.length ? () => _answer(_norm(built.join(' ')) == _norm(words.join(' '))) : null,
            child: Text(l.check),
          ),
        ),
      ],
    ]);
  }

  Widget _feedback(BuildContext context, _Q q) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final right = _right!;
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: (right ? c.good : c.bad).withValues(alpha: .08),
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: (right ? c.good : c.bad).withValues(alpha: .4)),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Icon(right ? Icons.check_circle : Icons.cancel, color: right ? c.good : c.bad, size: 20),
          const SizedBox(width: 8),
          Expanded(
            child: Text(right ? l.correct : (_almost ? l.almost : l.notQuite),
                style: TextStyle(fontWeight: FontWeight.w700, color: right ? c.good : c.bad)),
          ),
        ]),
        if (!right || q.kind == _Kind.order) ...[
          const SizedBox(height: 6),
          Text(q.item.sentence, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w600)),
        ],
        const SizedBox(height: 4),
        Text(l.practiceTopic(q.item.topic), style: TextStyle(color: c.muted, fontSize: 13)),
      ]),
    );
  }

  Widget _results(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final pct = (_score * 100 / max(1, _firstTotal)).round();
    final stars = pct >= 90 ? 3 : pct >= 70 ? 2 : 1;
    return Panel(
      padding: const EdgeInsets.all(28),
      child: Column(children: [
        Row(mainAxisAlignment: MainAxisAlignment.center, children: [
          for (var i = 0; i < 3; i++) Icon(i < stars ? Icons.star_rounded : Icons.star_outline_rounded, color: c.accent, size: 44),
        ]),
        const SizedBox(height: 10),
        Text(l.practiceDone, style: Theme.of(context).textTheme.headlineSmall),
        const SizedBox(height: 6),
        Text(l.scoreOf(_score, _firstTotal), style: TextStyle(color: c.muted, fontSize: 16)),
        const SizedBox(height: 20),
        Wrap(alignment: WrapAlignment.center, spacing: 10, runSpacing: 10, children: [
          FilledButton.icon(
            onPressed: () {
              setState(() => _restart(_round + 1));
              _share();
            },
            icon: const Icon(Icons.refresh, size: 18),
            label: Text(l.practiceAgain),
          ),
          OutlinedButton.icon(
            onPressed: () => context.go(widget.backTo),
            icon: const Icon(Icons.menu_book_rounded, size: 18),
            label: Text(widget.backLabel ?? l.grammarTab),
          ),
        ]),
      ]),
    );
  }
}

/// Stars for a saved best score, or nothing.
class PracticeStars extends StatelessWidget {
  final int? best;
  const PracticeStars(this.best, {super.key});
  @override
  Widget build(BuildContext context) {
    if (best == null) return const SizedBox.shrink();
    final stars = best! >= 90 ? 3 : best! >= 70 ? 2 : 1;
    return Row(mainAxisSize: MainAxisSize.min, children: [
      for (var i = 0; i < 3; i++)
        Icon(i < stars ? Icons.star_rounded : Icons.star_outline_rounded, color: context.c.accent, size: 16),
    ]);
  }
}
