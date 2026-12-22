// Matching: tap an item on the left, then its partner on the right.
// Content: "pairs": [["left", "right"], ...]. The right column is shuffled.

import 'package:flutter/material.dart';

import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../theme/app_theme.dart';
import '../widgets/live_sync.dart';

class MatchingSection extends StatefulWidget {
  final Section section;
  const MatchingSection({super.key, required this.section});
  @override
  State<MatchingSection> createState() => _MatchingSectionState();
}

class _MatchingSectionState extends State<MatchingSection> with LiveSync<MatchingSection> {
  late List<List<String>> _pairs;
  late List<int> _rightOrder;
  int? _selectedLeft;
  final Set<int> _matched = {};
  int? _wrongRight;
  int _round = 0;

  @override
  void initState() {
    super.initState();
    _setup();
    onLive('left', (v) => _pickLeft(v as int));
    onLive('right', (v) {
      // Both picks travel, so a missed "left" can't change the result.
      _selectedLeft = (v as List)[0] as int;
      _pickRight(v[1] as int);
    });
    onLive('again', (v) => _again(v as int));
  }

  void _again(int round) {
    _round = round;
    _setup();
  }

  void _setup() {
    _pairs = [for (final p in widget.section.list('pairs')) [for (final x in p as List) '$x']];
    _rightOrder = mixed(_pairs.length, _round);
    _matched.clear();
    _selectedLeft = null;
    _wrongRight = null;
  }

  void _pickLeft(int i) {
    _selectedLeft = i;
    _wrongRight = null;
  }

  void _pickRight(int pairIndex) {
    if (pairIndex == _selectedLeft) {
      _matched.add(pairIndex);
      _selectedLeft = null;
      _wrongRight = null;
    } else {
      _wrongRight = pairIndex;
    }
  }

  void _tapRight(int pairIndex) {
    if (_selectedLeft == null || _matched.contains(pairIndex)) return;
    final pick = [_selectedLeft, pairIndex];
    setState(() => _pickRight(pairIndex));
    sendLive('right', pick);
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;

    Widget tile(String text, {required bool selected, required bool done, required bool wrong, VoidCallback? onTap}) {
      final border = done ? c.good : wrong ? c.bad : selected ? c.accent : c.line;
      return Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: InkWell(
          borderRadius: BorderRadius.circular(12),
          onTap: done ? null : onTap,
          child: Container(
            constraints: const BoxConstraints(minHeight: 48),
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
            alignment: AlignmentDirectional.centerStart,
            decoration: BoxDecoration(
              color: done ? c.good.withValues(alpha: 0.12) : selected ? c.accentSoft : c.surface,
              border: Border.all(color: border, width: 1.5),
              borderRadius: BorderRadius.circular(12),
            ),
            child: Text(text, style: TextStyle(fontSize: 16, color: done ? c.muted : c.ink)),
          ),
        ),
      );
    }

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(l.matchPairs, style: TextStyle(color: c.muted)),
      const SizedBox(height: 12),
      Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Expanded(
          child: Column(children: [
            for (var i = 0; i < _pairs.length; i++)
              tile(_pairs[i][0],
                  selected: _selectedLeft == i,
                  done: _matched.contains(i),
                  wrong: false,
                  onTap: () {
                    setState(() => _pickLeft(i));
                    sendLive('left', i);
                  }),
          ]),
        ),
        const SizedBox(width: 12),
        Expanded(
          child: Column(children: [
            for (final j in _rightOrder)
              tile(_pairs[j].length > 1 ? _pairs[j][1] : '',
                  selected: false, done: _matched.contains(j), wrong: _wrongRight == j, onTap: () => _tapRight(j)),
          ]),
        ),
      ]),
      if (_matched.length == _pairs.length && _pairs.isNotEmpty)
        Row(children: [
          Icon(Icons.celebration_outlined, color: c.good),
          const SizedBox(width: 8),
          Text(l.allMatched, style: TextStyle(color: c.good, fontWeight: FontWeight.w700)),
          const Spacer(),
          TextButton(
            onPressed: () {
              setState(() => _again(_round + 1));
              sendLive('again', _round);
            },
            child: Text(l.playAgain),
          ),
        ]),
    ]);
  }
}
