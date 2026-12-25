// Whether the browser has a connection, and when it comes back. Outside the
// web app this is not known: isOnline is true and backOnline stays silent.

export 'online_stub.dart' if (dart.library.js_interop) 'online_web.dart';
