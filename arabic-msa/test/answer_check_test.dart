import 'package:flutter_test/flutter_test.dart';
import 'package:arabic_msa/utils/answer_check.dart';
import 'package:arabic_msa/utils/target_text.dart' show stripMarks;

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

  group('Arabic', () {
    const fold = {'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ى': 'ي', 'ة': 'ه', 'ؤ': 'و', 'ئ': 'ي'};
    test('stripMarks removes harakat, shadda, tanween and dagger alif', () {
      expect(stripMarks('مَرْحَبًا'), 'مرحبا');
      expect(stripMarks('هٰذَا'), 'هذا');
      expect(stripMarks('تَشَرَّفْنَا'), 'تشرفنا');
      expect(stripMarks('merhaba'), 'merhaba');
    });
    test('typed answer without vowel marks is correct', () {
      expect(checkTypedAnswer('مرحبا', 'مَرْحَبًا', 'ar', fold), AnswerResult.correct);
      expect(checkTypedAnswer('ما اسمك؟', 'مَا اسْمُكَ؟', 'ar', fold), AnswerResult.correct);
    });
    test('missing hamza seat is almost', () {
      expect(checkTypedAnswer('انا', 'أَنَا', 'ar', fold), AnswerResult.almost);
    });
    test('wrong word is wrong', () {
      expect(checkTypedAnswer('شكرا', 'نَعَمْ', 'ar', fold), AnswerResult.wrong);
    });
  });
}
