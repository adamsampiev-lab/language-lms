// "Contact" and "Become a student".
//
// Contact details come from "contact" in app_config.json; every one is a
// link (email -> mail app, phone -> call, WhatsApp -> chat with a ready
// first message, social accounts -> their pages). Empty fields are hidden.
//
// Become a student (/enrol) shows the two ways to learn: self-study with
// the free trial (-> sign up) and one-to-one live classes (-> WhatsApp,
// email, or a booking link if the config has one).

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';

import '../config/app_config.dart';
import '../data/auth_service.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../utils/localized.dart';
import '../widgets/app_shell.dart';
import '../widgets/common.dart';

/// The contact details to show, or the example set in demo mode.
(ContactConfig, bool isExample) contactToShow(AppConfig cfg) =>
    cfg.contact.isEmpty && !cfg.usesFirebase ? (ContactConfig.example, true) : (cfg.contact, false);

String tutorDisplayName(AppConfig cfg) => cfg.tutorName.isEmpty ? cfg.appName : cfg.tutorName;

String _digits(String s) => s.replaceAll(RegExp(r'[^0-9]'), '');

Uri whatsAppUri(ContactConfig c, String text) =>
    Uri.parse('https://wa.me/${_digits(c.whatsapp)}?text=${Uri.encodeComponent(text)}');

Uri emailUri(String email, {String? subject, String? body}) => Uri(
      scheme: 'mailto',
      path: email,
      query: [
        if (subject != null) 'subject=${Uri.encodeComponent(subject)}',
        if (body != null) 'body=${Uri.encodeComponent(body)}',
      ].join('&'),
    );

/// A social field may be a handle ("kadir.tr", "@kadir") or a full URL.
Uri _profile(String value, String base) {
  if (value.startsWith('http')) return Uri.parse(value);
  return Uri.parse('$base${value.replaceFirst('@', '')}');
}

void _open(Uri u) => launchUrl(u, mode: LaunchMode.externalApplication);

/// Grid of contact tiles. Used on the home page and on /contact.
class ContactSection extends StatelessWidget {
  const ContactSection({super.key});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final l = AppLocalizations.of(context);
    final (c, example) = contactToShow(cfg);
    if (c.isEmpty) return const SizedBox.shrink();
    final name = tutorDisplayName(cfg);

    final tiles = <(IconData, String, String, Uri)>[
      if (c.whatsapp.isNotEmpty) (Icons.chat_outlined, l.whatsapp, c.whatsapp, whatsAppUri(c, tx(c.whatsappMessage, lang))),
      if (c.email.isNotEmpty) (Icons.mail_outline, l.email, c.email, emailUri(c.email)),
      if (c.phone.isNotEmpty) (Icons.call_outlined, l.phone, c.phone, Uri.parse('tel:${c.phone.replaceAll(' ', '')}')),
      if (c.instagram.isNotEmpty)
        (Icons.photo_camera_outlined, l.instagram, c.instagram.startsWith('http') ? 'Instagram' : '@${c.instagram.replaceFirst('@', '')}', _profile(c.instagram, 'https://instagram.com/')),
      if (c.telegram.isNotEmpty) (Icons.send_outlined, l.telegram, c.telegram, _profile(c.telegram, 'https://t.me/')),
      if (c.youtube.isNotEmpty) (Icons.smart_display_outlined, l.youtube, c.youtube.startsWith('http') ? 'YouTube' : c.youtube, _profile(c.youtube, 'https://youtube.com/@')),
      if (c.facebook.isNotEmpty) (Icons.facebook, l.facebook, c.facebook.startsWith('http') ? 'Facebook' : c.facebook, _profile(c.facebook, 'https://facebook.com/')),
      if (c.linkedin.isNotEmpty) (Icons.work_outline, l.linkedin, c.linkedin.startsWith('http') ? 'LinkedIn' : c.linkedin, _profile(c.linkedin, 'https://linkedin.com/in/')),
      if (c.website.isNotEmpty) (Icons.language, l.website, c.website.replaceFirst(RegExp(r'^https?://'), ''), Uri.parse(c.website.startsWith('http') ? c.website : 'https://${c.website}')),
    ];

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(l.contactTitle(name), style: Theme.of(context).textTheme.headlineSmall),
      const SizedBox(height: 4),
      Text(l.contactSub, style: TextStyle(color: context.c.muted)),
      if (tx(c.location, lang).isNotEmpty) ...[
        const SizedBox(height: 4),
        Row(children: [
          Icon(Icons.place_outlined, size: 16, color: context.c.muted),
          const SizedBox(width: 4),
          Text(tx(c.location, lang), style: TextStyle(color: context.c.muted)),
        ]),
      ],
      if (example) ...[const SizedBox(height: 8), Align(alignment: AlignmentDirectional.centerStart, child: Tag(l.exampleContactNote))],
      const SizedBox(height: 14),
      LayoutBuilder(builder: (context, box) {
        final cols = box.maxWidth >= 900 ? 3 : box.maxWidth >= 560 ? 2 : 1;
        const gap = 12.0;
        final w = (box.maxWidth - gap * (cols - 1)) / cols;
        return Wrap(spacing: gap, runSpacing: gap, children: [
          for (final (icon, label, value, uri) in tiles)
            SizedBox(
              width: w,
              child: Panel(
                padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                onTap: () => _open(uri),
                child: Row(children: [
                  Container(
                    width: 40,
                    height: 40,
                    decoration: BoxDecoration(color: context.c.accentSoft, borderRadius: BorderRadius.circular(10)),
                    child: Icon(icon, color: context.c.accent, size: 21),
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      Text(label, style: TextStyle(color: context.c.muted, fontSize: 12.5)),
                      Text(value, overflow: TextOverflow.ellipsis, style: const TextStyle(fontWeight: FontWeight.w600, fontSize: 15.5)),
                    ]),
                  ),
                  Icon(Icons.north_east, size: 16, color: context.c.muted),
                ]),
              ),
            ),
        ]);
      }),
    ]);
  }
}

/// Small links row at the bottom of the home page.
class SiteFooter extends StatelessWidget {
  const SiteFooter({super.key});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    final muted = TextStyle(color: context.c.muted, fontSize: 13);
    return Column(children: [
      Divider(color: context.c.line),
      const SizedBox(height: 6),
      Wrap(alignment: WrapAlignment.center, crossAxisAlignment: WrapCrossAlignment.center, spacing: 4, children: [
        Text('© ${DateTime.now().year} ${cfg.appName}', style: muted),
        TextButton(onPressed: () => context.go('/enrol'), child: Text(l.becomeStudent)),
        TextButton(onPressed: () => context.go('/contact'), child: Text(l.contact)),
        TextButton(onPressed: () => context.push('/privacy'), child: Text(l.privacyNotice)),
        TextButton(onPressed: () => context.push('/terms'), child: Text(l.termsOfUse)),
      ]),
    ]);
  }
}

class ContactScreen extends StatelessWidget {
  const ContactScreen({super.key});
  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final cfg = context.read<AppConfig>();
    final (c, _) = contactToShow(cfg);
    return AppShell(
      child: PageBody(
        maxWidth: 1000,
        child: !c.isEmpty
            ? const ContactSection()
            : Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(l.contactTitle(tutorDisplayName(cfg)), style: Theme.of(context).textTheme.headlineSmall),
                const SizedBox(height: 10),
                Text(l.contactSoon, style: TextStyle(color: context.c.muted, fontSize: 16, height: 1.5)),
              ]),
      ),
    );
  }
}

class EnrolScreen extends StatefulWidget {
  const EnrolScreen({super.key});
  @override
  State<EnrolScreen> createState() => _EnrolScreenState();
}

class _EnrolScreenState extends State<EnrolScreen> {
  String? _level; // level id, "beginner" or "unsure"

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final lang = context.select<AppState, String>((s) => s.uiLang);
    final auth = context.watch<AuthService>();
    final l = AppLocalizations.of(context);
    final (c, _) = contactToShow(cfg);
    final name = tutorDisplayName(cfg);
    final t = Theme.of(context).textTheme;
    final wide = MediaQuery.sizeOf(context).width >= 860;

    String levelLabel(String id) => switch (id) {
          'beginner' => l.levelBeginner,
          'unsure' => l.levelNotSure,
          _ => '$id · ${tx(cfg.levelById(id)?.name, lang)}',
        };
    String firstMessage() {
      final hello = tx(c.whatsappMessage, lang);
      final base = hello.isNotEmpty ? hello : l.enrolEmailSubject;
      return _level == null ? base : '$base\n${l.myLevelIs(levelLabel(_level!))}';
    }

    Widget bullet(String s) => Padding(
          padding: const EdgeInsets.only(bottom: 8),
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Icon(Icons.check_circle, size: 19, color: context.c.good),
            const SizedBox(width: 8),
            Expanded(child: Text(s, style: const TextStyle(height: 1.35))),
          ]),
        );

    Widget plan({
      required String title,
      required String sub,
      required String price,
      required List<String> bullets,
      required List<Widget> actions,
      Widget? extra,
      bool highlight = false,
    }) =>
        Panel(
          padding: const EdgeInsets.all(24),
          borderColor: highlight ? context.c.accent : null,
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(title, style: t.headlineSmall),
            const SizedBox(height: 4),
            Text(sub, style: TextStyle(color: context.c.muted)),
            if (price.isNotEmpty) ...[
              const SizedBox(height: 14),
              Text(price, style: t.titleLarge?.copyWith(color: context.c.accent)),
            ],
            const SizedBox(height: 16),
            ...bullets.map(bullet),
            if (extra != null) ...[const SizedBox(height: 8), extra],
            const SizedBox(height: 14),
            Wrap(spacing: 10, runSpacing: 10, children: actions),
          ]),
        );

    final self = plan(
      title: l.planSelfStudy,
      sub: l.planSelfStudySub,
      price: tx(cfg.payment.price, lang),
      bullets: [l.planSelf1, l.planSelf2, l.planSelf3],
      extra: Text(l.freeTrialNote(cfg.freeTrialDays), style: TextStyle(color: context.c.muted, fontSize: 13.5)),
      actions: [
        FilledButton(
          onPressed: () => context.go(auth.isSignedIn && !auth.isTutor ? '/access' : '/sign-up'),
          child: Text(auth.isSignedIn && !auth.isTutor ? l.howToPay : l.startFreeTrial),
        ),
      ],
    );

    final levelChips = Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(l.yourLevelOptional, style: const TextStyle(fontWeight: FontWeight.w600, fontSize: 13.5)),
      const SizedBox(height: 8),
      Wrap(spacing: 6, runSpacing: 6, children: [
        for (final id in ['beginner', ...cfg.levels.map((e) => e.id), 'unsure'])
          ChoiceChip(
            label: Text(id == 'beginner' || id == 'unsure' ? levelLabel(id) : id),
            selected: _level == id,
            onSelected: (v) => setState(() => _level = v ? id : null),
          ),
      ]),
    ]);

    final live = plan(
      title: l.planLive,
      sub: l.planLiveSub(name),
      price: tx(cfg.livePrice, lang),
      bullets: [l.planLive1, l.planLive2, l.planLive3],
      extra: levelChips,
      highlight: true,
      actions: [
        if (c.whatsapp.isNotEmpty)
          FilledButton.icon(
            icon: const Icon(Icons.chat_outlined, size: 18),
            label: Text(l.messageOnWhatsApp),
            onPressed: () => _open(whatsAppUri(c, firstMessage())),
          ),
        if (c.email.isNotEmpty)
          OutlinedButton.icon(
            icon: const Icon(Icons.mail_outline, size: 18),
            label: Text(l.sendEmail),
            onPressed: () => _open(emailUri(c.email, subject: '${cfg.appName}: ${l.enrolEmailSubject}', body: firstMessage())),
          ),
        if (c.bookingUrl.isNotEmpty)
          OutlinedButton.icon(
            icon: const Icon(Icons.event_available, size: 18),
            label: Text(l.bookATime),
            onPressed: () => _open(Uri.parse(c.bookingUrl)),
          ),
        if (c.whatsapp.isEmpty && c.email.isEmpty && c.bookingUrl.isEmpty)
          OutlinedButton(onPressed: () => context.go('/contact'), child: Text(l.contact)),
      ],
    );

    final steps = Panel(
      color: context.c.surface2,
      borderColor: Colors.transparent,
      padding: const EdgeInsets.all(22),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(l.howLiveWorks, style: t.titleLarge),
        const SizedBox(height: 12),
        for (final (i, s) in [l.liveStep1(name), l.liveStep2, l.liveStep3].indexed)
          Padding(
            padding: const EdgeInsets.only(bottom: 10),
            child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              CircleAvatar(
                radius: 13,
                backgroundColor: context.c.accent,
                child: Text('${i + 1}', style: TextStyle(color: context.c.onAccent, fontSize: 13, fontWeight: FontWeight.w700)),
              ),
              const SizedBox(width: 12),
              Expanded(child: Padding(padding: const EdgeInsets.only(top: 3), child: Text(s))),
            ]),
          ),
      ]),
    );

    return AppShell(
      child: PageBody(
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Text(l.becomeStudent, style: wide ? t.displaySmall : t.headlineMedium),
          const SizedBox(height: 6),
          Text(l.becomeStudentSub(name), style: TextStyle(color: context.c.muted, fontSize: 16.5)),
          const SizedBox(height: 24),
          if (wide)
            IntrinsicHeight(
              child: Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                Expanded(child: self),
                const SizedBox(width: 18),
                Expanded(child: live),
              ]),
            )
          else ...[self, const SizedBox(height: 16), live],
          const SizedBox(height: 18),
          steps,
          const SizedBox(height: 36),
          const ContactSection(),
        ]),
      ),
    );
  }
}
