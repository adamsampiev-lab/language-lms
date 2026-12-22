// Our own recordings of the Turkish lesson texts (tool/tts).
//
// They ship with the web app as voice/<key>.mp3. The key is made from who
// speaks and what they say, so any text that matches a recording can be
// played, wherever it is stored; a text the tutor changes simply has no
// recording until one is made. voice/index.json lists the keys that exist.
// An audio file uploaded by the tutor always comes first.

import 'dart:convert';

import 'package:crypto/crypto.dart';
import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;

import '../config/app_config.dart';

class VoiceClips extends ChangeNotifier {
  final Uri _base;
  final Set<String> _keys = {};
  String _version = '';
  bool _asked = false;

  VoiceClips(AppConfig config)
      : _base = kIsWeb || config.webAppUrl.isEmpty ? Uri.base.removeFragment() : Uri.parse(config.webAppUrl);

  /// Loads the list of recordings; called when a lesson opens.
  Future<void> load() async {
    if (_asked) return;
    _asked = true;
    try {
      final r = await http.get(_base.resolve('voice/index.json'));
      // Without recordings the server may answer with the app's own page.
      if (r.statusCode != 200 || !r.body.startsWith('{')) return;
      final m = jsonDecode(r.body) as Map;
      _version = '${m['v']}';
      _keys.addAll((m['keys'] as List).cast<String>());
      notifyListeners();
    } catch (e) {
      _asked = false; // offline: try again with the next lesson
      debugPrint('voice list: $e');
    }
  }

  /// Address of a recording, or '' when there is none.
  String byKey(String key) => _keys.contains(key) ? _base.resolve('voice/$key.mp3?v=$_version').toString() : '';

  /// [uploaded] is the tutor's own recording, if any.
  String line(String speaker, String text, {Object? uploaded}) => _first(uploaded, () => byKey(clipKey(speaker, text)));

  String word(String text, {Object? uploaded}) => line('narrator', spokenWord(text), uploaded: uploaded);

  /// A whole dialogue in one recording: its lines one after another.
  String dialogue(List lines, String lang, {Object? uploaded}) => _first(uploaded, () => byKey(dialogueKey(lines, lang)));

  /// A listening track; "media/a1-u01-l01-n1.mp3" is the recording a1-u01-l01-n1.
  String track(Map item) => _first(item['audioUrl'], () {
        final file = '${item['audioFile'] ?? ''}'.split('/').last;
        return byKey(file.endsWith('.mp3') ? file.substring(0, file.length - 4) : file);
      });

  static String _first(Object? uploaded, String Function() ours) =>
      uploaded is String && uploaded.isNotEmpty ? uploaded : ours();
}

// The functions below give the same keys as tool/tts/make_list.py and
// tool/tts/add_audio.py.

String clipKey(String speaker, String text) => sha1.convert(utf8.encode('$speaker|$text')).toString().substring(0, 16);

/// The cat's lines ("Miyav!") are not recorded.
const silentSpeakers = {'pamuk'};

String dialogueKey(List lines, String lang) => clipKey('dialogue', [
      for (final ln in lines)
        if (!silentSpeakers.contains((ln as Map)['speaker'])) clipKey('${ln['speaker']}', '${ln[lang]}'),
    ].join(','));

/// A word-list entry the way it is read aloud: "bu / şu / o" → "bu, şu, o".
String spokenWord(String text) {
  final t = text
      .replaceAll('…', '')
      .replaceAll('? / ', '? ')
      .replaceAll(' / ', ', ')
      .replaceAll(' – ', ', ')
      .trim()
      .split(RegExp(r'\s+'))
      .join(' ');
  return t.replaceAll(RegExp(r'^[ .,]+|[ .,]+$'), '');
}
