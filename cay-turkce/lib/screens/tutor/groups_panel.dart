// Tutor: the personal invitation (link and short code) and the groups, each
// with its own invitation and check boxes for the tutor's students.

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../data/auth_service.dart';
import '../../data/tutoring_service.dart';
import '../../l10n/app_localizations.dart';
import '../../theme/app_theme.dart';
import '../../utils/share.dart';
import '../../widgets/common.dart';
import 'tutor_home_screen.dart' show confirmDialog;

/// Link, code and share buttons of one invitation.
class InviteBox extends StatelessWidget {
  final String code;
  final String groupName;
  const InviteBox({super.key, required this.code, this.groupName = ''});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final link = appLink(context, '/invite/$code');
    final name = context.read<AuthService>().displayName;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      SelectableText(code,
          style: Theme.of(context).textTheme.headlineSmall?.copyWith(letterSpacing: 4, color: context.c.accent)),
      SelectableText(link, style: TextStyle(color: context.c.muted, fontSize: 13)),
      const SizedBox(height: 10),
      ShareButtons(
        text: groupName.isEmpty ? l.inviteShareText(name, code) : l.inviteShareGroup(name, groupName, code),
        link: link,
        copy: link,
      ),
    ]);
  }
}

/// "Invite your students" and "How students reach me".
class PersonalInvitePanel extends StatefulWidget {
  const PersonalInvitePanel({super.key});
  @override
  State<PersonalInvitePanel> createState() => _PersonalInvitePanelState();
}

class _PersonalInvitePanelState extends State<PersonalInvitePanel> {
  late final Future<String> _code = context.read<TutoringService>().personalInvite();
  bool _contacts = false;

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Panel(
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Text(l.myInvite, style: Theme.of(context).textTheme.titleLarge),
        const SizedBox(height: 4),
        Text(l.myInviteHelp, style: TextStyle(color: context.c.muted)),
        const SizedBox(height: 12),
        FutureBuilder<String>(
          future: _code,
          builder: (context, snap) => snap.hasData
              ? InviteBox(code: snap.data!)
              : snap.hasError
                  ? Text(l.errUnknown, style: TextStyle(color: context.c.bad))
                  : const LinearProgressIndicator(),
        ),
        const SizedBox(height: 8),
        Align(
          alignment: AlignmentDirectional.centerStart,
          child: TextButton.icon(
            icon: Icon(_contacts ? Icons.expand_less : Icons.expand_more, size: 18),
            label: Text(l.myContacts),
            onPressed: () => setState(() => _contacts = !_contacts),
          ),
        ),
        if (_contacts) const _ContactsForm(),
      ]),
    );
  }
}

class _ContactsForm extends StatefulWidget {
  const _ContactsForm();
  @override
  State<_ContactsForm> createState() => _ContactsFormState();
}

class _ContactsFormState extends State<_ContactsForm> {
  late final TutorCard _card = context.read<TutoringService>().card ?? const TutorCard();
  late final _telegram = TextEditingController(text: _card.telegram);
  late final _whatsapp = TextEditingController(text: _card.whatsapp);

  @override
  void dispose() {
    _telegram.dispose();
    _whatsapp.dispose();
    super.dispose();
  }

  Future<void> _save() async {
    final l = AppLocalizations.of(context);
    try {
      await context.read<TutoringService>().saveCard(telegram: _telegram.text.trim(), whatsapp: _whatsapp.text.trim());
      if (mounted) toast(context, l.saved);
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(l.myContactsHelp, style: TextStyle(color: context.c.muted, fontSize: 13)),
      const SizedBox(height: 10),
      Wrap(spacing: 10, runSpacing: 10, crossAxisAlignment: WrapCrossAlignment.center, children: [
        SizedBox(
          width: 220,
          child: TextField(controller: _telegram, maxLength: 60, decoration: InputDecoration(labelText: l.telegram, hintText: '@name', counterText: '')),
        ),
        SizedBox(
          width: 220,
          child: TextField(
              controller: _whatsapp,
              maxLength: 30,
              keyboardType: TextInputType.phone,
              decoration: InputDecoration(labelText: l.whatsapp, hintText: '+90 …', counterText: '')),
        ),
        FilledButton.tonal(onPressed: _save, child: Text(l.save)),
      ]),
    ]);
  }
}

class GroupsPanel extends StatelessWidget {
  /// The tutor's own students.
  final List<StudentProfile> students;
  const GroupsPanel({super.key, required this.students});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final t = context.watch<TutoringService>();
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Align(
        alignment: AlignmentDirectional.centerStart,
        child: FilledButton.icon(
          icon: const Icon(Icons.group_add_outlined, size: 18),
          label: Text(l.newGroup),
          onPressed: () async {
            final name = await _askName(context, l.newGroup, '');
            if (name == null || !context.mounted) return;
            try {
              await t.createGroup(name);
            } catch (e) {
              if (context.mounted) toast(context, l.saveFailed('$e'));
            }
          },
        ),
      ),
      const SizedBox(height: 14),
      if (t.groups.isEmpty) Text(l.groupsEmpty, style: TextStyle(color: context.c.muted)),
      for (final g in t.groups) ...[_GroupCard(g, students, key: ValueKey(g.id)), const SizedBox(height: 10)],
    ]);
  }
}

Future<String?> _askName(BuildContext context, String title, String current) {
  final l = AppLocalizations.of(context);
  final c = TextEditingController(text: current);
  void done(BuildContext ctx) {
    final v = c.text.trim();
    if (v.isNotEmpty) Navigator.pop(ctx, v);
  }

  return showDialog<String>(
    context: context,
    builder: (ctx) => AlertDialog(
      title: Text(title),
      content: TextField(
        controller: c,
        autofocus: true,
        maxLength: 60,
        decoration: InputDecoration(labelText: l.groupName),
        onSubmitted: (_) => done(ctx),
      ),
      actions: [
        TextButton(onPressed: () => Navigator.pop(ctx), child: Text(l.cancel)),
        FilledButton(onPressed: () => done(ctx), child: Text(l.save)),
      ],
    ),
  );
}

class _GroupCard extends StatefulWidget {
  final Group g;
  final List<StudentProfile> students;
  const _GroupCard(this.g, this.students, {super.key});
  @override
  State<_GroupCard> createState() => _GroupCardState();
}

class _GroupCardState extends State<_GroupCard> {
  bool _open = false;

  Future<void> _try(Future<void> Function() job) async {
    final l = AppLocalizations.of(context);
    try {
      await job();
    } catch (e) {
      if (mounted) toast(context, l.saveFailed('$e'));
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final c = context.c;
    final t = context.read<TutoringService>();
    final g = widget.g;
    final members = [for (final s in widget.students) if (s.groups.contains(g.id)) s];
    return Panel(
      padding: const EdgeInsets.all(16),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        InkWell(
          onTap: () => setState(() => _open = !_open),
          child: Row(children: [
            Icon(Icons.groups_outlined, color: c.accent),
            const SizedBox(width: 12),
            Expanded(child: Text(g.name, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w700))),
            Text(l.membersCount(members.length), style: TextStyle(color: c.muted)),
            Icon(_open ? Icons.expand_less : Icons.expand_more, color: c.muted),
          ]),
        ),
        if (_open) ...[
          const Divider(height: 26),
          Text(l.groupInvite, style: const TextStyle(fontWeight: FontWeight.w700)),
          Text(l.groupInviteHelp, style: TextStyle(color: c.muted, fontSize: 13)),
          const SizedBox(height: 8),
          InviteBox(code: g.invite, groupName: g.name),
          const SizedBox(height: 16),
          Text(l.members, style: const TextStyle(fontWeight: FontWeight.w700)),
          if (widget.students.isEmpty) Text(l.assignNoStudents, style: TextStyle(color: c.muted)),
          for (final s in widget.students)
            CheckboxListTile(
              contentPadding: EdgeInsets.zero,
              dense: true,
              controlAffinity: ListTileControlAffinity.leading,
              activeColor: c.accent,
              value: s.groups.contains(g.id),
              title: Text(s.label, style: const TextStyle(fontSize: 15)),
              onChanged: (v) => _try(() => t.setMember(g, s, v == true)),
            ),
          const SizedBox(height: 8),
          Wrap(spacing: 8, children: [
            TextButton(
              onPressed: () async {
                final name = await _askName(context, l.renameGroup, g.name);
                if (name != null) await _try(() => t.renameGroup(g, name));
              },
              child: Text(l.renameGroup),
            ),
            TextButton(
              style: TextButton.styleFrom(foregroundColor: c.bad),
              onPressed: () async {
                if (await confirmDialog(context, l.deleteGroupConfirm(g.name), l.delete)) await _try(() => t.deleteGroup(g, members));
              },
              child: Text(l.deleteGroup),
            ),
          ]),
        ],
      ]),
    );
  }
}
