# Writes a1u01-listening.json: our own listening scripts for A1 Unit 1.
# Each track replaces one recording (same file name), so the lesson keeps its player.
import json

def t(name, title, lines, rate=None):
    d = {'file': name, 'title': title, 'lines': [{'speaker': s, 'tr': x} for s, x in lines]}
    if rate:
        d['rate'] = rate
    return d

TRACKS = [
    t('a1-u01-l01-t3', 'Alfabe öğreniyorum', [('narrator',
      'Türk alfabesi. A. Be. Ce. Çe. De. E. Fe. Ge. Yumuşak ge. He. I. İ. Je. Ke. Le. Me. Ne. O. Ö. '
      'Pe. Re. Se. Şe. Te. U. Ü. Ve. Ye. Ze. Yirmi dokuz harf. Şimdi sıra sende!')], 0.8),
    t('a1-u01-l01-t1', 'Merhaba', [
      ('can', 'Merhaba! Ben Can. Senin adın ne?'), ('ayse', 'Merhaba! Benim adım Ayşe.'),
      ('can', 'Memnun oldum, Ayşe.'), ('ayse', 'Ben de memnun oldum.'),
      ('can', 'Bu çay. Buyur!'), ('ayse', 'Teşekkürler!')]),
    t('a1-u01-l01-t2', 'Tanışalım', [
      ('can', 'Elif, bu Ayşe.'), ('elif', 'Merhaba Ayşe! Hoş geldin.'),
      ('ayse', 'Hoş bulduk. Memnun oldum.'), ('elif', 'Ben de memnun oldum.'),
      ('ayse', 'Aa! Bu kedi mi?'), ('elif', 'Evet, bu bir kedi. Onun adı Pamuk.'),
      ('ayse', 'Pamuk çok tatlı!'), ('can', 'Ve çok tembel!')]),
    t('a1-u01-l02-t1', 'Milletler', [('narrator',
      'Bu Marco. Marco İtalyan. Bu Emma. Emma İngiliz. Bu Kenji. Kenji Japon. Bu Nadia. Nadia Mısırlı. '
      'Bu Hans. Hans Alman. Bu Carmen. Carmen İspanyalı. Bu Liam. Liam Kanadalı. '
      'Ben Türküm. Ya sen? Sen nerelisin?')]),
    t('a1-u01-l02-t2', 'Kişisel bilgilerim', [('ayse',
      'Merhaba! Benim adım Ayşe. Soyadım Kaya. Ben Türküm. Ankaralıyım ama şimdi İstanbul\'dayım. '
      'Öğretmenim. Memnun oldum!')]),
    t('a1-u01-l03-t1', 'Kahvaltı', [
      ('elif', 'Günaydın! Ne istersiniz?'), ('can', 'Günaydın! Kahvaltı var mı?'),
      ('elif', 'Var. Simit, poğaça, tost ve çay var.'), ('can', 'Kahve yok mu?'),
      ('elif', 'Kahve de var.'), ('can', 'Bir tost ve bir çay, lütfen.'),
      ('elif', 'Tabii. Afiyet olsun!')]),
    t('a1-u01-l03-t2', 'Sayılar', [('narrator',
      'Sıfır, bir, iki, üç, dört, beş, altı, yedi, sekiz, dokuz, on. '
      'Yirmi, otuz, kırk, elli, altmış, yetmiş, seksen, doksan, yüz. '
      'Bahçede on masa ve kırk sandalye var. Bir çay yirmi lira.')]),
    t('a1-u01-l03-t3', 'Güle güle!', [
      ('can', 'Hesap, lütfen. Ne kadar?'), ('elif', 'Toplam seksen lira.'),
      ('can', 'Buyurun. Teşekkürler!'), ('ayse', 'Hoşça kal, Elif!'),
      ('elif', 'Güle güle! Yine bekleriz.')]),
    t('a1-u01-l03-t4', 'İyi günler', [('murat',
      'Sabah: Günaydın! Gündüz: İyi günler! Akşam: İyi akşamlar! Gece: İyi geceler! '
      'Gelen: Merhaba! Giden: Hoşça kal! Kalan: Güle güle!')]),
]

json.dump(TRACKS, open('a1u01-listening.json', 'w'), ensure_ascii=False, indent=1)
