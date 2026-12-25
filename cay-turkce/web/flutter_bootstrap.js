{{flutter_js}}
{{flutter_build_config}}

// No service worker: on a first visit it downloaded the app's files before
// letting the app start, about 2 seconds on a slow phone. The one that older
// versions installed removes itself (tool/remove_service_worker.js).
_flutter.loader.load();
