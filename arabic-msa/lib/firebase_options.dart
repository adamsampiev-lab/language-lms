// PLACEHOLDER – replaced per tutor app.
//
// When a tutor's Firebase project exists, run in this folder:
//   dart pub global activate flutterfire_cli
//   flutterfire configure --project=<firebase-project-id>
// That overwrites this file with the real keys. Then set
// "backend": "firebase" in assets/config/app_config.json.
//
// While "backend" is "local" (demo mode) this file is never used.

import 'package:firebase_core/firebase_core.dart' show FirebaseOptions;

class DefaultFirebaseOptions {
  static FirebaseOptions get currentPlatform => throw UnsupportedError(
        'Firebase is not configured for this app yet. Run `flutterfire configure` '
        '(see the comment at the top of lib/firebase_options.dart) or keep '
        '"backend": "local" in assets/config/app_config.json.',
      );
}
