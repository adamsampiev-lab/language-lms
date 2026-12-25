// Remembers the pages opened on this device, for the Back button in the top
// bar. The app can run without browser buttons (added to a phone's home
// screen), so it cannot rely on them.

import 'package:flutter/foundation.dart';

final pageHistory = PageHistory();

class PageHistory extends ChangeNotifier {
  /// Pages that only lead somewhere else; Back never returns to them.
  static const _passing = {'/sign-in', '/sign-up', '/consent', '/tutor/login', '/tutor/lesson/new', '/tutor/unit/new'};

  final List<Uri> _pages = [];
  bool _asNew = false;

  static bool _isPassing(Uri u) => _passing.contains(u.path) || u.path.startsWith('/join/');

  /// The router shows [page] now.
  void opened(Uri page) {
    if (page.path.isEmpty) return;
    if (_pages.isNotEmpty && _pages.last == page && !_asNew) return;
    if (_pages.isNotEmpty && _pages.last.path != page.path && _isPassing(_pages.last)) _pages.removeLast();
    // Opening a page that is already behind (a breadcrumb, the logo, the
    // browser's own Back) returns to it. Parts of one page (?s=3) count as
    // that page, so Back leaves a lesson in one tap.
    final at = _asNew ? -1 : _pages.lastIndexWhere((p) => p.path == page.path);
    if (at >= 0) _pages.removeRange(at, _pages.length);
    _asNew = false;
    _pages.add(page);
    notifyListeners();
  }

  /// The next page is put on top even if it is already behind: the tutor's
  /// preview starts at Home and must lead back to the Tutor area.
  void nextIsNew() => _asNew = true;

  /// The person signed out: nothing behind, and no way into their own pages.
  void clear() {
    if (_pages.length > 1) _pages.removeRange(0, _pages.length - 1);
    _pages.removeWhere((p) => const {'tutor', 'account', 'tasks'}.contains(p.pathSegments.firstOrNull));
    notifyListeners();
  }

  /// Where Back leads, or null on Home when nothing is behind.
  /// [unitOfLesson] and [levelOfUnit] place a lesson opened from a link.
  String? back({String? Function(String id)? unitOfLesson, String? Function(String id)? levelOfUnit}) {
    if (_pages.length > 1) return '${_pages[_pages.length - 2]}';
    if (_pages.isEmpty) return null;
    final s = _pages.last.pathSegments;
    String? under(String prefix, String? id) => id == null ? null : '$prefix$id';
    return switch (s) {
      [] || [''] => null,
      ['lesson', final id, 'words'] => '/lesson/$id',
      ['lesson', final id] => under('/unit/', unitOfLesson?.call(id)) ?? '/',
      ['unit', final id] => under('/level/', levelOfUnit?.call(id)) ?? '/',
      ['practice', final lesson, _] => '/lesson/$lesson',
      ['grammar', _] || ['practice-level', _] => '/grammar',
      ['tutor', 'login'] => '/',
      ['tutor', _, ...] => '/tutor',
      _ => '/',
    };
  }
}
