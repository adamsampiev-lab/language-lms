bool get isOnline => true;

/// Calls [listener] when the connection returns; the result stops that.
void Function() onBackOnline(void Function() listener) => () {};
