// Small shared building blocks: page width, breakpoints, labels, chips,
// breadcrumbs and a two-or-more option toggle.

import 'package:flutter/material.dart';

import '../theme/app_theme.dart';

/// Screen-size breakpoints. Phones < 700, tablets 700–1023, desktop ≥ 1024.
class Breakpoints {
  static const tablet = 700.0;
  static const desktop = 1024.0;
  static bool isPhone(BuildContext c) => MediaQuery.sizeOf(c).width < tablet;
  static bool isDesktop(BuildContext c) => MediaQuery.sizeOf(c).width >= desktop;
}

/// Centres page content and limits its width on big screens, so lines stay
/// readable instead of stretching across a 27" monitor.
class PageBody extends StatelessWidget {
  final Widget child;
  final double maxWidth;
  const PageBody({super.key, required this.child, this.maxWidth = 1120});

  @override
  Widget build(BuildContext context) {
    final phone = Breakpoints.isPhone(context);
    return Align(
      alignment: Alignment.topCenter,
      child: ConstrainedBox(
        constraints: BoxConstraints(maxWidth: maxWidth),
        child: Padding(
          padding: EdgeInsets.symmetric(horizontal: phone ? 16 : 32, vertical: phone ? 16 : 28),
          child: child,
        ),
      ),
    );
  }
}

/// Small red capitals above a title, e.g. "ROLE-PLAY".
class Eyebrow extends StatelessWidget {
  final String text;
  const Eyebrow(this.text, {super.key});
  @override
  Widget build(BuildContext context) => Text(
        text.toUpperCase(),
        style: TextStyle(
            color: context.c.accent, fontSize: 12, fontWeight: FontWeight.w700, letterSpacing: 1.2),
      );
}

/// Grey rounded label, e.g. a grammar topic or "45 min".
class Tag extends StatelessWidget {
  final String text;
  const Tag(this.text, {super.key});
  @override
  Widget build(BuildContext context) => Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
        decoration: BoxDecoration(color: context.c.surface2, borderRadius: BorderRadius.circular(99)),
        child: Text(text, style: TextStyle(fontSize: 12, color: context.c.muted)),
      );
}

/// A white card with a thin border.
class Panel extends StatelessWidget {
  final Widget child;
  final EdgeInsetsGeometry padding;
  final Color? color;
  final Color? borderColor;
  final VoidCallback? onTap;
  const Panel({super.key, required this.child, this.padding = const EdgeInsets.all(20), this.color, this.borderColor, this.onTap});

  @override
  Widget build(BuildContext context) {
    final r = BorderRadius.circular(16);
    return Material(
      color: color ?? context.c.surface,
      shape: RoundedRectangleBorder(borderRadius: r, side: BorderSide(color: borderColor ?? context.c.line)),
      clipBehavior: Clip.antiAlias,
      child: InkWell(onTap: onTap, child: Padding(padding: padding, child: child)),
    );
  }
}

/// "Home › A1 · Unit 1 › Lesson 1"
class Breadcrumbs extends StatelessWidget {
  final List<(String, VoidCallback?)> items;
  const Breadcrumbs(this.items, {super.key});

  @override
  Widget build(BuildContext context) {
    final muted = TextStyle(color: context.c.muted, fontSize: 14);
    return Wrap(
      crossAxisAlignment: WrapCrossAlignment.center,
      children: [
        for (var i = 0; i < items.length; i++) ...[
          if (i > 0) Padding(padding: const EdgeInsets.symmetric(horizontal: 6), child: Text('›', style: muted)),
          items[i].$2 == null
              ? Text(items[i].$1, style: muted)
              : InkWell(
                  onTap: items[i].$2,
                  child: Text(items[i].$1,
                      style: muted.copyWith(
                          color: context.c.ink, decoration: TextDecoration.underline, decorationColor: context.c.muted)),
                ),
        ],
      ],
    );
  }
}

/// Pill-shaped toggle with 2+ options (EN | TR, Live | Self-study, ...).
class PillToggle<T> extends StatelessWidget {
  final List<(T, String)> options;
  final T value;
  final ValueChanged<T> onChanged;
  final bool dense;
  const PillToggle({super.key, required this.options, required this.value, required this.onChanged, this.dense = false});

  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return Container(
      padding: const EdgeInsets.all(3),
      decoration: BoxDecoration(color: c.surface2, borderRadius: BorderRadius.circular(99)),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          for (final (v, label) in options)
            Semantics(
              selected: v == value,
              button: true,
              child: GestureDetector(
                onTap: () => onChanged(v),
                child: AnimatedContainer(
                  duration: const Duration(milliseconds: 150),
                  padding: EdgeInsets.symmetric(horizontal: dense ? 10 : 14, vertical: dense ? 6 : 8),
                  decoration: BoxDecoration(
                    color: v == value ? c.accent : Colors.transparent,
                    borderRadius: BorderRadius.circular(99),
                  ),
                  child: Text(label,
                      style: TextStyle(
                          fontSize: 13,
                          fontWeight: FontWeight.w600,
                          color: v == value ? c.onAccent : c.muted)),
                ),
              ),
            ),
        ],
      ),
    );
  }
}

/// A red circle with a number: things waiting for this person. Nothing for 0.
class CountBadge extends StatelessWidget {
  final int count;
  const CountBadge(this.count, {super.key});

  @override
  Widget build(BuildContext context) {
    if (count <= 0) return const SizedBox.shrink();
    return Container(
      constraints: const BoxConstraints(minWidth: 20),
      height: 20,
      padding: const EdgeInsets.symmetric(horizontal: 6),
      alignment: Alignment.center,
      decoration: BoxDecoration(color: context.c.accent, borderRadius: BorderRadius.circular(99)),
      child: Text('$count', style: TextStyle(color: context.c.onAccent, fontSize: 12, height: 1, fontWeight: FontWeight.w800)),
    );
  }
}

/// A label with a [CountBadge] after it, e.g. on a filter chip.
class CountLabel extends StatelessWidget {
  final String text;
  final int count;
  const CountLabel(this.text, this.count, {super.key});

  @override
  Widget build(BuildContext context) => Row(mainAxisSize: MainAxisSize.min, children: [
        Text(text),
        if (count > 0) ...[const SizedBox(width: 6), CountBadge(count)],
      ]);
}

/// Shows a short message at the bottom of the screen.
void toast(BuildContext context, String message) {
  ScaffoldMessenger.of(context)
    ..hideCurrentSnackBar()
    ..showSnackBar(SnackBar(content: Text(message), duration: const Duration(seconds: 3)));
}


/// Runs [create] once for each different [keyValue] and keeps the Future
/// between rebuilds, so a screen that rebuilds (language switch, progress
/// tick) does not fetch the same data again.
class CachedFuture<T> extends StatefulWidget {
  final Object keyValue;
  final Future<T> Function() create;
  final Widget Function(BuildContext context, AsyncSnapshot<T> snap) builder;
  const CachedFuture({super.key, required this.keyValue, required this.create, required this.builder});

  @override
  State<CachedFuture<T>> createState() => _CachedFutureState<T>();
}

class _CachedFutureState<T> extends State<CachedFuture<T>> {
  late Future<T> _future = widget.create();

  @override
  void didUpdateWidget(CachedFuture<T> old) {
    super.didUpdateWidget(old);
    if (old.keyValue != widget.keyValue) _future = widget.create();
  }

  @override
  Widget build(BuildContext context) => FutureBuilder<T>(future: _future, builder: widget.builder);
}
