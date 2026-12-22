// Links to pages of the app, and sharing them.

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';

import '../config/app_config.dart';
import '../l10n/app_localizations.dart';
import '../widgets/common.dart';

/// The full address of a page of the app, e.g. appLink(context, '/join/K7M2QX').
String appLink(BuildContext context, String path) {
  if (kIsWeb) return '${Uri.base.origin}${Uri.base.path}#$path';
  final base = context.read<AppConfig>().webAppUrl;
  return '${base.endsWith('/') ? base : '$base/'}#$path';
}

Future<void> openOutside(Uri u) => launchUrl(u, webOnlyWindowName: '_blank', mode: LaunchMode.externalApplication);

/// Telegram's "choose a chat" page with the text ready.
Uri telegramShare(String text, String link) =>
    Uri.parse('https://t.me/share/url?url=${Uri.encodeComponent(link)}&text=${Uri.encodeComponent(text)}');

/// A message to one person, or WhatsApp's "choose a chat" when [to] is empty.
Uri whatsAppShare(String text, {String to = ''}) =>
    Uri.parse('https://wa.me/${to.replaceAll(RegExp('[^0-9]'), '')}?text=${Uri.encodeComponent(text)}');

/// Opens a chat with a Telegram user ("@name", "name" or a t.me link).
Uri telegramChat(String user, String text) =>
    Uri.parse('https://t.me/${user.trim().split('/').last.replaceFirst('@', '')}?text=${Uri.encodeComponent(text)}');

Future<void> copyText(BuildContext context, String text) async {
  await Clipboard.setData(ClipboardData(text: text));
  if (context.mounted) toast(context, AppLocalizations.of(context).copied);
}

/// Telegram, WhatsApp and Copy buttons for a text with a link.
class ShareButtons extends StatelessWidget {
  final String text, link;

  /// What "Copy" copies, when it is not the text and the link.
  final String? copy;

  /// Contacts of the person it goes to; empty = choose a chat.
  final String telegram, whatsapp;
  const ShareButtons({super.key, required this.text, required this.link, this.copy, this.telegram = '', this.whatsapp = ''});

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final all = '$text\n$link';
    return Wrap(spacing: 8, runSpacing: 8, children: [
      OutlinedButton.icon(
        icon: const Icon(Icons.send_outlined, size: 18),
        label: Text(l.telegram),
        onPressed: () => openOutside(telegram.trim().isEmpty ? telegramShare(text, link) : telegramChat(telegram, all)),
      ),
      OutlinedButton.icon(
        icon: const Icon(Icons.chat_outlined, size: 18),
        label: Text(l.whatsapp),
        onPressed: () => openOutside(whatsAppShare(all, to: whatsapp)),
      ),
      OutlinedButton.icon(
        icon: const Icon(Icons.copy, size: 18),
        label: Text(l.copy),
        onPressed: () => copyText(context, copy ?? all),
      ),
    ]);
  }
}
