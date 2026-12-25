// Simple section types: warm-up, words, grammar, listening, video
// and numbers. Plus the shared audio player and picture helper.

import 'dart:async';
import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:just_audio/just_audio.dart';
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';

import '../data/content_repository.dart';
import '../data/voice.dart';
import '../config/app_config.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/grammar_points.dart';
import '../utils/localized.dart';
import '../utils/speak.dart';
import '../widgets/live_sync.dart';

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
    final voice = context.watch<VoiceClips>();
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
          for (final (i, w0) in items.indexed)
            SizedBox(
              width: w,
              child: Container(
                padding: const EdgeInsets.symmetric(vertical: 10),
                decoration: BoxDecoration(border: Border(bottom: BorderSide(color: context.c.line))),
                child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  if (voice.word(tx((w0 as Map)[target], target), uploaded: w0['audioUrl']) case final url when isUsableUrl(url)) ...[
                    PlayButton(url: url, id: 'word$i'),
                    const SizedBox(width: 6),
                  ],
                  Expanded(child: Text(tx(w0[target], target), style: _targetStyle(context))),
                  const SizedBox(width: 12),
                  Expanded(
                    child: Text(tx(w0[meaningLang] ?? w0['en'], meaningLang),
                        style: TextStyle(color: context.c.muted, fontSize: 15)),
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
  /// Where the "Practice" button goes; null hides it.
  final String? practicePath;
  const GrammarSection({super.key, required this.section, this.practicePath});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final target = cfg.targetLanguageCode;
    final c = context.c;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (final p in grammarPoints(section.data, target)) ...[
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
              Text(tx(ex[target], target), style: const TextStyle(fontWeight: FontWeight.w600, fontSize: 16)),
              if (tx(ex['en'], lang).isNotEmpty) Text(tx(ex, lang == target ? 'en' : lang), style: TextStyle(color: c.muted)),
            ]),
          ),
        if (p['table'] is List) _GrammarTable(rows: p['table'] as List),
        const SizedBox(height: 22),
      ],
      if (practicePath != null)
        Align(
          alignment: AlignmentDirectional.centerStart,
          child: FilledButton.icon(
            onPressed: () => context.go(practicePath!),
            icon: const Icon(Icons.quiz_rounded, size: 18),
            label: Text(AppLocalizations.of(context).practiceThisGrammar),
          ),
        ),
    ]);
  }
}

class _GrammarTable extends StatelessWidget {
  final List rows;
  const _GrammarTable({required this.rows});

  @override
  Widget build(BuildContext context) {
    final c = context.c;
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
                    child: Text('$cell', style: TextStyle(fontWeight: r == 0 ? FontWeight.w700 : FontWeight.w400)),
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
    final cfg = context.read<AppConfig>();
    final cast = context.read<ContentRepository>().cast;
    final voice = context.watch<VoiceClips>();
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (final item in section.list('items'))
        Padding(
          padding: const EdgeInsets.only(bottom: 14),
          child: Container(
            decoration: BoxDecoration(border: Border.all(color: context.c.line), borderRadius: BorderRadius.circular(14)),
            padding: const EdgeInsets.all(14),
            child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              Text(tx(item['title'], cfg.targetLanguageCode),
                  style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
              const SizedBox(height: 8),
              AudioPlayerTile(url: voice.track(item as Map)),
              if (isUsableUrl(item['imageUrl'] as String?)) ...[
                const SizedBox(height: 10),
                ClipRRect(borderRadius: BorderRadius.circular(10), child: smartImage(item['imageUrl'] as String)),
              ],
              if (_script(item, cfg.targetLanguageCode, cast) case final text when text.isNotEmpty) _Transcript(text: text),
            ]),
          ),
        ),
    ]);
  }
}

/// What is said in a track: our script, or a transcript the tutor typed.
String _script(Map item, String target, Map<String, CastMember> cast) {
  final lines = item['script'] as List? ?? const [];
  if (lines.isEmpty) return tx(item['transcript'], target);
  final one = {for (final ln in lines) ln['speaker']}.length < 2;
  return [
    for (final ln in lines) one ? tx(ln[target], target) : '${cast[ln['speaker']]?.name ?? ln['speaker']}: ${tx(ln[target], target)}',
  ].join('\n');
}

class _Transcript extends StatefulWidget {
  final String text;
  const _Transcript({required this.text});
  @override
  State<_Transcript> createState() => _TranscriptState();
}

class _TranscriptState extends State<_Transcript> with LiveSync<_Transcript> {
  bool _open = false;
  late final String _key = 'transcript:${widget.text.hashCodeStable}';

  @override
  void initState() {
    super.initState();
    onLive(_key, (v) => _open = v == true);
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      TextButton(
        onPressed: () {
          setState(() => _open = !_open);
          sendLive(_key, _open);
        },
        child: Text(_open ? l.hideText : l.showText),
      ),
      if (_open) Text(widget.text, style: const TextStyle(height: 1.5)),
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

/// The player that sounds now. Only one does: starting another stops it.
_LivePlayer? _sounding;

/// Stops the recording that is playing, if any.
void stopRecording() => _sounding?._stop();

/// Plays one recording. During a live lesson play, pause and seek are
/// repeated on the other screens; the tutor's own player runs silently
/// (unless they turned the sound on), so both stay at the same place.
mixin _LivePlayer<T extends StatefulWidget> on LiveSync<T> {
  AudioPlayer? _player;
  bool _error = false;
  StreamSubscription? _sub;

  /// The tutor pressed play, but the browser wants a tap here first.
  bool _needsTap = false;

  String get url;
  String get playerId;

  /// Whether a recording stopped by another one goes on from the same place
  /// next time (long tracks) or starts again (single words and lines).
  bool get resumes => false;

  bool get playing => (_player?.playing ?? false) && _player?.processingState != ProcessingState.completed;

  @override
  void initState() {
    super.initState();
    live.addListener(_applyVolume);
    _follow();
  }

  late String _followed;
  late VoidCallback _unfollow;

  void _follow() {
    _followed = url;
    _unfollow = onLive('audio:$playerId', (v) {
      final [op as String, at as int] = v as List;
      op == 'play' ? _play(at, remote: true) : _pause(at);
    });
  }

  /// The recording can change under a player: the list of recordings may still
  /// be loading when a student opens the lesson from a link.
  @override
  void didUpdateWidget(T oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (url == _followed) return;
    _unfollow();
    if (_sounding == this) _sounding = null;
    _sub?.cancel();
    _player?.dispose();
    _player = null;
    _error = _needsTap = false;
    _follow();
  }

  void _applyVolume() => _player?.setVolume(live.muted ? 0 : 1);

  Future<AudioPlayer> _ensure() async {
    final old = _player;
    if (old != null) return old;
    final p = AudioPlayer();
    _player = p;
    _applyVolume();
    _sub = p.playerStateStream.listen((_) => mounted ? setState(() {}) : null);
    try {
      await p.setUrl(url);
    } catch (_) {
      if (mounted) setState(() => _error = true);
    }
    return p;
  }

  Future<void> _play(int fromMs, {bool remote = false}) async {
    if (_sounding != this) stopRecording();
    stopSpeaking();
    _sounding = this;
    final p = await _ensure();
    await p.seek(Duration(milliseconds: fromMs));
    // Another recording was started while this one was loading.
    if (_sounding != this) return;
    _needsTap = false;
    // play() only completes when the recording ends.
    unawaited(p.play().catchError((_) {}));
    if (!remote) return;
    await Future<void>.delayed(const Duration(milliseconds: 1500));
    final stuck = p.position.inMilliseconds <= fromMs + 50 && p.processingState == ProcessingState.ready;
    if (mounted && stuck && (_player?.playing ?? false)) {
      await p.pause();
      setState(() => _needsTap = true);
    }
  }

  void _stop() {
    _sounding = null;
    _needsTap = false;
    final ended = _player?.processingState == ProcessingState.completed;
    _pause(resumes && !ended ? _positionMs : 0);
  }

  Future<void> _pause(int atMs) async {
    if (_sounding == this) _sounding = null;
    final p = _player;
    if (p == null) return;
    await p.pause();
    await p.seek(Duration(milliseconds: atMs));
  }

  int get _positionMs => _player?.position.inMilliseconds ?? 0;

  void togglePlay() {
    if (playing) {
      final at = _positionMs;
      _pause(at);
      sendLive('audio:$playerId', ['pause', at]);
    } else {
      final at = _player?.processingState == ProcessingState.completed ? 0 : _positionMs;
      _play(at);
      // After "tap to listen" the others are already playing.
      if (!_needsTap) sendLive('audio:$playerId', ['play', at]);
    }
    setState(() {});
  }

  void seekTo(int ms) {
    _player?.seek(Duration(milliseconds: ms));
    sendLive('audio:$playerId', [playing ? 'play' : 'pause', ms]);
  }

  @override
  void dispose() {
    if (_sounding == this) _sounding = null;
    live.removeListener(_applyVolume);
    _sub?.cancel();
    _player?.dispose();
    super.dispose();
  }
}

/// A small play button for one line or one word.
class PlayButton extends StatefulWidget {
  final String url;

  /// Unique inside the section, e.g. "line3".
  final String id;
  const PlayButton({super.key, required this.url, required this.id});
  @override
  State<PlayButton> createState() => _PlayButtonState();
}

class _PlayButtonState extends State<PlayButton> with LiveSync<PlayButton>, _LivePlayer<PlayButton> {
  @override
  String get url => widget.url;
  @override
  String get playerId => widget.id;

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    return IconButton(
      tooltip: _error ? l.audioError : _needsTap ? l.liveTapToListen : l.listenAgain,
      visualDensity: VisualDensity.compact,
      padding: EdgeInsets.zero,
      constraints: const BoxConstraints(minWidth: 36, minHeight: 32),
      style: _needsTap ? IconButton.styleFrom(backgroundColor: c.accent, foregroundColor: c.onAccent) : null,
      color: _error ? c.bad : c.accent,
      icon: Icon(playing ? Icons.pause_circle_outline : Icons.volume_up_outlined, size: 22),
      onPressed: togglePlay,
    );
  }
}

/// A compact play / pause / seek bar.
class AudioPlayerTile extends StatefulWidget {
  final String url;
  const AudioPlayerTile({super.key, required this.url});
  @override
  State<AudioPlayerTile> createState() => _AudioPlayerTileState();
}

class _AudioPlayerTileState extends State<AudioPlayerTile> with LiveSync<AudioPlayerTile>, _LivePlayer<AudioPlayerTile> {
  @override
  String get url => widget.url;
  @override
  String get playerId => widget.url.hashCodeStable;
  @override
  bool get resumes => true;

  /// Where the thumb is while someone drags it.
  double? _drag;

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
    final bar = Row(children: [
      IconButton.filled(
        tooltip: playing ? l.pause : l.play,
        style: IconButton.styleFrom(backgroundColor: c.accent, foregroundColor: c.onAccent),
        icon: Icon(playing ? Icons.pause : Icons.play_arrow),
        onPressed: togglePlay,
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
                        value: max == 0 ? 0 : (_drag ?? pos.inMilliseconds.toDouble()).clamp(0, max),
                        max: max == 0 ? 1 : max,
                        activeColor: c.accent,
                        onChanged: max == 0 ? null : (v) => setState(() => _drag = v),
                        onChangeEnd: (v) {
                          _drag = null;
                          seekTo(v.round());
                        },
                      ),
                    ),
                    Text('${_fmt(pos)} / ${_fmt(total)}', style: TextStyle(color: c.muted, fontSize: 12)),
                  ]);
                },
              ),
      ),
    ]);
    if (!_needsTap) return bar;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      bar,
      Text(l.liveTapToListen, style: TextStyle(color: c.accent, fontWeight: FontWeight.w600)),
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

// ------------------------------------------------------------------ numbers
class NumbersSection extends StatelessWidget {
  final Section section;
  const NumbersSection({super.key, required this.section});

  @override
  Widget build(BuildContext context) {
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final c = context.c;
    final voice = context.watch<VoiceClips>();
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Wrap(spacing: 10, runSpacing: 10, children: [
        for (final pair in section.list('items'))
          Container(
            width: 120,
            padding: const EdgeInsets.symmetric(vertical: 10, horizontal: 12),
            decoration: BoxDecoration(color: c.surface2, borderRadius: BorderRadius.circular(10)),
            child: Column(children: [
              Text('${(pair as List)[0]}', style: TextStyle(fontSize: 22, fontWeight: FontWeight.w700, color: c.accent)),
              Text('${pair[1]}', textAlign: TextAlign.center, style: const TextStyle(fontWeight: FontWeight.w600)),
              if (voice.line('narrator', '${pair[1]}') case final url when url.isNotEmpty) PlayButton(url: url, id: 'n${pair[1]}'),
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
