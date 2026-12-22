// Whiteboard: draw and type over a clean page.
//
// Opens above whatever is on the screen (so a live lesson can move on
// underneath) from the lesson page, the home page and the live lesson.
// Everything on it is one list of marks: pen lines, eraser lines and texts.
// Undo, save, reopen and "share as PNG" therefore treat text and drawing
// the same way. Coordinates are kept on a page 1000 units wide, so a saved
// board looks the same on a phone and on a big screen.
//
// The page being drawn is kept on the device all the time (one per lesson);
// "Save" puts a copy in the list of saved boards.

import 'dart:async';
import 'dart:convert';
import 'dart:math';
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:intl/intl.dart' show Bidi, DateFormat;
import 'package:provider/provider.dart';
import 'package:share_plus/share_plus.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../config/app_config.dart';
import '../data/doc_store.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import 'common.dart';

/// Which board is open: its page key and title, or null when closed.
class BoardController extends ValueNotifier<({String scope, String title})?> {
  BoardController() : super(null);
  void open(String scope, String title) => value = (scope: scope, title: title);
  void close() => value = null;
}

const _pageWidth = 1000.0;

/// The three sizes of the size buttons: line width and text height.
const boardSizes = [(3.0, 22.0), (7.0, 34.0), (16.0, 56.0)];

enum _Tool { pen, text, eraser }

enum _Paper { plain, lines, grid }

/// One mark: a line (pen or eraser) or a text at [points].first.
class BoardMark {
  /// 0 = the ink colour of the page (black on light, white on dark).
  final int color;
  final int size;
  final bool erase;
  final List<Offset> points;
  final String? text;
  const BoardMark({required this.color, required this.size, this.erase = false, required this.points, this.text});

  Map<String, dynamic> toJson() => {
        'c': color,
        's': size,
        if (erase) 'e': 1,
        if (text != null) 't': text,
        'p': [for (final p in points) ...[p.dx.round(), p.dy.round()]],
      };

  factory BoardMark.fromJson(Map m) {
    final p = (m['p'] as List).cast<num>();
    return BoardMark(
      color: (m['c'] as num).toInt(),
      size: (m['s'] as num).toInt().clamp(0, 2),
      erase: m['e'] == 1,
      text: m['t'] as String?,
      points: [for (var i = 0; i + 1 < p.length; i += 2) Offset(p[i].toDouble(), p[i + 1].toDouble())],
    );
  }
}

class BoardPage {
  final double height;
  final bool dark;
  final int paper;
  final List<BoardMark> marks;
  const BoardPage({required this.height, this.dark = false, this.paper = 0, this.marks = const []});

  Size get size => Size(_pageWidth, height);

  BoardPage withMarks(List<BoardMark> m) => BoardPage(height: height, dark: dark, paper: paper, marks: m);

  Map<String, dynamic> toJson() => {'h': height, 'dark': dark, 'paper': paper, 'marks': [for (final m in marks) m.toJson()]};

  factory BoardPage.fromJson(Map m) => BoardPage(
        height: (m['h'] as num).toDouble(),
        dark: m['dark'] == true,
        paper: (m['paper'] as num? ?? 0).toInt().clamp(0, 2),
        marks: [for (final x in m['marks'] as List) BoardMark.fromJson(x as Map)],
      );
}

const _colors = [0, 0xFFA3262A, 0xFFD4A437, 0xFF2E6FB0, 0xFF2E8B57];
Color _ink(bool dark) => dark ? const Color(0xFFF7F2EA) : const Color(0xFF24201F);
Color _sheet(bool dark) => dark ? const Color(0xFF24201F) : Colors.white;
Color _colorOf(int c, bool dark) => c == 0 ? _ink(dark) : Color(c);

/// The style of a text mark; the edit box uses it too, so the letters don't
/// move when typing ends.
TextStyle _textStyle(int size, int color, bool dark, String? font, [double scale = 1]) => TextStyle(
      fontFamily: font,
      fontSize: boardSizes[size].$2 * scale,
      height: 1.25,
      fontWeight: FontWeight.w500,
      color: _colorOf(color, dark),
    );

/// Draws a page in its own units; the canvas is already scaled.
void paintBoard(Canvas canvas, BoardPage page, {String? font}) {
  final rect = Offset.zero & page.size;
  canvas.clipRect(rect);
  canvas.drawRect(rect, Paint()..color = _sheet(page.dark));
  if (page.paper != _Paper.plain.index) {
    final line = Paint()
      ..color = _ink(page.dark).withValues(alpha: 0.13)
      ..strokeWidth = 1;
    const step = 40.0;
    for (var y = step; y < page.height; y += step) {
      canvas.drawLine(Offset(0, y), Offset(_pageWidth, y), line);
    }
    if (page.paper == _Paper.grid.index) {
      for (var x = step; x < _pageWidth; x += step) {
        canvas.drawLine(Offset(x, 0), Offset(x, page.height), line);
      }
    }
  }
  // Marks go on their own layer: the eraser removes them, not the paper.
  canvas.saveLayer(rect, Paint());
  for (final m in page.marks) {
    if (m.points.isEmpty) continue;
    if (m.text != null) {
      final at = m.points.first;
      final tp = TextPainter(
        text: TextSpan(text: m.text, style: _textStyle(m.size, m.color, page.dark, font)),
        textDirection: Bidi.detectRtlDirectionality(m.text!) ? TextDirection.rtl : TextDirection.ltr,
      )..layout(maxWidth: max(60, _pageWidth - at.dx));
      tp.paint(canvas, at);
      tp.dispose();
      continue;
    }
    final width = m.erase ? boardSizes[m.size].$1 * 5 : boardSizes[m.size].$1;
    final paint = Paint()
      ..color = _colorOf(m.color, page.dark)
      ..strokeWidth = width
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..style = PaintingStyle.stroke
      ..blendMode = m.erase ? BlendMode.clear : BlendMode.srcOver;
    if (m.points.length == 1) {
      canvas.drawCircle(m.points.first, width / 2, paint..style = PaintingStyle.fill);
      continue;
    }
    final path = Path()..moveTo(m.points.first.dx, m.points.first.dy);
    for (var i = 1; i < m.points.length - 1; i++) {
      final a = m.points[i], b = m.points[i + 1];
      path.quadraticBezierTo(a.dx, a.dy, (a.dx + b.dx) / 2, (a.dy + b.dy) / 2);
    }
    path.lineTo(m.points.last.dx, m.points.last.dy);
    canvas.drawPath(path, paint);
  }
  canvas.restore();
}

class _BoardPainter extends CustomPainter {
  final BoardPage page;
  final String? font;
  const _BoardPainter(this.page, this.font);

  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / _pageWidth);
    paintBoard(canvas, page, font: font);
  }

  @override
  bool shouldRepaint(_BoardPainter old) => old.page != page || old.font != font;
}

/// Sits above the router and shows the board when one is open. It has its own
/// navigator, so the board's dialogs and menus open over the board.
class BoardLayer extends StatelessWidget {
  final Widget child;
  const BoardLayer({super.key, required this.child});

  @override
  Widget build(BuildContext context) {
    final open = context.watch<BoardController>().value;
    return Stack(children: [
      child,
      if (open != null)
        Positioned.fill(
          child: Navigator(
            key: ValueKey(open.scope),
            onGenerateRoute: (_) => MaterialPageRoute<void>(builder: (_) => BoardScreen(scope: open.scope, title: open.title)),
          ),
        ),
    ]);
  }
}

class BoardScreen extends StatefulWidget {
  final String scope, title;
  const BoardScreen({super.key, required this.scope, required this.title});
  @override
  State<BoardScreen> createState() => _BoardScreenState();
}

class _BoardScreenState extends State<BoardScreen> {
  static const _savedKey = 'boards';
  final _prefs = SharedPreferencesAsync();
  late final String _draftKey = 'boardDraft:${widget.scope}${DocStore.demoTab}';

  /// Null until the first layout gives the page its shape.
  BoardPage? _page;
  bool _loading = true;
  final List<List<BoardMark>> _undo = [], _redo = [];

  _Tool _tool = _Tool.pen;
  int _color = 0, _size = 1;
  List<Offset>? _stroke;
  int? _pointer; // the finger that draws; others are ignored
  bool _finishedText = false;

  /// Where a text is being typed (page units), or null.
  Offset? _textAt;
  final _text = TextEditingController();
  final _textFocus = FocusNode();
  Timer? _draft;

  @override
  void initState() {
    super.initState();
    _prefs.getString(_draftKey).then((raw) {
      if (raw != null) _page = BoardPage.fromJson(jsonDecode(raw) as Map);
    }).catchError((_) {}).whenComplete(() {
      if (mounted) setState(() => _loading = false);
    });
  }

  @override
  void dispose() {
    if (_draft?.isActive ?? false) {
      _draft!.cancel();
      _writeDraft();
    }
    _text.dispose();
    _textFocus.dispose();
    super.dispose();
  }

  void _writeDraft() {
    final p = _page;
    if (p != null) _prefs.setString(_draftKey, jsonEncode(p.toJson())).ignore();
  }

  void _put(BoardPage p) {
    _page = p;
    _draft?.cancel();
    _draft = Timer(const Duration(milliseconds: 500), _writeDraft);
  }

  void _change(List<BoardMark> marks) => setState(() {
        _undo.add(_page!.marks);
        _redo.clear();
        _put(_page!.withMarks(marks));
      });

  void _step(List<List<BoardMark>> from, List<List<BoardMark>> to) {
    if (from.isEmpty) return;
    setState(() {
      to.add(_page!.marks);
      _put(_page!.withMarks(from.removeLast()));
    });
  }

  // ----- text -----

  /// Puts the typed text on the page. Called by a tap anywhere outside the
  /// text box, and before every other button does its work.
  void _commitText() {
    final at = _textAt;
    if (at == null) return;
    final t = _text.text.trimRight();
    _text.clear();
    setState(() => _textAt = null);
    if (t.trim().isEmpty) return;
    _change([..._page!.marks, BoardMark(color: _color, size: _size, points: [at], text: t)]);
  }

  void _openText(Offset at) {
    // The tap marks the middle of the first line.
    final h = boardSizes[_size].$2 * 1.25;
    final y = (at.dy - h / 2).clamp(0.0, max(0.0, _page!.height - h));
    setState(() => _textAt = Offset(min(at.dx, _pageWidth - 60), y.toDouble()));
    _textFocus.requestFocus();
  }

  // ----- save and share -----
  Future<List<Map<String, dynamic>>> _saved() async {
    final raw = await _prefs.getString(_savedKey);
    return raw == null ? [] : [for (final x in jsonDecode(raw) as List) Map<String, dynamic>.from(x as Map)];
  }

  Future<void> _save() async {
    _commitText();
    final l = AppLocalizations.of(context);
    final all = await _saved();
    all.insert(0, {
      'id': DateTime.now().microsecondsSinceEpoch.toString(),
      'title': widget.title,
      'at': DateTime.now().toIso8601String(),
      'page': _page!.toJson(),
    });
    await _prefs.setString(_savedKey, jsonEncode(all.take(40).toList()));
    if (mounted) toast(context, l.boardSaved);
  }

  Future<void> _sharePng() async {
    _commitText();
    final l = AppLocalizations.of(context);
    final font = context.read<AppConfig>().bodyFont;
    const scale = 2.0;
    final page = _page!;
    try {
      final rec = ui.PictureRecorder();
      final canvas = Canvas(rec)..scale(scale);
      paintBoard(canvas, page, font: font);
      final image = await rec.endRecording().toImage((_pageWidth * scale).round(), (page.height * scale).round());
      final data = await image.toByteData(format: ui.ImageByteFormat.png);
      image.dispose();
      final name = 'board-${DateFormat('yyyy-MM-dd-HHmm').format(DateTime.now())}.png';
      await SharePlus.instance.share(ShareParams(
        files: [XFile.fromData(data!.buffer.asUint8List(), mimeType: 'image/png', name: name)],
        fileNameOverrides: [name],
      ));
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    }
  }

  Future<void> _openSaved() async {
    _commitText();
    final all = await _saved();
    if (!mounted) return;
    final l = AppLocalizations.of(context);
    final lang = context.read<AppState>().uiLang;
    final font = context.read<AppConfig>().bodyFont;
    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (ctx, setS) => AlertDialog(
          title: Text(l.boardSavedList),
          content: SizedBox(
            width: 560,
            child: all.isEmpty
                ? Text(l.boardNoneSaved)
                : SingleChildScrollView(
                    child: Wrap(spacing: 12, runSpacing: 12, children: [
                      for (final b in all)
                        SizedBox(
                          width: 168,
                          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                            InkWell(
                              onTap: () {
                                Navigator.pop(ctx);
                                setState(() {
                                  _undo.clear();
                                  _redo.clear();
                                  _put(BoardPage.fromJson(b['page'] as Map));
                                });
                              },
                              child: Container(
                                height: 112,
                                alignment: Alignment.center,
                                decoration: BoxDecoration(border: Border.all(color: ctx.c.line), borderRadius: BorderRadius.circular(8)),
                                child: Builder(builder: (_) {
                                  final p = BoardPage.fromJson(b['page'] as Map);
                                  return AspectRatio(
                                    aspectRatio: p.size.aspectRatio,
                                    child: CustomPaint(painter: _BoardPainter(p, font)),
                                  );
                                }),
                              ),
                            ),
                            Row(children: [
                              Expanded(
                                child: Text('${b['title']}\n${DateFormat.MMMd(lang).add_Hm().format(DateTime.parse(b['at'] as String))}',
                                    maxLines: 3, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 12, color: ctx.c.muted)),
                              ),
                              IconButton(
                                tooltip: l.delete,
                                icon: const Icon(Icons.delete_outline, size: 18),
                                onPressed: () async {
                                  all.remove(b);
                                  await _prefs.setString(_savedKey, jsonEncode(all));
                                  setS(() {});
                                },
                              ),
                            ]),
                          ]),
                        ),
                    ]),
                  ),
          ),
          actions: [TextButton(onPressed: () => Navigator.pop(ctx), child: Text(l.close))],
        ),
      ),
    );
  }

  // ----- screen -----
  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final page = _page;

    Widget toolButton(_Tool t, Widget icon, String tip) => IconButton(
          tooltip: tip,
          isSelected: _tool == t,
          style: IconButton.styleFrom(
            backgroundColor: _tool == t ? c.accent : Colors.transparent,
            foregroundColor: _tool == t ? c.onAccent : c.ink,
          ),
          icon: icon,
          onPressed: () {
            _commitText();
            setState(() => _tool = t);
          },
        );
    Widget action(IconData icon, String tip, VoidCallback? onTap) => IconButton(
          tooltip: tip,
          color: c.ink,
          icon: Icon(icon),
          onPressed: onTap == null
              ? null
              : () {
                  _commitText();
                  onTap();
                },
        );
    final divider = Container(width: 1, height: 26, margin: const EdgeInsets.symmetric(horizontal: 6), color: c.line);
    final dark = page?.dark ?? false;

    return Scaffold(
      backgroundColor: c.surface2,
      body: SafeArea(
        child: Column(children: [
          Container(
            color: c.surface,
            padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
            child: Column(children: [
              Row(children: [
                IconButton(
                  tooltip: l.close,
                  icon: const Icon(Icons.close),
                  onPressed: () {
                    _commitText();
                    context.read<BoardController>().close();
                  },
                ),
                Expanded(
                  child: Text('${l.board} · ${widget.title}',
                      overflow: TextOverflow.ellipsis, style: const TextStyle(fontWeight: FontWeight.w700)),
                ),
                action(Icons.folder_open, l.boardSavedList, _openSaved),
                action(Icons.save_outlined, l.save, page == null ? null : _save),
                action(Icons.ios_share, l.boardShare, page == null ? null : _sharePng),
              ]),
              SingleChildScrollView(
                scrollDirection: Axis.horizontal,
                child: TextFieldTapRegion(
                  // Colour and size apply to the text being typed too, so
                  // these buttons don't count as "outside".
                  child: Row(children: [
                    toolButton(_Tool.pen, const Icon(Icons.edit_outlined), l.boardPen),
                    toolButton(
                        _Tool.text,
                        SizedBox.square(
                          dimension: 24,
                          child: Center(
                            child: Text('T',
                                style: TextStyle(
                                    fontSize: 20, height: 1, fontWeight: FontWeight.w800, color: _tool == _Tool.text ? c.onAccent : c.ink)),
                          ),
                        ),
                        l.boardText),
                    toolButton(_Tool.eraser, const Icon(Icons.auto_fix_normal_outlined), l.boardEraser),
                    divider,
                    for (var i = 0; i < boardSizes.length; i++)
                      IconButton(
                        tooltip: l.boardSize(i + 1),
                        isSelected: _size == i,
                        style: IconButton.styleFrom(backgroundColor: _size == i ? c.accentSoft : Colors.transparent),
                        icon: SizedBox.square(
                          dimension: 24,
                          child: Center(
                            child: _tool == _Tool.text
                                ? Text('T', style: TextStyle(fontSize: const [12.0, 17.0, 23.0][i], height: 1, fontWeight: FontWeight.w700, color: c.ink))
                                : Container(
                                    width: const [5.0, 10.0, 18.0][i],
                                    height: const [5.0, 10.0, 18.0][i],
                                    decoration: BoxDecoration(color: c.ink, shape: BoxShape.circle),
                                  ),
                          ),
                        ),
                        onPressed: () => setState(() => _size = i),
                      ),
                    divider,
                    for (final x in _colors)
                      Padding(
                        padding: const EdgeInsets.symmetric(horizontal: 3),
                        child: Semantics(
                          button: true,
                          selected: _color == x,
                          label: l.boardColor,
                          child: InkResponse(
                            onTap: () => setState(() {
                              _color = x;
                              if (_tool == _Tool.eraser) _tool = _Tool.pen;
                            }),
                            radius: 20,
                            child: Container(
                              width: 30,
                              height: 30,
                              decoration: BoxDecoration(
                                shape: BoxShape.circle,
                                color: _colorOf(x, dark),
                                border: Border.all(color: _color == x ? c.accent : c.line, width: _color == x ? 3 : 1),
                              ),
                            ),
                          ),
                        ),
                      ),
                    divider,
                    action(Icons.undo, l.boardUndo, _undo.isEmpty && _textAt == null ? null : () => _step(_undo, _redo)),
                    action(Icons.redo, l.boardRedo, _redo.isEmpty ? null : () => _step(_redo, _undo)),
                    action(Icons.delete_sweep_outlined, l.boardClear,
                        page == null || page.marks.isEmpty ? null : () => _change(const [])),
                    divider,
                    action(
                        switch (_Paper.values[page?.paper ?? 0]) {
                          _Paper.plain => Icons.crop_square,
                          _Paper.lines => Icons.reorder,
                          _Paper.grid => Icons.grid_on,
                        },
                        l.boardPaper,
                        page == null
                            ? null
                            : () => setState(() => _put(BoardPage(
                                height: page.height, dark: page.dark, paper: (page.paper + 1) % _Paper.values.length, marks: _page!.marks)))),
                    action(
                        dark ? Icons.light_mode_outlined : Icons.dark_mode_outlined,
                        l.boardBackground,
                        page == null
                            ? null
                            : () => setState(() =>
                                _put(BoardPage(height: page.height, dark: !page.dark, paper: page.paper, marks: _page!.marks)))),
                  ]),
                ),
              ),
            ]),
          ),
          Expanded(
            child: Padding(
              padding: const EdgeInsets.all(10),
              child: LayoutBuilder(builder: (context, box) {
                if (_loading) return const SizedBox.shrink();
                // A new page takes the shape of this screen; an old one keeps its own.
                final p = _page ??= BoardPage(height: _pageWidth * box.maxHeight / box.maxWidth);
                final scale = min(box.maxWidth / _pageWidth, box.maxHeight / p.height);
                return Center(child: SizedBox.fromSize(size: p.size * scale, child: _sheetView(p, scale)));
              }),
            ),
          ),
        ]),
      ),
    );
  }

  Widget _sheetView(BoardPage p, double scale) {
    final font = context.read<AppConfig>().bodyFont;
    final at = _textAt;
    final stroke = _stroke;
    final shown = stroke == null
        ? p
        : p.withMarks([...p.marks, BoardMark(color: _color, size: _size, erase: _tool == _Tool.eraser, points: stroke)]);
    void add(Offset local) => setState(() => _stroke = [...?_stroke, local / scale]);
    void finish(int pointer) {
      if (pointer != _pointer) return;
      final s = _stroke;
      _stroke = null;
      _pointer = null;
      if (s != null) _change([..._page!.marks, BoardMark(color: _color, size: _size, erase: _tool == _Tool.eraser, points: s)]);
    }

    return Stack(clipBehavior: Clip.none, children: [
      Positioned.fill(
        child: Listener(
          behavior: HitTestBehavior.opaque,
          onPointerDown: (e) {
            // The tap that finishes a text does not start another one.
            _finishedText = _textAt != null;
            if (_finishedText) return _commitText();
            if (_tool == _Tool.text || _pointer != null) return;
            _pointer = e.pointer;
            add(e.localPosition);
          },
          onPointerMove: (e) => e.pointer == _pointer ? add(e.localPosition) : null,
          onPointerUp: (e) => finish(e.pointer),
          onPointerCancel: (e) => finish(e.pointer),
          child: GestureDetector(
            behavior: HitTestBehavior.opaque,
            // A screen reader's tap has no position, so it can't place a text.
            excludeFromSemantics: true,
            onTapUp: (d) {
              if (_tool == _Tool.text && !_finishedText) _openText(d.localPosition / scale);
            },
            child: RepaintBoundary(child: CustomPaint(painter: _BoardPainter(shown, font), size: Size.infinite)),
          ),
        ),
      ),
      if (at != null)
        Positioned(
          left: at.dx * scale,
          top: at.dy * scale,
          child: ConstrainedBox(
            constraints: BoxConstraints(minWidth: 40, maxWidth: max(60, _pageWidth - at.dx) * scale),
            child: IntrinsicWidth(
              child: ValueListenableBuilder(
                valueListenable: _text,
                builder: (_, value, _) => TextField(
                  controller: _text,
                  focusNode: _textFocus,
                  autofocus: true,
                  maxLines: null,
                  textDirection: Bidi.detectRtlDirectionality(value.text) ? TextDirection.rtl : TextDirection.ltr,
                  autocorrect: false,
                  onTapOutside: (_) => _commitText(),
                  cursorColor: context.c.accent,
                  style: _textStyle(_size, _color, p.dark, font, scale),
                  decoration: InputDecoration(
                    isCollapsed: true,
                    filled: false,
                    border: InputBorder.none,
                    enabledBorder: InputBorder.none,
                    focusedBorder: UnderlineInputBorder(borderSide: BorderSide(color: context.c.accent)),
                    hintText: AppLocalizations.of(context).boardTypeHere,
                    hintStyle: _textStyle(_size, _color, p.dark, font, scale).copyWith(color: context.c.muted.withValues(alpha: 0.6)),
                  ),
                ),
              ),
            ),
          ),
        ),
    ]);
  }
}
