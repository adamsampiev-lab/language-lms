// Says a word aloud with the device's own text-to-speech, for "Listen and
// write" items that have no recorded audio. Works in the web app (browser
// speech); elsewhere speakWord returns false and the screen says so.

export 'speak_stub.dart' if (dart.library.js_interop) 'speak_web.dart';
