#!/usr/bin/env bash
# Builds the website into build/web. Extra arguments go to flutter, e.g.
#   tool/build_web.sh --dart-define=BACKEND=local
set -euo pipefail
cd "$(dirname "$0")/.."
flutter build web --release --no-web-resources-cdn "$@"
cp tool/remove_service_worker.js build/web/flutter_service_worker.js

# web/index.html asks for the Firebase files early, so its version must be
# the one the firebase_core package loads.
used=$(grep -o "supportedFirebaseJsSdkVersion = '[0-9.]*'" "${PUB_CACHE:-$HOME/.pub-cache}"/hosted/pub.dev/firebase_core_web-"$(awk '/^  firebase_core_web:/{f=1} f&&/version:/{gsub(/"/,"",$2);print $2;exit}' pubspec.lock)"/lib/src/*.dart | grep -o "[0-9][0-9.]*'" | tr -d "'")
if ! grep -q "firebasejs/$used/" web/index.html; then
  echo "web/index.html preloads another Firebase version than $used: change it there." >&2
  exit 1
fi
