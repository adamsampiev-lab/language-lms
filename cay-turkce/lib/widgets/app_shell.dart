// The frame around every student screen: top bar + mode banner + page.
//
// Wide screens show the switches (live/self-study, language, light/dark)
// in the top bar. Phones show one settings button that opens a sheet with
// the same switches, so the bar never overflows.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';

import '../config/app_config.dart';
import '../data/auth_service.dart';
import '../data/live_service.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import 'brand_mark.dart';
import 'common.dart';

class AppShell extends StatelessWidget {
  final Widget child;

  /// Set false for screens that scroll themselves (e.g. two-pane lesson view).
  final bool scroll;
  const AppShell({super.key, required this.child, this.scroll = true});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final state = context.watch<AppState>();
    final l = AppLocalizations.of(context);
    final showModes = cfg.liveClassMode && cfg.selfStudyMode;

    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            const _TopBar(),
            const _LiveBanner(),
            if (showModes)
              Container(
                width: double.infinity,
                color: context.c.surface2,
                child: _Centered(
                  vertical: 10,
                  child: Text(state.isLive ? l.bannerLive : l.bannerSelf,
                      style: TextStyle(fontSize: 14, color: context.c.ink)),
                ),
              ),
            Expanded(child: scroll ? SingleChildScrollView(child: child) : child),
          ],
        ),
      ),
    );
  }
}

/// Account icon: opens the account page, or sign-in when signed out.
class _AccountButton extends StatelessWidget {
  const _AccountButton();

  @override
  Widget build(BuildContext context) {
    final auth = context.watch<AuthService>();
    final l = AppLocalizations.of(context);
    final signedIn = auth.isSignedIn && !auth.isTutor;
    return IconButton(
      tooltip: signedIn ? l.account : l.signIn,
      icon: Icon(signedIn ? Icons.account_circle : Icons.account_circle_outlined,
          color: signedIn ? context.c.accent : context.c.muted),
      onPressed: () => context.go(signedIn ? '/account' : '/sign-in'),
    );
  }
}

/// Live class strip: "You are teaching live · code K7M2QX  [End class]"
/// for the tutor, "Following your tutor live · code …  [Leave]" for students.
class _LiveBanner extends StatelessWidget {
  const _LiveBanner();

  @override
  Widget build(BuildContext context) {
    final live = context.watch<LiveService>();
    final l = AppLocalizations.of(context);
    final h = live.hosting, f = live.following;
    if (h == null && f == null) return const SizedBox.shrink();
    final c = context.c;
    return Container(
      width: double.infinity,
      color: c.heroBlock,
      child: _Centered(
        vertical: 6,
        child: Row(children: [
          Container(width: 9, height: 9, decoration: const BoxDecoration(color: Color(0xFFFF5A4E), shape: BoxShape.circle)),
          const SizedBox(width: 10),
          Expanded(
            child: Text(h != null ? l.hostingLive(h.code) : l.followingLive(f!.code),
                style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w600)),
          ),
          if ((h ?? f)!.meetingUrl.isNotEmpty)
            TextButton.icon(
              style: TextButton.styleFrom(foregroundColor: Colors.white),
              icon: const Icon(Icons.videocam_outlined, size: 18),
              onPressed: () => launchUrl(Uri.parse((h ?? f)!.meetingUrl), webOnlyWindowName: '_blank'),
              label: Text(h != null ? l.openCall : l.joinVideoCall),
            ),
          TextButton(
            style: TextButton.styleFrom(foregroundColor: Colors.white),
            onPressed: h != null ? live.end : live.leave,
            child: Text(h != null ? l.endLiveClass : l.leave),
          ),
        ]),
      ),
    );
  }
}

/// Same width rules as PageBody, with custom vertical padding.
class _Centered extends StatelessWidget {
  final Widget child;
  final double vertical;
  const _Centered({required this.child, required this.vertical});

  @override
  Widget build(BuildContext context) {
    final phone = Breakpoints.isPhone(context);
    return Align(
      alignment: Alignment.topCenter,
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 1120),
        child: Padding(
          padding: EdgeInsets.symmetric(horizontal: phone ? 16 : 32, vertical: vertical),
          child: Align(alignment: AlignmentDirectional.centerStart, child: child),
        ),
      ),
    );
  }
}

class _TopBar extends StatelessWidget {
  const _TopBar();

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final wide = !Breakpoints.isPhone(context);
    return Container(
      decoration: BoxDecoration(
        color: context.c.surface,
        border: Border(bottom: BorderSide(color: context.c.line)),
      ),
      child: Align(
        alignment: Alignment.topCenter,
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 1120),
          child: Padding(
            padding: EdgeInsets.symmetric(horizontal: wide ? 32 : 12, vertical: 10),
            child: Row(
              children: [
                InkWell(
                  borderRadius: BorderRadius.circular(8),
                  onTap: () => context.go('/'),
                  child: Padding(
                    padding: const EdgeInsets.all(4),
                    child: Row(mainAxisSize: MainAxisSize.min, children: [
                      const BrandMark(size: 32),
                      const SizedBox(width: 10),
                      AppNameText(cfg.appName, fontSize: 19),
                    ]),
                  ),
                ),
                const Spacer(),
                if (wide) ...[
                  const _Switches(),
                  const SizedBox(width: 8),
                ] else
                  IconButton(
                    tooltip: AppLocalizations.of(context).settings,
                    icon: const Icon(Icons.tune),
                    onPressed: () => _openSettingsSheet(context),
                  ),
                if (cfg.requireAccount || context.watch<AuthService>().profile != null) const _AccountButton(),
                IconButton(
                  tooltip: AppLocalizations.of(context).tutorArea,
                  icon: Icon(Icons.edit_note, color: context.c.muted),
                  onPressed: () => context.go('/tutor'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  void _openSettingsSheet(BuildContext context) {
    showModalBottomSheet(
      context: context,
      showDragHandle: true,
      backgroundColor: context.c.surface,
      builder: (_) => const Padding(
        padding: EdgeInsets.fromLTRB(20, 0, 20, 28),
        child: _Switches(vertical: true),
      ),
    );
  }
}

/// The three switches. Horizontal in the top bar, vertical in the sheet.
class _Switches extends StatelessWidget {
  final bool vertical;
  const _Switches({this.vertical = false});

  @override
  Widget build(BuildContext context) {
    final cfg = context.read<AppConfig>();
    final state = context.watch<AppState>();
    final l = AppLocalizations.of(context);

    final mode = (cfg.liveClassMode && cfg.selfStudyMode)
        ? PillToggle<StudyMode>(
            options: [(StudyMode.live, l.liveClass), (StudyMode.selfStudy, l.selfStudy)],
            value: state.mode,
            onChanged: state.setMode,
          )
        : null;
    final lang = cfg.uiLanguages.length > 1
        ? PillToggle<String>(
            options: [for (final u in cfg.uiLanguages) (u.code, u.label)],
            value: state.uiLang,
            onChanged: state.setUiLang,
          )
        : null;
    final theme = _ThemeToggle(state: state);

    if (!vertical) {
      return Row(mainAxisSize: MainAxisSize.min, children: [
        if (mode != null) ...[mode, const SizedBox(width: 10)],
        if (lang != null) ...[lang, const SizedBox(width: 10)],
        theme,
      ]);
    }
    Widget row(String label, Widget w) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 10),
          child: Row(children: [
            Expanded(child: Text(label, style: const TextStyle(fontWeight: FontWeight.w600))),
            w,
          ]),
        );
    return Column(mainAxisSize: MainAxisSize.min, children: [
      if (mode != null) row(l.mode, mode),
      if (lang != null) row(l.language, lang),
      row(l.appearance, theme),
    ]);
  }
}

class _ThemeToggle extends StatelessWidget {
  final AppState state;
  const _ThemeToggle({required this.state});

  @override
  Widget build(BuildContext context) {
    // "System" shows as whichever look is active right now; tapping picks
    // the other one explicitly.
    final effective = state.themeMode == ThemeMode.system
        ? (MediaQuery.platformBrightnessOf(context) == Brightness.dark ? ThemeMode.dark : ThemeMode.light)
        : state.themeMode;
    final l = AppLocalizations.of(context);
    return PillToggle<ThemeMode>(
      dense: true,
      options: [(ThemeMode.light, '☀ ${l.themeLight}'), (ThemeMode.dark, '☾ ${l.themeDark}')],
      value: effective,
      onChanged: state.setThemeMode,
    );
  }
}

/// App name with " & " shown in the accent colour (e.g. "Çay & Türkçe").
class AppNameText extends StatelessWidget {
  final String name;
  final double fontSize;
  const AppNameText(this.name, {super.key, this.fontSize = 18});

  @override
  Widget build(BuildContext context) {
    final style = Theme.of(context).textTheme.titleLarge!.copyWith(fontSize: fontSize);
    final parts = name.split('&');
    if (parts.length != 2) return Text(name, style: style);
    return Text.rich(TextSpan(style: style, children: [
      TextSpan(text: parts[0]),
      TextSpan(text: '&', style: TextStyle(color: context.c.accent)),
      TextSpan(text: parts[1]),
    ]));
  }
}
