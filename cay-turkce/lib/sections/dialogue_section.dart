// Role-play dialogue: chat bubbles, "Read as" role picker, tap a line to
// see its translation (or show all translations at once).

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../data/voice.dart';
import '../config/app_config.dart';
import '../data/content_repository.dart';
import '../l10n/app_localizations.dart';
import '../models/content.dart';
import '../screens/unit_screen.dart' show SpeakerAvatar;
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../widgets/live_sync.dart';
import 'basic_sections.dart' show AudioPlayerTile, PlayButton, isUsableUrl;

class DialogueSection extends StatefulWidget {
  final Section section;
  const DialogueSection({super.key, required this.section});
  @override
  State<DialogueSection> createState() => _DialogueSectionState();
}

class _DialogueSectionState extends State<DialogueSection> with LiveSync<DialogueSection> {
  String? _role; // null = everyone
  bool _allTranslations = false;
  final Set<int> _open = {};

  @override
  void initState() {
    super.initState();
    onLive('role', (v) => _role = v as String?);
    onLive('all', (v) => _showAll(v == true));
    onLive('line', (v) => (v as List)[1] == true ? _open.add(v[0] as int) : _open.remove(v[0]));
  }

  void _setRole(String? role) {
    setState(() => _role = role);
    sendLive('role', role);
  }

  void _showAll(bool on) {
    _allTranslations = on;
    _open.clear();
  }

  void _toggleLine(int i) {
    setState(() => _open.contains(i) ? _open.remove(i) : _open.add(i));
    sendLive('line', [i, _open.contains(i)]);
  }

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final cast = context.read<ContentRepository>().cast;
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final c = context.c;
    final target = cfg.targetLanguageCode;
    final meaningLang = lang == target ? 'en' : lang;
    final d = widget.section.data;
    final lines = widget.section.list('lines');
    final voice = context.watch<VoiceClips>();

    final speakers = <String>[];
    for (final ln in lines) {
      final s = (ln['speaker'] ?? '') as String;
      if (s.isNotEmpty && !speakers.contains(s)) speakers.add(s);
    }
    String nameOf(String id) => cast[id]?.name ?? (id.isEmpty ? '' : id[0].toUpperCase() + id.substring(1));
    // Who sits on the right: the chosen role, or else the 2nd speaker.
    final rightSpeaker = _role ?? (speakers.length > 1 ? speakers[1] : null);

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      if (tx(d['setting'], lang).isNotEmpty) ...[
        Text(tx(d['setting'], lang), style: TextStyle(fontStyle: FontStyle.italic, color: c.muted, height: 1.45)),
        const SizedBox(height: 12),
      ],
      if (voice.dialogue(lines, target, uploaded: d['audioUrl']) case final url when isUsableUrl(url)) ...[
        AudioPlayerTile(url: url),
        const SizedBox(height: 12),
      ],
      Wrap(spacing: 8, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
        Text(l.readAs, style: TextStyle(color: c.muted)),
        _chip(l.everyone, _role == null, () => _setRole(null)),
        for (final s in speakers) _chip(nameOf(s), _role == s, () => _setRole(s)),
        const SizedBox(width: 8),
        TextButton.icon(
          icon: Icon(_allTranslations ? Icons.visibility_off_outlined : Icons.translate, size: 18),
          label: Text(_allTranslations ? l.hideTranslation : l.showTranslation),
          onPressed: () {
            setState(() => _showAll(!_allTranslations));
            sendLive('all', _allTranslations);
          },
        ),
      ]),
      const SizedBox(height: 14),
      for (var i = 0; i < lines.length; i++)
        _bubble(
          context,
          index: i,
          speakerId: (lines[i]['speaker'] ?? '') as String,
          name: nameOf((lines[i]['speaker'] ?? '') as String),
          text: tx(lines[i][target], target),
          translation: tx(lines[i][meaningLang] ?? lines[i]['en'], meaningLang),
          right: lines[i]['speaker'] == rightSpeaker,
          mine: _role != null && lines[i]['speaker'] == _role,
          audio: voice.line('${lines[i]['speaker'] ?? ''}', tx(lines[i][target], target), uploaded: lines[i]['audioUrl']),
        ),
    ]);
  }

  Widget _chip(String label, bool selected, VoidCallback onTap) {
    final c = context.c;
    return InkWell(
      borderRadius: BorderRadius.circular(99),
      onTap: onTap,
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 7),
        decoration: BoxDecoration(
          color: selected ? c.ink : c.surface,
          border: Border.all(color: selected ? c.ink : c.line),
          borderRadius: BorderRadius.circular(99),
        ),
        child: Text(label, style: TextStyle(fontWeight: FontWeight.w600, color: selected ? c.bg : c.ink, fontSize: 13)),
      ),
    );
  }

  Widget _bubble(BuildContext context,
      {required int index,
      required String speakerId,
      required String name,
      required String text,
      required String translation,
      required bool right,
      required bool mine,
      required String audio}) {
    final c = context.c;
    final showT = _allTranslations || _open.contains(index);
    final bubble = Flexible(
      child: GestureDetector(
        onTap: () => _toggleLine(index),
        child: Container(
          margin: const EdgeInsets.symmetric(horizontal: 10),
          padding: const EdgeInsets.fromLTRB(14, 8, 14, 10),
          decoration: BoxDecoration(
            color: right ? c.accentSoft : c.surface2,
            borderRadius: BorderRadius.circular(14),
            border: mine ? Border.all(color: c.accent, width: 1.5) : null,
          ),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(name, style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700, color: c.muted)),
            const SizedBox(height: 2),
            Row(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
              Flexible(child: Text(text, style: const TextStyle(fontSize: 17))),
              if (isUsableUrl(audio)) PlayButton(url: audio, id: 'line$index'),
            ]),
            if (showT && translation.isNotEmpty) ...[
              const SizedBox(height: 4),
              Text(translation, style: TextStyle(color: c.muted, fontSize: 14)),
            ],
          ]),
        ),
      ),
    );
    final avatar = SpeakerAvatar(name: name, id: speakerId, size: 32);
    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Row(
        mainAxisAlignment: right ? MainAxisAlignment.end : MainAxisAlignment.start,
        crossAxisAlignment: CrossAxisAlignment.start,
        children: right ? [const SizedBox(width: 40), bubble, avatar] : [avatar, bubble, const SizedBox(width: 40)],
      ),
    );
  }
}
