import 'package:flutter_test/flutter_test.dart';
import 'package:lms_template/utils/answer_check.dart';

void main() {
  const fold = {'ç': 'c', 'ğ': 'g', 'ı': 'i', 'ö': 'o', 'ş': 's', 'ü': 'u'};

  test('ignores capitals, punctuation and brackets', () {
    expect(checkTypedAnswer('Hi!', 'hi (informal)', 'en', fold), AnswerResult.correct);
  });
  test('accepts one of several meanings', () {
    expect(checkTypedAnswer('that', 'this / that', 'en', fold), AnswerResult.correct);
  });
  test('almost when only special letters are missing', () {
    expect(checkTypedAnswer('gunaydin', 'günaydın', 'tr', fold), AnswerResult.almost);
  });
  test('Turkish capital İ lower-cases to i', () {
    expect(checkTypedAnswer('İYİ', 'iyi', 'tr', fold), AnswerResult.correct);
  });
  test('wrong answer', () {
    expect(checkTypedAnswer('evet', 'hayır', 'tr', fold), AnswerResult.wrong);
  });
}
