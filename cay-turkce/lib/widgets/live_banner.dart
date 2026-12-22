// The strip under the top bar about live lessons.
//
//   Tutor, teaching:   code, open call, "sound here too", end
//   Student, following: big "Join the call" button, leave
//   Student, not in a lesson, whose group has started one: "Your group's
//   lesson has started" with a "Join" button, no code needed

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../data/auth_service.dart';
import '../data/live_service.dart';
import '../data/tutoring_service.dart';
import '../l10n/app_localizations.dart';
import '../theme/app_theme.dart';
import '../utils/share.dart';
import 'common.dart';
import 'live_start.dart';

class LiveBanner extends StatelessWidget {
  const LiveBanner({super.key});

  @override
  Widget build(BuildContext context) {
    final live = context.watch<LiveService>();
    final l = AppLocalizations.of(context);
    final host = live.hosting, follow = live.following;

    if (host != null) {
      return _Strip(
        text: host.groupName.isEmpty ? l.hostingLive(host.code) : l.hostingGroup(host.groupName),
        actions: [
          _SoundSwitch(live: live),
          if (host.meetingUrl.isNotEmpty) _button(Icons.videocam_outlined, l.openCall, () => openOutside(Uri.parse(host.meetingUrl))),
          _button(Icons.share_outlined, l.liveInvite, () => showLiveCode(context, host)),
          _button(Icons.stop_circle_outlined, l.endClass, () => live.end()),
        ],
      );
    }
    if (follow != null) {
      return _Strip(
        text: follow.groupName.isEmpty ? l.followingLive(follow.code) : l.followingGroup(follow.groupName),
        actions: [
          if (follow.meetingUrl.isNotEmpty) _BigJoin(label: l.joinCall, onTap: () => openOutside(Uri.parse(follow.meetingUrl))),
          _button(Icons.logout, l.leave, live.leave),
        ],
      );
    }
    if (context.select<AuthService, bool>((a) => a.isTutor)) return const SizedBox.shrink();
    final group = context.select<TutoringService, Group?>((t) => t.groups.where((g) => g.isLive).firstOrNull);
    if (group == null) return const SizedBox.shrink();
    return _Strip(
      text: l.groupLessonStarted(group.name),
      actions: [
        _BigJoin(
          label: l.join,
          onTap: () async {
            final ok = await live.join(group.liveCode);
            if (!ok && context.mounted) toast(context, l.liveNotFound);
          },
        ),
      ],
    );
  }

  static Widget _button(IconData icon, String label, VoidCallback onTap) => TextButton.icon(
        style: TextButton.styleFrom(foregroundColor: Colors.white, visualDensity: VisualDensity.compact),
        icon: Icon(icon, size: 18),
        label: Text(label),
        onPressed: onTap,
      );
}

class _BigJoin extends StatelessWidget {
  final String label;
  final VoidCallback onTap;
  const _BigJoin({required this.label, required this.onTap});

  @override
  Widget build(BuildContext context) => FilledButton.icon(
        style: FilledButton.styleFrom(
          padding: const EdgeInsets.symmetric(horizontal: 22, vertical: 14),
          textStyle: Theme.of(context).textTheme.labelLarge?.copyWith(fontSize: 16, fontWeight: FontWeight.w700),
        ),
        icon: const Icon(Icons.videocam, size: 22),
        label: Text(label),
        onPressed: onTap,
      );
}

/// "Sound here too": the tutor's own player is silent until this is on.
class _SoundSwitch extends StatelessWidget {
  final LiveService live;
  const _SoundSwitch({required this.live});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Tooltip(
      message: l.liveSoundHelp,
      child: InkWell(
        borderRadius: BorderRadius.circular(8),
        onTap: () => live.soundOn = !live.soundOn,
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 4),
          child: Row(mainAxisSize: MainAxisSize.min, children: [
            Icon(live.soundOn ? Icons.volume_up_outlined : Icons.volume_off_outlined, color: Colors.white, size: 18),
            const SizedBox(width: 6),
            Text(l.liveSound, style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w600)),
            const SizedBox(width: 4),
            SizedBox(
              height: 28,
              child: FittedBox(child: Switch(value: live.soundOn, onChanged: (v) => live.soundOn = v)),
            ),
          ]),
        ),
      ),
    );
  }
}

class _Strip extends StatelessWidget {
  final String text;
  final List<Widget> actions;
  const _Strip({required this.text, required this.actions});

  @override
  Widget build(BuildContext context) {
    final phone = Breakpoints.isPhone(context);
    final title = Row(mainAxisSize: MainAxisSize.min, children: [
      Container(width: 9, height: 9, decoration: const BoxDecoration(color: Color(0xFFFF5A4E), shape: BoxShape.circle)),
      const SizedBox(width: 10),
      Flexible(child: Text(text, style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w600))),
    ]);
    return Container(
      width: double.infinity,
      color: context.c.heroBlock,
      padding: EdgeInsets.symmetric(horizontal: phone ? 16 : 32, vertical: 8),
      child: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 1056),
          child: SizedBox(
            width: double.infinity,
            child: Wrap(
              alignment: WrapAlignment.spaceBetween,
              crossAxisAlignment: WrapCrossAlignment.center,
              spacing: 16,
              runSpacing: 6,
              children: [
                title,
                Wrap(spacing: 4, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: actions),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
