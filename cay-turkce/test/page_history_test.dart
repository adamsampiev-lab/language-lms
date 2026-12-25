import 'package:cay_turkce/utils/page_history.dart';
import 'package:flutter_test/flutter_test.dart';

PageHistory visit(List<String> pages) {
  final h = PageHistory();
  for (final p in pages) {
    h.opened(Uri.parse(p));
  }
  return h;
}

void main() {
  test('Back returns to the page before', () {
    expect(visit(['/']).back(), null);
    expect(visit(['/', '/grammar?level=A2', '/lesson/x?s=4']).back(), '/grammar?level=A2');
  });

  test('sections of a lesson are one page, reopened at the last one', () {
    expect(visit(['/', '/unit/u', '/lesson/x', '/lesson/x?s=1', '/lesson/x?s=2']).back(), '/unit/u');
    expect(visit(['/', '/lesson/x?s=2', '/lesson/x/words']).back(), '/lesson/x?s=2');
  });

  test('going back never loops', () {
    final h = visit(['/', '/level/A1', '/unit/u']);
    h.opened(Uri.parse(h.back()!));
    expect(h.back(), '/');
    h.opened(Uri.parse(h.back()!));
    expect(h.back(), null);
  });

  test('sign-in and join pages are skipped', () {
    expect(visit(['/', '/tutor/login', '/tutor']).back(), '/');
    expect(visit(['/', '/account', '/join/ABC', '/lesson/x']).back(), '/account');
    expect(visit(['/', '/sign-in']).back(), '/');
  });

  test('preview leads back to the Tutor area', () {
    final h = visit(['/', '/tutor'])..nextIsNew();
    for (final p in ['/', '/level/A1', '/']) {
      h.opened(Uri.parse(p));
    }
    expect(h.back(), '/tutor');
    h.clear();
    expect(h.back(), null);
  });

  test('signing out leaves no way back into the Tutor area', () {
    final h = visit(['/', '/tutor'])..clear();
    for (final p in ['/tutor/login', '/']) {
      h.opened(Uri.parse(p));
    }
    expect(h.back(), null);
  });

  test('a page opened from a link leads to the page above it', () {
    String? up(String p) => visit([p]).back(unitOfLesson: (_) => 'u', levelOfUnit: (_) => 'A1');
    expect(up('/lesson/x?s=3'), '/unit/u');
    expect(up('/unit/u'), '/level/A1');
    expect(up('/level/A1'), '/');
    expect(up('/lesson/x/words'), '/lesson/x');
    expect(up('/practice/x/4'), '/lesson/x');
    expect(up('/tutor/lesson/x'), '/tutor');
    expect(up('/tutor'), '/');
    expect(visit(['/lesson/gone']).back(unitOfLesson: (_) => null), '/');
  });
}
