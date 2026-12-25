// A lesson: section list + the current section.
//
// Desktop/tablet: section list on the left, section on the right.
// Phone: a scrollable strip of section chips on top, section below,
// "Previous / Next" at the bottom.
// Sections can be shown only in live class or only in self-study
// (the "visibility" field), so the list follows the current mode.

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';

import '../config/app_config.dart';
import '../data/auth_service.dart';
import '../data/content_repository.dart';
import '../data/voice.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../sections/section_labels.dart';
import '../sections/section_view.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../widgets/access_gate.dart';
import '../widgets/app_shell.dart';
import '../widgets/board.dart';
import '../widgets/common.dart';
import '../widgets/live_start.dart';
import '../widgets/live_sync.dart';
import '../widgets/offline_notice.dart';

class LessonScreen extends StatefulWidget {
  final String lessonId;
  final int sectionIndex; // position in the visible list
  const LessonScreen({super.key, required this.lessonId, required this.sectionIndex});

  @override
  State<LessonScreen> createState() => _LessonScreenState();
}

class _LessonScreenState extends State<LessonScreen> {
  Lesson? _lesson;
  bool _loading = true, _offline = false;
  late ContentRepository _repo;

  @override
  void initState() {
    super.initState();
    context.read<VoiceClips>().load();
    _repo = context.read<ContentRepository>();
    _repo.addListener(_load); // tutor edits show up straight away
    _load();
  }

  @override
  void didUpdateWidget(LessonScreen old) {
    super.didUpdateWidget(old);
    if (old.lessonId == widget.lessonId) return;
    _lesson = null;
    _loading = true;
    _load();
  }

  @override
  void dispose() {
    _repo.removeListener(_load);
    super.dispose();
  }

  Future<void> _load() async {
    final id = widget.lessonId;
    Lesson? l;
    var offline = false;
    try {
      l = await _repo.lesson(id);
    } on ContentOffline {
      offline = true;
    }
    if (!mounted || id != widget.lessonId) return;
    setState(() {
      // A lesson that is already open stays open without a connection.
      if (!offline) _lesson = l;
      _offline = offline;
      _loading = false;
    });
    if (l != null) context.read<AppState>().setLastLesson(l.id);
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final blocked = accessBlock(context);
    if (blocked != null) return AppShell(child: blocked);
    if (_loading) return const AppShell(child: Center(child: Padding(padding: EdgeInsets.all(40), child: CircularProgressIndicator())));
    final lesson = _lesson;
    if (lesson == null && _offline) return const AppShell(child: PageBody(child: OfflineNotice()));
    if (lesson == null || !lesson.published) return AppShell(child: PageBody(child: Text(l.notFound)));

    final isLive = context.select<AppState, bool>((s) => s.isLive);
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final target = cfg.targetLanguageCode;

    // Keep the original index of each visible section for progress tracking.
    final all = lesson.sections;
    final visible = <(int, Section)>[
      for (var i = 0; i < all.length; i++)
        if (all[i].visibleIn(live: isLive)) (i, all[i]),
    ];
    // "Additional materials" (the lesson's PDF/Word files) is one more item
    // after the last section, so it sits right after Homework. Students see
    // it when there are files; the tutor always sees it.
    final isTutor = context.watch<AuthService>().isTutor;
    final showMaterials = lesson.handouts.isNotEmpty || isTutor;
    final total = visible.length + (showMaterials ? 1 : 0);
    final current = total == 0 ? 0 : widget.sectionIndex.clamp(0, total - 1);
    final onMaterials = showMaterials && current == visible.length;
    void goTo(int i) => context.go('/lesson/${lesson.id}?s=$i');

    final unit = _repo.units.where((u) => u.lessonIds.contains(lesson.id)).firstOrNull;
    final wide = !Breakpoints.isPhone(context);

    final header = Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Breadcrumbs([
        (l.home, () => context.go('/')),
        if (unit != null) ('${unit.level} · ${l.unitN(unit.number)}', () => context.go('/unit/${unit.id}')),
        (l.lessonN(lesson.number), null),
      ]),
      const SizedBox(height: 14),
      LayoutBuilder(builder: (context, box) {
        final title = Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisSize: MainAxisSize.min, children: [
          Text(tx(lesson.title, target),
              style: wide ? Theme.of(context).textTheme.displaySmall : Theme.of(context).textTheme.headlineMedium),
          if (lang != target && txExact(lesson.title, lang).isNotEmpty)
            Text(txExact(lesson.title, lang), style: TextStyle(fontSize: 17, color: context.c.muted)),
        ]);
        final tags = Wrap(spacing: 6, runSpacing: 6, children: [
          for (final g in lesson.grammarFocus) Tag(g),
          if (lesson.minutes != null) Tag(l.minutes(lesson.minutes!)),
        ]);
        // Wide: title left, topic tags right. Narrow: tags under the title.
        if (box.maxWidth >= 900) {
          return Row(crossAxisAlignment: CrossAxisAlignment.end, children: [
            Expanded(child: title),
            const SizedBox(width: 24),
            Flexible(child: Align(alignment: AlignmentDirectional.bottomEnd, child: tags)),
          ]);
        }
        return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [title, const SizedBox(height: 10), tags]);
      }),
      const SizedBox(height: 14),
      OutlinedButton.icon(
        icon: const Icon(Icons.draw_outlined, size: 18),
        label: Text(l.board),
        onPressed: () => context.read<BoardController>().open(lesson.id, tx(lesson.title, target)),
      ),
      if (isTutor && cfg.liveClassMode) ...[const SizedBox(height: 14), const LiveStartPanel()],
    ]);

    final sectionNav = _SectionList(
      lesson: lesson,
      visible: visible,
      current: current,
      onTap: goTo,
      horizontal: !wide,
      materialsLabel: showMaterials ? l.additionalMaterials : null,
    );

    final body = total == 0
        ? Text(l.noLessonsYet)
        : onMaterials
            ? _MaterialsPanel(
                handouts: lesson.handouts,
                hasPrev: visible.isNotEmpty,
                onPrev: () => goTo(current - 1),
              )
            : LiveBlock(
                id: 'lesson/${lesson.id}#${visible[current].$1}',
                child: _SectionPanel(
                  lesson: lesson,
                  originalIndex: visible[current].$1,
                  visibleIndex: current,
                  section: visible[current].$2,
                  hasPrev: current > 0,
                  hasNext: current < total - 1,
                  onPrev: () => goTo(current - 1),
                  onNext: () => goTo(current + 1),
                ),
              );

    return AppShell(
      child: PageBody(
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          header,
          const SizedBox(height: 24),
          if (wide)
            Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              SizedBox(
                width: 240,
                child: sectionNav,
              ),
              const SizedBox(width: 28),
              Expanded(child: body),
            ])
          else ...[
            sectionNav,
            const SizedBox(height: 14),
            body,
          ],
        ]),
      ),
    );
  }
}

class _SectionList extends StatefulWidget {
  final Lesson lesson;
  final List<(int, Section)> visible;
  final int current;
  final ValueChanged<int> onTap;
  final bool horizontal;
  /// Label of the extra last item ("Additional materials"), or null.
  final String? materialsLabel;
  const _SectionList({
    required this.lesson,
    required this.visible,
    required this.current,
    required this.onTap,
    required this.horizontal,
    this.materialsLabel,
  });

  @override
  State<_SectionList> createState() => _SectionListState();
}

class _SectionListState extends State<_SectionList> {
  final _selectedKey = GlobalKey();

  Lesson get lesson => widget.lesson;
  List<(int, Section)> get visible => widget.visible;
  int get current => widget.current;
  ValueChanged<int> get onTap => widget.onTap;
  bool get horizontal => widget.horizontal;

  @override
  void initState() {
    super.initState();
    _scrollToSelected();
  }

  @override
  void didUpdateWidget(_SectionList old) {
    super.didUpdateWidget(old);
    // Only when the selected section (or lesson) really changed, not on
    // every rebuild.
    if (old.current != widget.current || old.lesson.id != widget.lesson.id) _scrollToSelected();
  }

  /// Phones: keep the current section's chip in view.
  void _scrollToSelected() {
    if (!widget.horizontal) return;
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final ctx = _selectedKey.currentContext;
      if (mounted && ctx != null) {
        Scrollable.ensureVisible(ctx, alignment: 0.5, duration: const Duration(milliseconds: 200));
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    final state = context.watch<AppState>();
    final l = AppLocalizations.of(context);
    final c = context.c;

    Widget item(int i) {
      final extra = i == visible.length; // the "Additional materials" item
      final selected = i == current;
      final done = !extra && state.isDone(lesson.id, visible[i].$1);
      final label = extra ? widget.materialsLabel! : shortSectionLabel(visible[i].$2, l);
      final badge = Container(
        width: 22,
        height: 22,
        alignment: Alignment.center,
        decoration: BoxDecoration(
          shape: BoxShape.circle,
          color: selected ? c.accent : (done ? c.accentSoft : Colors.transparent),
          border: Border.all(color: selected || done ? c.accent : c.line, width: 1.5),
        ),
        child: extra
            ? Icon(Icons.folder_open, size: 13, color: selected ? c.onAccent : c.muted)
            : done && !selected
            ? Icon(Icons.check, size: 13, color: c.accent)
            : Text('${i + 1}',
                style: TextStyle(fontSize: 11, fontWeight: FontWeight.w700, color: selected ? c.onAccent : c.muted)),
      );
      final row = Row(mainAxisSize: horizontal ? MainAxisSize.min : MainAxisSize.max, children: [
        badge,
        const SizedBox(width: 10),
        Flexible(
          child: Text(label,
              overflow: TextOverflow.ellipsis,
              style: TextStyle(fontWeight: selected ? FontWeight.w700 : FontWeight.w500, color: selected ? c.ink : c.muted)),
        ),
      ]);
      return Padding(
        key: selected ? _selectedKey : null,
        padding: horizontal ? const EdgeInsetsDirectional.only(end: 8) : const EdgeInsets.only(bottom: 4),
        child: Material(
          color: selected ? c.surface : Colors.transparent,
          shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(10), side: BorderSide(color: selected ? c.line : Colors.transparent)),
          child: InkWell(
            borderRadius: BorderRadius.circular(10),
            onTap: () => onTap(i),
            child: Padding(padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 9), child: row),
          ),
        ),
      );
    }

    final count = visible.length + (widget.materialsLabel != null ? 1 : 0);
    if (horizontal) {
      return SizedBox(
        height: 46,
        child: SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          child: Row(children: [for (var i = 0; i < count; i++) item(i)]),
        ),
      );
    }
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (var i = 0; i < count; i++) item(i),
    ]);
  }
}

class _SectionPanel extends StatelessWidget {
  final Lesson lesson;
  final int originalIndex;
  final int visibleIndex;
  final Section section;
  final bool hasPrev, hasNext;
  final VoidCallback onPrev, onNext;

  const _SectionPanel({
    required this.lesson,
    required this.originalIndex,
    required this.visibleIndex,
    required this.section,
    required this.hasPrev,
    required this.hasNext,
    required this.onPrev,
    required this.onNext,
  });

  @override
  Widget build(BuildContext context) {
    final state = context.watch<AppState>();
    final l = AppLocalizations.of(context);
    final done = state.isDone(lesson.id, originalIndex);
    final phone = Breakpoints.isPhone(context);

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Panel(
        padding: EdgeInsets.all(phone ? 18 : 28),
        child: SectionView(lesson: lesson, section: section, sectionIndex: originalIndex, visibleIndex: visibleIndex),
      ),
      const SizedBox(height: 16),
      Wrap(
        alignment: WrapAlignment.spaceBetween,
        crossAxisAlignment: WrapCrossAlignment.center,
        spacing: 10,
        runSpacing: 10,
        children: [
          OutlinedButton.icon(
            onPressed: () => state.setDone(lesson.id, originalIndex, !done),
            icon: Icon(done ? Icons.check_circle : Icons.radio_button_unchecked,
                size: 18, color: done ? context.c.good : null),
            label: Text(done ? l.done : l.markDone),
          ),
          Row(mainAxisSize: MainAxisSize.min, children: [
            if (hasPrev) TextButton(onPressed: onPrev, child: Text('← ${l.previous}')),
            const SizedBox(width: 8),
            if (hasNext)
              FilledButton(
                onPressed: () {
                  // A tutor teaching is not doing the lesson.
                  if (!state.isLive || !context.read<AuthService>().isTutor) state.setDone(lesson.id, originalIndex, true);
                  onNext();
                },
                child: Text('${l.next} →'),
              ),
          ]),
        ],
      ),
    ]);
  }
}

/// "Additional materials": the lesson's PDF and Word files (practice sheets
/// the tutor can open during class, or students can use for extra practice).
/// The tutor adds files in the Tutor area (lesson editor).
class _MaterialsPanel extends StatelessWidget {
  final List<Handout> handouts;
  final bool hasPrev;
  final VoidCallback onPrev;
  const _MaterialsPanel({required this.handouts, required this.hasPrev, required this.onPrev});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final phone = Breakpoints.isPhone(context);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Panel(
        padding: EdgeInsets.all(phone ? 18 : 28),
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Row(children: [
            Icon(Icons.folder_open, color: c.accent),
            const SizedBox(width: 10),
            Expanded(child: Text(l.additionalMaterials, style: Theme.of(context).textTheme.titleLarge)),
          ]),
          const SizedBox(height: 6),
          Text(handouts.isEmpty ? l.noAdditionalMaterials : l.additionalMaterialsHelp, style: TextStyle(color: c.muted)),
          const SizedBox(height: 16),
          for (final h in handouts)
            Padding(
              padding: const EdgeInsets.only(bottom: 10),
              child: Panel(
                padding: const EdgeInsets.all(14),
                onTap: () => openHandout(h, webAppUrl: context.read<AppConfig>().webAppUrl),
                child: Row(children: [
                  Icon(h.isPdf ? Icons.picture_as_pdf_outlined : Icons.description_outlined, color: c.accent, size: 28),
                  const SizedBox(width: 12),
                  Expanded(
                    child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      Text(h.title, style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
                      Text(h.isPdf ? 'PDF' : 'Word', style: TextStyle(color: c.muted, fontSize: 12.5)),
                    ]),
                  ),
                  Icon(Icons.open_in_new, size: 18, color: c.muted),
                ]),
              ),
            ),
        ]),
      ),
      const SizedBox(height: 16),
      if (hasPrev)
        Align(
          alignment: AlignmentDirectional.centerEnd,
          child: TextButton(onPressed: onPrev, child: Text('← ${l.previous}')),
        ),
    ]);
  }
}

/// Opens a handout read-only. PDFs open in the browser's / phone's viewer.
/// Word files open in Microsoft's free online viewer (read-only, no
/// download button needed, no conversion server to pay for). Data-URL files
/// from demo mode open directly.
Future<void> openHandout(Handout h, {String webAppUrl = ''}) async {
  var url = h.url;
  // Starter materials are shipped with the web app ("materials/....pdf").
  if (!url.startsWith('http') && !url.startsWith('data:')) {
    url = kIsWeb || webAppUrl.isEmpty ? Uri.base.resolve(url).toString() : Uri.parse(webAppUrl).resolve(url).toString();
  }
  if (h.isWord && url.startsWith('http')) {
    url = 'https://view.officeapps.live.com/op/view.aspx?src=${Uri.encodeComponent(url)}';
  }
  await launchUrl(Uri.parse(url), webOnlyWindowName: '_blank');
}
