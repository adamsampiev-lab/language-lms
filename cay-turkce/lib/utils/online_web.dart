import 'dart:js_interop';

@JS('navigator.onLine')
external bool get isOnline;

@JS('addEventListener')
external void _add(String type, JSFunction listener);
@JS('removeEventListener')
external void _remove(String type, JSFunction listener);

/// Calls [listener] when the connection returns; the result stops that.
void Function() onBackOnline(void Function() listener) {
  final f = ((JSAny? _) => listener()).toJS;
  _add('online', f);
  return () => _remove('online', f);
}
