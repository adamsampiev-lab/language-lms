from dsl import *

L('a1-u01-l00',
  t('Harfler', """
narrator: Türk alfabesi. A. Be. Ce. Çe. De. E. Fe. Ge. Yumuşak ge. He. I. İ. Je. Ke. Le. Me. Ne. O. Ö. Pe. Re. Se. Şe. Te. U. Ü. Ve. Ye. Ze. Yirmi dokuz harf. Şimdi sıra sende!
""", rate=0.8),
  tutor=None, study=None)

L('a1-u01-l01',
  t('İlk selam', """
burak: Merhaba! Ben Burak. Senin adın ne?
irem: Merhaba! Benim adım İrem.
burak: Memnun oldum, İrem.
irem: Ben de memnun oldum.
burak: Bu çay. Buyur!
irem: Teşekkürler!
"""),
  t('Bu benim arkadaşım', """
burak: Elif, bu İrem.
elif: Merhaba İrem! Hoş geldin.
irem: Hoş bulduk. Memnun oldum.
elif: Ben de memnun oldum.
irem: Aa! Bu kedi mi?
elif: Evet, bu bir kedi. Onun adı Pamuk.
irem: Pamuk çok tatlı!
burak: Ve çok tembel!
"""),
  t('Harfler', """
narrator: Türk alfabesi. A. Be. Ce. Çe. De. E. Fe. Ge. Yumuşak ge. He. I. İ. Je. Ke. Le. Me. Ne. O. Ö. Pe. Re. Se. Şe. Te. U. Ü. Ve. Ye. Ze. Yirmi dokuz harf. Şimdi sıra sende!
""", rate=0.8),
  tutor='Play each track. Pause and let the student repeat, then talk about it with the words from this lesson.', study='Listen as many times as you like. Then repeat each sentence aloud.')

L('a1-u01-l02',
  t('Nereli, nereli?', """
narrator: Bu Marco. Marco İtalyan. Bu Emma. Emma İngiliz. Bu Kenji. Kenji Japon. Bu Nadia. Nadia Mısırlı. Bu Hans. Hans Alman. Bu Carmen. Carmen İspanyalı. Bu Liam. Liam Kanadalı. Ben Türküm. Ya sen? Sen nerelisin?
"""),
  t('Ben İrem', """
irem: Merhaba! Benim adım İrem. Soyadım Kaya. Ben Türküm. Ankaralıyım ama şimdi İstanbul'dayım. Öğretmenim. Memnun oldum!
"""),
  tutor='Play each track. Pause and let the student repeat, then talk about it with the words from this lesson.', study='Listen as many times as you like. Then repeat each sentence aloud.')

L('a1-u01-l03',
  t('Sabah siparişi', """
elif: Günaydın! Ne istersiniz?
burak: Günaydın! Kahvaltı var mı?
elif: Var. Simit, poğaça, tost ve çay var.
burak: Kahve yok mu?
elif: Kahve de var.
burak: Bir tost ve bir çay, lütfen.
elif: Tabii. Afiyet olsun!
"""),
  t('Sayalım', """
narrator: Sıfır, bir, iki, üç, dört, beş, altı, yedi, sekiz, dokuz, on. Yirmi, otuz, kırk, elli, altmış, yetmiş, seksen, doksan, yüz. Bahçede on masa ve kırk sandalye var. Bir çay yirmi lira.
"""),
  t('Güle güle!', """
burak: Hesap, lütfen. Ne kadar?
elif: Toplam seksen lira.
burak: Buyurun. Teşekkürler!
irem: Hoşça kal, Elif!
elif: Güle güle! Yine bekleriz.
"""),
  t('Selam zamanı', """
murat: Sabah: Günaydın! Gündüz: İyi günler! Akşam: İyi akşamlar! Gece: İyi geceler! Gelen: Merhaba! Giden: Hoşça kal! Kalan: Güle güle!
"""),
  tutor='Play each track. Pause and let the student repeat, then talk about it with the words from this lesson.', study='Listen as many times as you like. Then repeat each sentence aloud.')

