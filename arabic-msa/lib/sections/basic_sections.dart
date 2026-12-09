// Simple section types: warm-up, words, grammar, listening, video,
// homework and numbers. Plus the shared audio player and picture helper.

import 'dart:async';
import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:just_audio/just_audio.dart';
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';

import '../config/app_config.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../utils/target_text.dart';

TextStyle _targetStyle(BuildContext c) => const TextStyle(fontSize: 17, fontWeight: FontWeight.w600);

// ------------------------------------------------------------------ warm-up
class WarmupSection extends StatelessWidget {
  final Section section;
  const WarmupSection({super.key, required this.section});

  @override
  Widget build(BuildContext context) {
    final lang = context.select<AppState, String>((s) => s.uiLang);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (final p in section.list('prompts'))
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Icon(Icons.chat_bubble_outline, size: 20, color: context.c.accent),
            const SizedBox(width: 12),
            Expanded(child: Text(tx(p, lang), style: const TextStyle(fontSize: 16, height: 1.45))),
          ]),
        ),
    ]);
  }
}

// -------------------------------------------------------------------- words
class VocabularySection extends StatelessWidget {
  final Lesson lesson;
  final Section section;
  const VocabularySection({super.key, required this.lesson, required this.section});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final target = cfg.targetLanguageCode;
    final items = section.list('items');
    // The meaning is shown in the interface language when available,
    // otherwise in English.
    final meaningLang = lang == target ? 'en' : lang;

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Align(
        alignment: AlignmentDirectional.centerStart,
        child: FilledButton.icon(
          icon: const Icon(Icons.style_outlined, size: 18),
          label: Text(l.memorizeWords),
          onPressed: items.isEmpty ? null : () => context.go('/lesson/${lesson.id}/words'),
        ),
      ),
      const SizedBox(height: 16),
      LayoutBuilder(builder: (context, box) {
        final cols = box.maxWidth >= 640 ? 2 : 1;
        final w = (box.maxWidth - 12 * (cols - 1)) / cols;
        return Wrap(spacing: 12, runSpacing: 0, children: [
          for (final w0 in items)
            SizedBox(
              width: w,
              child: Container(
                padding: const EdgeInsets.symmetric(vertical: 10),
                decoration: BoxDecoration(border: Border(bottom: BorderSide(color: context.c.line))),
                child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Expanded(
                    // Word and transliteration centred on one axis, as in the dialogue.
                    child: Column(crossAxisAlignment: CrossAxisAlignment.center, children: [
                      TargetText((w0 as Map)[target], textAlign: TextAlign.center, style: _targetStyle(context)),
                      TranslitText(w0, textAlign: TextAlign.center),
                    ]),
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: Text(tx(w0[meaningLang] ?? w0['en'], meaningLang),
                        style: TextStyle(color: context.c.ink.withValues(alpha: 0.85), fontSize: 16)),
                  ),
                ]),
              ),
            ),
        ]);
      }),
    ]);
  }
}

// ------------------------------------------------------------------ grammar
class GrammarSection extends StatelessWidget {
  final Section section;
  const GrammarSection({super.key, required this.section});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final target = cfg.targetLanguageCode;
    final c = context.c;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (final p in section.list('points')) ...[
        Text(tx(p['heading'], lang), style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.w700)),
        const SizedBox(height: 6),
        Text(tx(p['explanation'], lang), style: const TextStyle(height: 1.5)),
        const SizedBox(height: 10),
        for (final ex in (p['examples'] as List? ?? const []))
          Container(
            margin: const EdgeInsets.only(bottom: 8),
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
            decoration: BoxDecoration(
              border: BorderDirectional(start: BorderSide(color: c.accent, width: 3)),
              color: c.surface2,
              borderRadius: BorderRadius.circular(6),
            ),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              TargetText(ex[target], style: const TextStyle(fontWeight: FontWeight.w600, fontSize: 16)),
              TranslitText(ex),
              if (tx(ex['en'], lang).isNotEmpty)
                Text(tx(ex, lang == target ? 'en' : lang), style: TextStyle(color: c.ink.withValues(alpha: 0.85), fontSize: 15)),
            ]),
          ),
        if (p['table'] is List) _GrammarTable(rows: p['table'] as List),
        const SizedBox(height: 22),
      ],
    ]);
  }
}

class _GrammarTable extends StatelessWidget {
  final List rows;
  const _GrammarTable({required this.rows});

  @override
  Widget build(BuildContext context) {
    final c = context.c;
    // A cell is a plain string, or a localized map ({"en": .., "ru": ..}).
    final lang = context.select<AppState, String>((s) => s.uiLang);
    return SingleChildScrollView(
      scrollDirection: Axis.horizontal,
      child: Table(
        defaultColumnWidth: const IntrinsicColumnWidth(),
        border: TableBorder.all(color: c.line, borderRadius: BorderRadius.circular(8)),
        children: [
          for (var r = 0; r < rows.length; r++)
            TableRow(
              decoration: BoxDecoration(color: r == 0 ? c.surface2 : null),
              children: [
                for (final cell in rows[r] as List)
                  Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 9),
                    child: AutoText(cell is Map ? tx(cell, lang) : '$cell',
                        alignToUi: false,
                        // Arabic cells (letters, marks) a little larger, so the marks are easy to see
                        style: TextStyle(
                            fontWeight: r == 0 ? FontWeight.w700 : FontWeight.w400,
                            fontSize: r > 0 && hasRtl(cell is Map ? tx(cell, lang) : '$cell') ? 19 : 14)),
                  ),
              ],
            ),
        ],
      ),
    );
  }
}

// ---------------------------------------------------------------- listening
class ListeningSection extends StatelessWidget {
  final Section section;
  const ListeningSection({super.key, required this.section});

  @override
  Widget build(BuildContext context) {
    final lang = context.select<AppState, String>((s) => s.uiLang);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (final item in section.list('items'))
        Padding(
          padding: const EdgeInsets.only(bottom: 14),
          child: Container(
            decoration: BoxDecoration(border: Border.all(color: context.c.line), borderRadius: BorderRadius.circular(14)),
            padding: const EdgeInsets.all(14),
            child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              TargetText(item['title'],
                  style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
              const SizedBox(height: 8),
              AudioPlayerTile(url: (item['audioUrl'] ?? item['audioFile'] ?? '') as String),
              if (isUsableUrl(item['imageUrl'] as String?)) ...[
                const SizedBox(height: 10),
                ClipRRect(borderRadius: BorderRadius.circular(10), child: smartImage(item['imageUrl'] as String)),
              ],
              if (tx(item['transcript'], lang).isNotEmpty) _Transcript(text: item['transcript']),
            ]),
          ),
        ),
    ]);
  }
}

class _Transcript extends StatefulWidget {
  final dynamic text; // localized map; the target-language text is shown
  const _Transcript({required this.text});
  @override
  State<_Transcript> createState() => _TranscriptState();
}

class _TranscriptState extends State<_Transcript> {
  bool _open = false;
  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      TextButton(
        onPressed: () => setState(() => _open = !_open),
        child: Text(_open ? l.hideTranslation : l.showTranslation),
      ),
      if (_open) TargetText(widget.text, style: const TextStyle(height: 1.5)),
    ]);
  }
}

/// True for URLs the app can actually load (uploaded files, web links).
/// Seed content may still hold file paths from the tutor's PC, which only
/// become playable after upload.
bool isUsableUrl(String? u) =>
    u != null && (u.startsWith('http://') || u.startsWith('https://') || u.startsWith('data:'));

/// Image from an http(s) URL or a demo-mode data: URL.
Widget smartImage(String url, {BoxFit fit = BoxFit.contain, double? height}) {
  if (url.startsWith('data:')) {
    final comma = url.indexOf(',');
    return Image.memory(base64Decode(url.substring(comma + 1)), fit: fit, height: height);
  }
  return Image.network(url, fit: fit, height: height);
}

/// A compact play / pause / seek bar.
class AudioPlayerTile extends StatefulWidget {
  final String url;
  const AudioPlayerTile({super.key, required this.url});
  @override
  State<AudioPlayerTile> createState() => _AudioPlayerTileState();
}

class _AudioPlayerTileState extends State<AudioPlayerTile> {
  AudioPlayer? _player;
  bool _error = false;
  StreamSubscription? _sub;

  Future<AudioPlayer> _ensure() async {
    if (_player != null) return _player!;
    final p = AudioPlayer();
    _player = p;
    try {
      await p.setUrl(widget.url);
    } catch (_) {
      if (mounted) setState(() => _error = true);
    }
    _sub = p.playerStateStream.listen((_) => mounted ? setState(() {}) : null);
    return p;
  }

  @override
  void dispose() {
    _sub?.cancel();
    _player?.dispose();
    super.dispose();
  }

  String _fmt(Duration d) => '${d.inMinutes}:${(d.inSeconds % 60).toString().padLeft(2, '0')}';

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    if (!isUsableUrl(widget.url)) {
      return Row(children: [
        Icon(Icons.music_off_outlined, color: c.muted, size: 20),
        const SizedBox(width: 8),
        Text(l.audioMissing, style: TextStyle(color: c.muted)),
      ]);
    }
    if (_error) return Text(l.audioError, style: TextStyle(color: c.bad));
    final p = _player;
    final playing = p?.playing ?? false;
    return Row(children: [
      IconButton.filled(
        style: IconButton.styleFrom(backgroundColor: c.accent, foregroundColor: c.onAccent),
        icon: Icon(playing ? Icons.pause : Icons.play_arrow),
        onPressed: () async {
          final pl = await _ensure();
          if (pl.playing) {
            await pl.pause();
          } else {
            if (pl.processingState == ProcessingState.completed) await pl.seek(Duration.zero);
            unawaited(pl.play());
          }
          setState(() {});
        },
      ),
      const SizedBox(width: 8),
      Expanded(
        child: p == null
            ? Slider(value: 0, onChanged: null)
            : StreamBuilder<Duration>(
                stream: p.positionStream,
                builder: (context, snap) {
                  final pos = snap.data ?? Duration.zero;
                  final total = p.duration ?? Duration.zero;
                  final max = total.inMilliseconds.toDouble();
                  return Row(children: [
                    Expanded(
                      child: Slider(
                        value: max == 0 ? 0 : pos.inMilliseconds.clamp(0, max).toDouble(),
                        max: max == 0 ? 1 : max,
                        activeColor: c.accent,
                        onChanged: max == 0 ? null : (v) => p.seek(Duration(milliseconds: v.round())),
                      ),
                    ),
                    Text('${_fmt(pos)} / ${_fmt(total)}', style: TextStyle(color: c.muted, fontSize: 12)),
                  ]);
                },
              ),
      ),
    ]);
  }
}

// -------------------------------------------------------------------- video
/// Videos are links to YouTube or Vimeo (unlisted is fine), so big files
/// never cost storage or bandwidth on the tutor's Firebase bill.
class VideoSection extends StatelessWidget {
  final Section section;
  const VideoSection({super.key, required this.section});

  static String? youtubeId(String url) {
    final u = Uri.tryParse(url);
    if (u == null) return null;
    if (u.host.contains('youtu.be')) return u.pathSegments.firstOrNull;
    if (u.host.contains('youtube.com')) {
      if (u.queryParameters['v'] != null) return u.queryParameters['v'];
      final i = u.pathSegments.indexWhere((s) => s == 'embed' || s == 'shorts' || s == 'live');
      if (i >= 0 && i + 1 < u.pathSegments.length) return u.pathSegments[i + 1];
    }
    return null;
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final lang = context.select<AppState, String>((s) => s.uiLang);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (final v in section.list('items')) ...[
        _VideoCard(url: (v['url'] ?? '') as String, title: tx(v['title'], lang), label: l.watchVideo),
        const SizedBox(height: 12),
      ],
    ]);
  }
}

class _VideoCard extends StatelessWidget {
  final String url, title, label;
  const _VideoCard({required this.url, required this.title, required this.label});

  @override
  Widget build(BuildContext context) {
    final id = VideoSection.youtubeId(url);
    final c = context.c;
    return InkWell(
      borderRadius: BorderRadius.circular(14),
      onTap: url.isEmpty ? null : () => launchUrl(Uri.parse(url), webOnlyWindowName: '_blank'),
      child: Container(
        decoration: BoxDecoration(border: Border.all(color: c.line), borderRadius: BorderRadius.circular(14)),
        clipBehavior: Clip.antiAlias,
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          AspectRatio(
            aspectRatio: 16 / 9,
            child: Stack(fit: StackFit.expand, children: [
              Container(color: c.heroBlock),
              if (id != null)
                Image.network('https://img.youtube.com/vi/$id/hqdefault.jpg',
                    fit: BoxFit.cover, errorBuilder: (_, _, _) => const SizedBox()),
              Center(
                child: CircleAvatar(
                  radius: 30,
                  backgroundColor: c.accent,
                  child: Icon(Icons.play_arrow, color: c.onAccent, size: 36),
                ),
              ),
            ]),
          ),
          Padding(
            padding: const EdgeInsets.all(12),
            child: Row(children: [
              Expanded(child: Text(title.isEmpty ? label : title, style: const TextStyle(fontWeight: FontWeight.w600))),
              Icon(Icons.open_in_new, size: 16, color: c.muted),
            ]),
          ),
        ]),
      ),
    );
  }
}

// ----------------------------------------------------------------- homework
class HomeworkSection extends StatelessWidget {
  final Section section;
  const HomeworkSection({super.key, required this.section});

  @override
  Widget build(BuildContext context) {
    final lang = context.select<AppState, String>((s) => s.uiLang);
    return Text(tx(section.data['task'], lang), style: const TextStyle(fontSize: 16, height: 1.5));
  }
}

// ------------------------------------------------------------------ numbers
class NumbersSection extends StatelessWidget {
  final Section section;
  const NumbersSection({super.key, required this.section});

  @override
  Widget build(BuildContext context) {
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final c = context.c;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Wrap(spacing: 10, runSpacing: 10, children: [
        for (final pair in section.list('items'))
          Container(
            width: 120,
            padding: const EdgeInsets.symmetric(vertical: 10, horizontal: 12),
            decoration: BoxDecoration(color: c.surface2, borderRadius: BorderRadius.circular(10)),
            child: Column(children: [
              Text('${(pair as List)[0]}', style: TextStyle(fontSize: 22, fontWeight: FontWeight.w700, color: c.accent)),
              Text('${pair[1]}', style: const TextStyle(fontWeight: FontWeight.w600)),
            ]),
          ),
      ]),
      if (tx(section.data['note'], lang).isNotEmpty) ...[
        const SizedBox(height: 14),
        Text(tx(section.data['note'], lang), style: TextStyle(color: c.muted, height: 1.45)),
      ],
    ]);
  }
}
