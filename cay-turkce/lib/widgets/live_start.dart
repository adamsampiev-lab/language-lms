// Tutor: starting a lesson.
//
// The first time a short wizard asks for the video call: which platform, the
// link of the room, and whether to remember it. From then on there is one big
// "Start lesson" button: it opens the saved room and starts the live lesson
// in the same tap. The room is kept on the tutor's card (tutorCards/{uid}),
// so it is there on every device.

import 'dart:math';

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../data/live_service.dart';
import '../data/tutoring_service.dart';
import '../l10n/app_localizations.dart';
import '../theme/app_theme.dart';
import '../utils/share.dart';
import 'common.dart';

/// Video-call services the wizard knows. [host] finds the name of a saved
/// link; [create] is the page where a new room is made.
enum CallPlatform {
  zoom('Zoom', 'zoom.', 'https://zoom.us/start/videomeeting'),
  meet('Google Meet', 'meet.google.', 'https://meet.google.com/new'),
  jitsi('Jitsi', 'jit.si', ''),
  teams('Teams', 'teams.', 'https://teams.live.com/'),
  telemost('Telemost', 'telemost.', 'https://telemost.yandex.com/'),
  other('', '', '');

  final String label, host, create;
  const CallPlatform(this.label, this.host, this.create);

  static CallPlatform of(String url) {
    final h = Uri.tryParse(url)?.host ?? '';
    return values.firstWhere((p) => p.host.isNotEmpty && h.contains(p.host), orElse: () => other);
  }
}

/// The start panel: on the home page and on every lesson. Hidden while a
/// lesson is running (the live banner takes over).
class LiveStartPanel extends StatefulWidget {
  const LiveStartPanel({super.key});
  @override
  State<LiveStartPanel> createState() => _LiveStartPanelState();
}

class _LiveStartPanelState extends State<LiveStartPanel> {
  String _groupId = '';
  bool _busy = false;

  /// [room] must be opened straight from the tap, or browsers block it.
  Future<void> _start(String room) async {
    if (_busy) return;
    final live = context.read<LiveService>();
    final l = AppLocalizations.of(context);
    final group = context.read<TutoringService>().groups.where((g) => g.id == _groupId).firstOrNull;
    final route = GoRouterState.of(context).uri.toString();
    if (room.isNotEmpty) openOutside(Uri.parse(room)).ignore();
    setState(() => _busy = true);
    try {
      await live.start(route, meetingUrl: room, groupId: group?.id ?? '', groupName: group?.name ?? '');
      if (mounted && group == null) showLiveCode(context, live.hosting!);
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  Future<void> _wizard() async {
    final tutoring = context.read<TutoringService>();
    await showDialog<void>(
      context: context,
      builder: (_) => _RoomWizard(
        saved: tutoring.card?.room ?? '',
        onStart: (room, remember) {
          _start(room);
          if (remember) tutoring.saveCard(room: room).ignore();
        },
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    if (context.watch<LiveService>().inLesson) return const SizedBox.shrink();
    final tutoring = context.watch<TutoringService>();
    final room = tutoring.card?.room ?? '';
    final groups = tutoring.groups;
    final platform = CallPlatform.of(room);

    return Panel(
      borderColor: c.accent,
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        if (groups.isNotEmpty) ...[
          Wrap(spacing: 8, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
            Text(l.liveForWhom, style: TextStyle(color: c.muted)),
            ChoiceChip(label: Text(l.liveForCode), selected: _groupId.isEmpty, onSelected: (_) => setState(() => _groupId = '')),
            for (final g in groups)
              ChoiceChip(label: Text(l.liveForGroup(g.name)), selected: _groupId == g.id, onSelected: (_) => setState(() => _groupId = g.id)),
          ]),
          const SizedBox(height: 14),
        ],
        Wrap(spacing: 10, runSpacing: 10, crossAxisAlignment: WrapCrossAlignment.center, children: [
          FilledButton.icon(
            style: FilledButton.styleFrom(
              padding: const EdgeInsets.symmetric(horizontal: 28, vertical: 18),
              textStyle: Theme.of(context).textTheme.labelLarge?.copyWith(fontSize: 18, fontWeight: FontWeight.w700),
            ),
            icon: const Icon(Icons.videocam, size: 24),
            label: Text(l.startLesson),
            onPressed: _busy ? null : () => room.isEmpty ? _wizard() : _start(room),
          ),
          if (room.isNotEmpty) TextButton(onPressed: _busy ? null : _wizard, child: Text(l.change)),
          TextButton(onPressed: _busy ? null : () => _start(''), child: Text(l.startWithoutCall)),
        ]),
        const SizedBox(height: 8),
        Text(
          room.isEmpty
              ? l.startLessonFirst
              : l.startLessonRoom(platform == CallPlatform.other ? (Uri.tryParse(room)?.host ?? room) : platform.label),
          style: TextStyle(color: c.muted, fontSize: 13),
        ),
      ]),
    );
  }
}

/// The code and link of a running lesson, to send to students.
void showLiveCode(BuildContext context, LiveSession s) {
  final l = AppLocalizations.of(context);
  final link = appLink(context, '/join/${s.code}');
  showDialog<void>(
    context: context,
    builder: (ctx) => AlertDialog(
      title: Text(l.classCode),
      content: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
        SelectableText(s.code, style: Theme.of(ctx).textTheme.displaySmall?.copyWith(letterSpacing: 6, color: ctx.c.accent)),
        const SizedBox(height: 6),
        SelectableText(link, style: TextStyle(color: ctx.c.muted)),
        const SizedBox(height: 14),
        ShareButtons(text: l.liveShareText(s.code), link: link, copy: link),
        const SizedBox(height: 14),
        Text(l.liveHostHelp),
      ]),
      actions: [FilledButton(onPressed: () => Navigator.pop(ctx), child: Text(l.close))],
    ),
  );
}

class _RoomWizard extends StatefulWidget {
  final String saved;
  final void Function(String room, bool remember) onStart;
  const _RoomWizard({required this.saved, required this.onStart});
  @override
  State<_RoomWizard> createState() => _RoomWizardState();
}

class _RoomWizardState extends State<_RoomWizard> {
  CallPlatform? _platform;
  late final _link = TextEditingController(text: widget.saved);
  bool _remember = true;
  String? _error;

  @override
  void dispose() {
    _link.dispose();
    super.dispose();
  }

  void _choose(CallPlatform p) => setState(() {
        _platform = p;
        _error = null;
        if (CallPlatform.of(_link.text) != p) _link.clear();
        // Jitsi rooms need no sign-up: any hard-to-guess name is a room.
        if (p == CallPlatform.jitsi && _link.text.isEmpty) {
          final r = Random.secure();
          _link.text = 'https://meet.jit.si/lesson-${List.generate(12, (_) => 'abcdefghjkmnpqrstuvwxyz23456789'[r.nextInt(31)]).join()}';
        }
      });

  /// Accepts "zoom.us/j/1" as well as the full address.
  static String? _clean(String raw) {
    var t = raw.trim();
    if (t.isEmpty) return null;
    if (t.startsWith('http://')) return null;
    if (!t.startsWith('https://')) t = 'https://$t';
    final u = Uri.tryParse(t);
    return u == null || !u.host.contains('.') || t.contains(' ') || t.length > 500 ? null : t;
  }

  void _start() {
    final room = _clean(_link.text);
    if (room == null) return setState(() => _error = AppLocalizations.of(context).meetingInvalid);
    Navigator.pop(context);
    widget.onStart(room, _remember);
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final p = _platform;
    return AlertDialog(
      title: Text(p == null ? l.roomStep1 : l.roomStep2),
      content: SizedBox(
        width: 460,
        child: p == null
            ? Wrap(spacing: 10, runSpacing: 10, children: [
                for (final x in CallPlatform.values)
                  OutlinedButton.icon(
                    style: OutlinedButton.styleFrom(padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 16)),
                    icon: Icon(x == CallPlatform.other ? Icons.link : Icons.videocam_outlined, size: 20),
                    label: Text(x == CallPlatform.other ? l.roomOther : x.label),
                    onPressed: () => _choose(x),
                  ),
              ])
            : Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(p == CallPlatform.jitsi ? l.roomJitsiHelp : l.roomPasteHelp),
                const SizedBox(height: 12),
                if (p.create.isNotEmpty) ...[
                  OutlinedButton.icon(
                    icon: const Icon(Icons.open_in_new, size: 18),
                    label: Text(l.roomCreate(p.label)),
                    onPressed: () => openOutside(Uri.parse(p.create)),
                  ),
                  const SizedBox(height: 12),
                ],
                TextField(
                  controller: _link,
                  autofocus: true,
                  keyboardType: TextInputType.url,
                  decoration: InputDecoration(labelText: l.roomLink, hintText: 'https://…', errorText: _error),
                  onSubmitted: (_) => _start(),
                ),
                const SizedBox(height: 8),
                CheckboxListTile(
                  contentPadding: EdgeInsets.zero,
                  controlAffinity: ListTileControlAffinity.leading,
                  activeColor: c.accent,
                  value: _remember,
                  onChanged: (v) => setState(() => _remember = v == true),
                  title: Text(l.roomRemember),
                ),
              ]),
      ),
      actions: [
        if (p != null) TextButton(onPressed: () => setState(() => _platform = null), child: Text(l.back)),
        TextButton(onPressed: () => Navigator.pop(context), child: Text(l.cancel)),
        if (p != null) FilledButton(onPressed: _start, child: Text(l.startLesson)),
      ],
    );
  }
}
