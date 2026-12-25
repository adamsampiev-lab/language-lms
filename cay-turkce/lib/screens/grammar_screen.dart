// Grammar tab: one list of every grammar topic in the app, across all
// levels, so a tutor (or student) can find a rule in a couple of taps.
//
// Topics are collected from the "grammar" sections of every published
// lesson, so anything the tutor adds or edits in the Tutor area shows up
// here automatically. Each grammar point is one topic, tagged with its
// level (A1, A2 ...). Search matches the heading, the explanation and the
// examples.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../config/app_config.dart';
import '../data/content_repository.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../sections/basic_sections.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/grammar_points.dart';
import '../utils/localized.dart';
import '../widgets/access_gate.dart';
import '../widgets/app_shell.dart';
import '../widgets/common.dart';
import '../widgets/offline_notice.dart';
import 'practice_screen.dart';

/// One grammar point, with where it comes from.
class GrammarTopic {
  final Lesson lesson;
  final int sectionIndex; // index in lesson.sections
  final int pointIndex; // index in the section's points
  final Map<String, dynamic> point;
  final int levelOrder;
  final dynamic sectionTitle; // the grammar section's title, e.g. 'While / when: -(y)ken'
  GrammarTopic(this.lesson, this.sectionIndex, this.pointIndex, this.point, this.levelOrder, this.sectionTitle);

  String get id => '${lesson.id}~$sectionIndex~$pointIndex';
  String get level => lesson.level;
}

/// Builds and caches the topic list. Rebuilt when the content changes.
class GrammarIndex {
  static int _builtAt = -1;
  static List<GrammarTopic>? _cache;
  static Future<List<GrammarTopic>>? _pending;

  static Future<List<GrammarTopic>> load(ContentRepository repo, AppConfig cfg) {
    if (_cache != null && _builtAt == repo.revision) return Future.value(_cache);
    if (_pending != null && _builtAt == repo.revision) return _pending!;
    _builtAt = repo.revision;
    return _pending = _build(repo, cfg);
  }

  static Future<List<GrammarTopic>> _build(ContentRepository repo, AppConfig cfg) async {
    final order = {for (var i = 0; i < cfg.levels.length; i++) cfg.levels[i].id: i};
    // One read per level from the grammar index when the backend has one;
    // otherwise (demo, or before the index is built) every lesson.
    final ids = [for (final u in repo.units) ...u.lessonIds];
    final wanted = ids.toSet();
    final lessons = <Lesson?>[];
    for (final level in {for (final u in repo.units) u.level}) {
      final fromIndex = await repo.grammarLessons(level);
      if (fromIndex != null) {
        lessons.addAll(fromIndex.where((l) => wanted.contains(l.id)));
      } else {
        final levelIds = [for (final u in repo.units) if (u.level == level) ...u.lessonIds];
        lessons.addAll(await Future.wait(levelIds.map(repo.lesson)));
      }
    }
    final out = <GrammarTopic>[];
    for (final lesson in lessons) {
      if (lesson == null || !lesson.published) continue;
      final secs = lesson.sections;
      for (var s = 0; s < secs.length; s++) {
        if (secs[s].type != 'grammar') continue;
        final points = grammarPoints(secs[s].data, cfg.targetLanguageCode);
        for (var p = 0; p < points.length; p++) {
          final point = points[p];
          if (tx(point['heading'], 'en').trim().isEmpty) continue;
          out.add(GrammarTopic(lesson, s, p, point, order[lesson.level] ?? 99, secs[s].title));
        }
      }
    }
    // Level order, then unit and lesson, then the order inside the lesson.
    out.sort((a, b) {
      final c = a.levelOrder.compareTo(b.levelOrder);
      if (c != 0) return c;
      final u = a.lesson.unit.compareTo(b.lesson.unit);
      if (u != 0) return u;
      final n = a.lesson.number.compareTo(b.lesson.number);
      if (n != 0) return n;
      final s = a.sectionIndex.compareTo(b.sectionIndex);
      return s != 0 ? s : a.pointIndex.compareTo(b.pointIndex);
    });
    _cache = out;
    return out;
  }
}

/// Small filled badge with the level code (A1, B2 ...).
class LevelBadge extends StatelessWidget {
  final String level;
  const LevelBadge(this.level, {super.key});
  @override
  Widget build(BuildContext context) => Container(
        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
        decoration: BoxDecoration(color: context.c.accent, borderRadius: BorderRadius.circular(6)),
        child: Text(level,
            style: TextStyle(color: context.c.onAccent, fontWeight: FontWeight.w800, fontSize: 12, letterSpacing: .5)),
      );
}

class GrammarScreen extends StatefulWidget {
  final String? level;
  const GrammarScreen({super.key, this.level});
  @override
  State<GrammarScreen> createState() => _GrammarScreenState();
}

class _GrammarScreenState extends State<GrammarScreen> {
  final _search = TextEditingController();
  late String? _level = widget.level;
  String _q = '';

  @override
  void dispose() {
    _search.dispose();
    super.dispose();
  }

  bool _matches(GrammarTopic t, String target) {
    if (_level != null && t.level != _level) return false;
    if (_q.isEmpty) return true;
    final p = t.point;
    final hay = StringBuffer()
      ..write(tx(t.sectionTitle, 'en'))
      ..write(' ')
      ..write(tx(p['heading'], 'en'))
      ..write(' ')
      ..write(tx(p['heading'], target))
      ..write(' ')
      ..write(tx(p['explanation'], 'en'))
      ..write(' ')
      ..write(t.lesson.grammarFocus.join(' '));
    for (final ex in (p['examples'] as List? ?? const [])) {
      if (ex is Map) hay.write(' ${ex[target] ?? ''} ${ex['en'] ?? ''}');
    }
    return _fold(hay.toString()).contains(_fold(_q));
  }

  /// Lower case and without Turkish dots, so "i" finds "ı" and "İ".
  static String _fold(String s) => s
      .replaceAll('İ', 'i')
      .replaceAll('I', 'ı')
      .toLowerCase()
      .replaceAll('ı', 'i')
      .replaceAll('ş', 's')
      .replaceAll('ğ', 'g')
      .replaceAll('ç', 'c')
      .replaceAll('ö', 'o')
      .replaceAll('ü', 'u');

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final blocked = accessBlock(context);
    if (blocked != null) return AppShell(child: blocked);
    final cfg = context.read<AppConfig>();
    final repo = context.watch<ContentRepository>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final target = cfg.targetLanguageCode;
    final c = context.c;

    return AppShell(
      child: PageBody(
        child: FutureBuilder<List<GrammarTopic>>(
          future: GrammarIndex.load(repo, cfg),
          builder: (context, snap) {
            if (snap.error is ContentOffline && snap.data == null) return const OfflineNotice();
            final all = snap.data ?? const <GrammarTopic>[];
            final levelsWithTopics = {for (final t in all) t.level};
            final shown = all.where((t) => _matches(t, target)).toList();

            final children = <Widget>[
              Breadcrumbs([(l.home, () => context.go('/')), (l.grammarTab, null)]),
              const SizedBox(height: 14),
              Row(children: [
                Icon(Icons.menu_book_rounded, color: c.accent, size: 30),
                const SizedBox(width: 10),
                Expanded(child: Text(l.grammarTab, style: Theme.of(context).textTheme.headlineMedium)),
              ]),
              const SizedBox(height: 4),
              Text(l.grammarTabSubtitle, style: TextStyle(color: c.muted)),
              const SizedBox(height: 18),
              TextField(
                controller: _search,
                decoration: InputDecoration(
                  prefixIcon: const Icon(Icons.search),
                  hintText: l.grammarSearch,
                  suffixIcon: _q.isEmpty
                      ? null
                      : IconButton(
                          icon: const Icon(Icons.close),
                          onPressed: () => setState(() {
                            _search.clear();
                            _q = '';
                          }),
                        ),
                ),
                onChanged: (v) => setState(() => _q = v.trim()),
              ),
              const SizedBox(height: 12),
              Wrap(spacing: 8, runSpacing: 8, children: [
                _chip(context, l.allLevels, _level == null, () => setState(() => _level = null)),
                for (final lv in cfg.levels)
                  if (levelsWithTopics.contains(lv.id))
                    _chip(context, lv.id, _level == lv.id, () => setState(() => _level = _level == lv.id ? null : lv.id)),
              ]),
              const SizedBox(height: 8),
              if (snap.connectionState != ConnectionState.done && snap.data == null)
                const Padding(padding: EdgeInsets.all(40), child: Center(child: CircularProgressIndicator()))
              else ...[
                Text(l.grammarCount(shown.length), style: TextStyle(color: c.muted, fontSize: 13)),
                const SizedBox(height: 10),
                if (shown.isEmpty) Padding(padding: const EdgeInsets.all(20), child: Text(l.noGrammarFound)),
              ],
            ];

            // Level headings between groups make the long list easy to scan.
            String? lastLevel;
            for (final t in shown) {
              if (t.level != lastLevel) {
                lastLevel = t.level;
                final def = cfg.levels.where((x) => x.id == t.level).firstOrNull;
                children.add(Padding(
                  padding: const EdgeInsets.only(top: 18, bottom: 8),
                  child: Row(children: [
                    LevelBadge(t.level),
                    const SizedBox(width: 8),
                    if (def != null) Text(tx(def.name, lang), style: TextStyle(color: c.muted, fontWeight: FontWeight.w600)),
                    const Spacer(),
                    TextButton.icon(
                      onPressed: () => context.go('/practice-level/${t.level}'),
                      icon: const Icon(Icons.shuffle_rounded, size: 18),
                      label: Text(l.mixedPractice),
                    ),
                  ]),
                ));
              }
              children.add(Padding(
                padding: const EdgeInsets.only(bottom: 8),
                child: _TopicCard(topic: t),
              ));
            }

            return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: children);
          },
        ),
      ),
    );
  }
}

class _TopicCard extends StatelessWidget {
  final GrammarTopic topic;
  const _TopicCard({required this.topic});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    final c = context.c;
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final p = topic.point;
    final best = context.select<AppState, int?>((s) => s.practiceBest(practiceKey(topic.lesson.id, topic.sectionIndex)));
    final explanation = tx(p['explanation'], lang).replaceAll('\n', ' ');
    return Panel(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
      onTap: () => context.go('/grammar/${Uri.encodeComponent(topic.id)}'),
      child: Row(children: [
        Column(mainAxisSize: MainAxisSize.min, children: [
          LevelBadge(topic.level),
          const SizedBox(height: 6),
          PracticeStars(best),
        ]),
        const SizedBox(width: 12),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            // The section title names the topic; the point heading alone can
            // be generic ("Form", "Negative").
            if (tx(topic.sectionTitle, lang).trim().isNotEmpty)
              Text(tx(topic.sectionTitle, lang),
                  style: TextStyle(color: c.accent, fontWeight: FontWeight.w700, fontSize: 12.5),
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis),
            Text(tx(p['heading'], lang), style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
            const SizedBox(height: 2),
            Text(
              '${l.unitN(topic.lesson.unit)} · ${l.lessonN(topic.lesson.number)} · ${tx(topic.lesson.title, cfg.targetLanguageCode)}',
              style: TextStyle(color: c.muted, fontSize: 12.5),
              maxLines: 1,
              overflow: TextOverflow.ellipsis,
            ),
            if (explanation.isNotEmpty) ...[
              const SizedBox(height: 4),
              Text(explanation, maxLines: 2, overflow: TextOverflow.ellipsis, style: TextStyle(color: c.muted, fontSize: 13.5)),
            ],
          ]),
        ),
        if (Breakpoints.isPhone(context))
          IconButton(
            tooltip: l.practice,
            icon: Icon(Icons.quiz_rounded, color: c.accent),
            onPressed: () => context.go('/practice/${topic.lesson.id}/${topic.sectionIndex}'),
          )
        else
          TextButton.icon(
            icon: const Icon(Icons.quiz_rounded, size: 18),
            label: Text(l.practice),
            onPressed: () => context.go('/practice/${topic.lesson.id}/${topic.sectionIndex}'),
          ),
        Icon(Icons.chevron_right, color: c.muted),
      ]),
    );
  }
}

/// One grammar topic in full, with a button to its lesson.
class GrammarTopicScreen extends StatelessWidget {
  final String topicId;
  const GrammarTopicScreen({super.key, required this.topicId});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final blocked = accessBlock(context);
    if (blocked != null) return AppShell(child: blocked);
    final cfg = context.read<AppConfig>();
    final repo = context.watch<ContentRepository>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final isLive = context.select<AppState, bool>((s) => s.isLive);

    return AppShell(
      child: PageBody(
        child: FutureBuilder<List<GrammarTopic>>(
          future: GrammarIndex.load(repo, cfg),
          builder: (context, snap) {
            if (snap.error is ContentOffline && snap.data == null) return const OfflineNotice();
            if (snap.data == null) {
              return const Padding(padding: EdgeInsets.all(40), child: Center(child: CircularProgressIndicator()));
            }
            final t = snap.data!.where((x) => x.id == topicId).firstOrNull;
            if (t == null) return Text(l.notFound);
            // The lesson link opens the grammar section directly. The ?s=
            // index counts only sections visible in the current mode.
            final secs = t.lesson.sections;
            var visibleIndex = 0;
            for (var i = 0; i < t.sectionIndex; i++) {
              if (secs[i].visibleIn(live: isLive)) visibleIndex++;
            }
            return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              Breadcrumbs([
                (l.home, () => context.go('/')),
                (l.grammarTab, () => context.go('/grammar')),
                (tx(t.point['heading'], lang), null),
              ]),
              const SizedBox(height: 14),
              Row(children: [
                LevelBadge(t.level),
                const SizedBox(width: 10),
                Expanded(
                  child: Text(
                    l.fromLesson('${l.unitN(t.lesson.unit)} · ${l.lessonN(t.lesson.number)} · ${tx(t.lesson.title, cfg.targetLanguageCode)}'),
                    style: TextStyle(color: context.c.muted),
                  ),
                ),
              ]),
              if (tx(t.sectionTitle, lang).trim().isNotEmpty) ...[
                const SizedBox(height: 14),
                Text(tx(t.sectionTitle, lang), style: Theme.of(context).textTheme.headlineSmall),
              ],
              const SizedBox(height: 18),
              Panel(child: GrammarSection(section: Section({'type': 'grammar', 'points': [t.point]}))),
              const SizedBox(height: 16),
              Wrap(spacing: 10, runSpacing: 10, children: [
                FilledButton.icon(
                  icon: const Icon(Icons.quiz_rounded, size: 18),
                  label: Text(l.practice),
                  onPressed: () => context.go('/practice/${t.lesson.id}/${t.sectionIndex}'),
                ),
                OutlinedButton.icon(
                  icon: const Icon(Icons.school_outlined, size: 18),
                  label: Text(l.openLesson),
                  onPressed: () => context.go('/lesson/${t.lesson.id}?s=$visibleIndex'),
                ),
                OutlinedButton.icon(
                  icon: const Icon(Icons.menu_book_rounded, size: 18),
                  label: Text(l.grammarTab),
                  onPressed: () => context.go('/grammar'),
                ),
              ]),
            ]);
          },
        ),
      ),
    );
  }
}

/// A level filter chip that stays readable when selected.
Widget _chip(BuildContext context, String label, bool selected, VoidCallback onTap) => ChoiceChip(
      label: Text(label),
      selected: selected,
      onSelected: (_) => onTap(),
      showCheckmark: false,
      selectedColor: context.c.accent,
      labelStyle: TextStyle(
        color: selected ? Colors.white : context.c.ink,
        fontWeight: selected ? FontWeight.w700 : FontWeight.w500,
        fontSize: 13,
      ),
    );
