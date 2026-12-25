// Live lesson: repeats what one person does inside a block on the other
// screens. See data/live_service.dart for how actions travel.
//
//   class _CardsState extends State<Cards> with LiveSync<Cards> {
//     void initState() {
//       super.initState();
//       onLive('flip', (v) => _flipped = v == true);
//     }
//     void _flip() {
//       setState(() => _flipped = !_flipped);
//       sendLive('flip', _flipped);
//     }
//   }
//
// Keys only need to be unique inside one [LiveScope], which the lesson page
// puts around each section (and the word games around each game).

import 'dart:async';

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../data/live_service.dart';

class LiveScope extends InheritedWidget {
  final String id;
  const LiveScope({super.key, required this.id, required super.child});

  static String of(BuildContext context) => context.getInheritedWidgetOfExactType<LiveScope>()?.id ?? '';

  @override
  bool updateShouldNotify(LiveScope old) => old.id != id;
}

/// Puts a [LiveScope] around a block and starts it afresh when a live lesson
/// begins, so the tutor and the students begin from the same state.
class LiveBlock extends StatelessWidget {
  final String id;
  final Widget child;
  const LiveBlock({super.key, required this.id, required this.child});

  @override
  Widget build(BuildContext context) {
    final epoch = context.select<LiveService, int>((s) => s.epoch);
    return LiveScope(key: ValueKey('$id@$epoch'), id: id, child: child);
  }
}

mixin LiveSync<T extends StatefulWidget> on State<T> {
  late final LiveService live = context.read<LiveService>();
  late final String _scope = LiveScope.of(context);
  final List<VoidCallback> _stops = [];
  Timer? _typing;

  /// Runs [apply] inside setState when the other side sends [key]. Stops with
  /// the widget, or earlier through the returned function.
  VoidCallback onLive(String key, void Function(dynamic value) apply) {
    // Outside a lesson page (e.g. the editor's preview) nothing is shared.
    if (_scope.isEmpty) return () {};
    final stop = live.listen('$_scope|$key', (v) {
      if (!mounted) return;
      try {
        setState(() => apply(v));
      } catch (e) {
        debugPrint('live action $key: $e'); // from another app version
      }
    });
    _stops.add(stop);
    return stop;
  }

  void sendLive(String key, Object? value) {
    if (_scope.isNotEmpty) live.send('$_scope|$key', value);
  }

  /// For typed text: sends once the person pauses.
  void sendLiveTyping(String key, String Function() text) {
    _typing?.cancel();
    if (live.inLesson) _typing = Timer(const Duration(milliseconds: 350), () => sendLive(key, text()));
  }

  /// Drops a pause that is still running (the text was just submitted).
  void cancelLiveTyping() => _typing?.cancel();

  /// 0…n-1 in mixed order. During a lesson the order depends only on the
  /// block and [round], so it is the same on every screen.
  List<int> mixed(int n, [Object round = 0]) => mix(List.generate(n, (i) => i), round);

  List<E> mix<E>(Iterable<E> items, [Object round = 0]) {
    final list = items.toList();
    live.inLesson && _scope.isNotEmpty ? sameShuffle(list, '$_scope|$round') : list.shuffle();
    return list;
  }

  @override
  void dispose() {
    _typing?.cancel();
    for (final stop in _stops) {
      stop();
    }
    super.dispose();
  }
}

extension StableHash on String {
  /// A short id of a text that is the same on every device (String.hashCode
  /// is not).
  String get hashCodeStable => _hash(this).toRadixString(36);
}

int _hash(String s) {
  var h = 7;
  for (final c in s.codeUnits) {
    h = (h * 31 + c) % 2147483647;
  }
  return h;
}

/// Shuffles by [seed]: the same seed gives the same order on every device.
/// (Random(seed) may differ between the web and the phone app.)
void sameShuffle(List<Object?> list, String seed) {
  var h = _hash(seed);
  for (var i = list.length - 1; i > 0; i--) {
    h = (h * 16807 + 11) % 2147483647; // stays below 2^53, exact in browsers
    final j = h % (i + 1);
    final x = list[i];
    list[i] = list[j];
    list[j] = x;
  }
}

/// Shows [text] sent by the other side in a text box, cursor at the end.
void showLiveText(TextEditingController c, dynamic text) {
  final t = '$text';
  if (c.text != t) c.value = TextEditingValue(text: t, selection: TextSelection.collapsed(offset: t.length));
}
