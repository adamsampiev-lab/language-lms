// Browser text-to-speech (window.speechSynthesis).

import 'dart:js_interop';

@JS('speechSynthesis')
external _SpeechSynthesis? get _synth;

extension type _SpeechSynthesis._(JSObject _) implements JSObject {
  external void speak(_Utterance utterance);
  external void cancel();
}

@JS('SpeechSynthesisUtterance')
extension type _Utterance._(JSObject _) implements JSObject {
  external factory _Utterance(String text);
  external set lang(String value);
  external set rate(double value);
}

/// Says [text] in [lang] (e.g. "tr"); false if the browser can't speak.
bool speakWord(String text, String lang) {
  try {
    final s = _synth;
    if (s == null) return false;
    s.cancel();
    final u = _Utterance(text)
      ..lang = lang == 'tr' ? 'tr-TR' : lang
      ..rate = 0.8;
    s.speak(u);
    return true;
  } catch (_) {
    return false;
  }
}

/// Stops a word that is being said.
void stopSpeaking() {
  try {
    _synth?.cancel();
  } catch (_) {}
}
