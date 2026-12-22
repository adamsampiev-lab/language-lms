from dsl import *

U('c1', 1, 'Ter ve alkış', 'Sweat and applause')
U('c1', 2, 'Dün ile yarın arasında', 'Between yesterday and tomorrow')
U('c1', 3, 'Sözün gücü', 'The power of words')
U('c1', 4, 'Doğadaki komşularımız', 'Our neighbours in nature')
U('c1', 5, 'İzler ve uygarlıklar', 'Traces and civilisations')
U('c1', 6, 'Kürsüde', 'At the lectern')
U('c1', 7, 'Saymaya gelince', 'When it comes to counting')
U('c1', 8, 'İnsan bilmecesi', 'The human puzzle')

L('c1-u01-l01', t('Sonuncunun alkışı', """
narrator: Büyük yarışlar çoğu zaman birincilerle anılmaktadır; oysa tribünleri ayağa kaldıran kimi zaman sonuncudur. Geçtiğimiz pazar İstanbul'da düzenlenen yarı maratonda altmış sekiz yaşındaki Nihat Bey bitiş çizgisine kapanıştan dakikalar sonra ulaştı. Görevliler şeridi toplamaktaydı. Bunun üzerine daha önce yarışı bitiren onlarca koşucu geri dönerek ona eşlik etti. Düzenleme kurulundan yapılan açıklamada, gelecek yıl son koşucu gelinceye kadar çizginin açık tutulacağı bildirildi. Nihat Bey ise yalnızca şunu söyledi: 'Acelem yoktu, söz vermiştim, bitirdim.'
"""), q=[
  M('Nihat Bey kaç yaşında?', 'How old is Nihat?', ['Elli sekiz', 'Altmış sekiz', 'Yetmiş sekiz'], 1),
  M('O geldiğinde görevliler ne yapıyordu?', 'What were the officials doing?', ['Şeridi topluyorlardı.', 'Ödül veriyorlardı.', 'Su dağıtıyorlardı.'], 0),
  M('Diğer koşucular ne yaptı?', 'What did the other runners do?', ['Ona eşlik etti.', 'Eve gitti.', 'İtiraz etti.'], 0),
  TF('Gelecek yıl çizgi son koşucuya kadar açık kalacak.', 'Next year the line stays open for the last runner.', True)], title={'tr': 'Bitiş çizgisinde', 'en': 'At the finish line'})

L('c1-u01-l02', t('Liman takımının yılı', """
emre: Bizim mahalle takımı üç yıl önce dağılmanın eşiğindeydi. Sahamız yoktu, üstelik forma alacak paramız da. Antrenmanları sabah altıda vapur iskelesinin yanındaki boşlukta yapardık. Nitekim ilk sezon on maçın sekizini kaybettik. Ama kimse bırakmadı. Hele kalecimiz Ece, gece vardiyasından çıkıp gelirdi. Geçen mayısta final maçında son dakikada attığımız golle amatör lig şampiyonu olduk. Sonuçta belediye bize saha verdi. Bence asıl kupa o: artık küçükler de bir yerde oynayabiliyor.
"""), q=[
  M('Antrenmanlar nerede yapılıyordu?', 'Where did they train?', ['İskelenin yanında', 'Okul bahçesinde', 'Stadyumda'], 0),
  M('İlk sezon kaç maç kaybettiler?', 'How many matches did they lose the first season?', ['İki', 'Sekiz', 'On'], 1),
  M('Ece hangi mevkide?', 'What position does Ece play?', ['Kaleci', 'Forvet', 'Savunma'], 0),
  TF('Şampiyonluktan sonra saha kazandılar.', 'They got a pitch after winning.', True)], title={'tr': 'Mahallenin kupası', 'en': "The neighbourhood's cup"})

L('c1-u01-l03', t('Beslenme üzerine bir konuşma', """
zeynep: Amatör sporcularla çalışırken en sık duyduğum soru, hangi tozun alınması gerektiği. Cevabım genellikle hayal kırıklığı yaratıyor: çoğunuzun toza ihtiyacı yok. Araştırmalar, düzenli ve çeşitli beslenmenin büyük ölçüde yeterli olduğunu göstermektedir. Antrenmandan iki üç saat önce karbonhidrat ağırlıklı bir öğün, sonrasında protein ve su. Terlemeyle tuz kaybedildiği için sıcak havada bir bardak ayran hiç de fena değildir. Uyku ise en çok ihmal edilen 'besin'. Yeterince uyumayan birinin ne yediğinin önemi azalıyor.
"""), q=[
  M('En sık sorulan soru ne?', 'What is she asked most?', ['Hangi tozun alınacağı', 'Kaç saat koşulacağı', 'Hangi ayakkabının iyi olduğu'], 0),
  M('Antrenman öncesi ne öneriyor?', 'What does she advise before training?', ['Karbonhidrat ağırlıklı öğün', 'Sadece su', 'Hiçbir şey'], 0),
  M('Sıcakta ne iyi gelir?', 'What helps in the heat?', ['Ayran', 'Kahve', 'Gazoz'], 0),
  TF('Ona göre uyku önemsizdir.', 'She thinks sleep is unimportant.', False)], title={'tr': 'Sporcunun tabağı', 'en': "The athlete's plate"})

L('c1-u02-l01', t('Postacının elli yılı', """
narrator: Emekli postacı Rıfat Bey mesleğe başladığında çantasının ağırlığı yirmi kiloyu bulurmuş. Askerden gelen mektuplar, bayram kartları, gurbetten havaleler... 'İnsanlar beni pencerede beklerdi' diyor. Oysa giderek mektup azaldı, fatura çoğaldı. Halbuki fatura bekleyen kimse yoktur. Son yıllarında internetten sipariş edilen paketler çoğaldıkça çanta yine ağırlaşmış; ama kapıyı açanlar artık yüzüne bakmadan imza atıyormuş. Rıfat Bey şikâyetçi olduğu hâlde bir şeyi övmeden geçemiyor: Torunu yurt dışında okuyor ve her akşam görüntülü konuşabiliyorlar.
"""), q=[
  M('Eskiden çantada ne vardı?', 'What was in the bag in the past?', ['Mektuplar ve kartlar', 'Yalnız gazete', 'İlaç'], 0),
  M('Zamanla ne çoğaldı?', 'What increased over time?', ['Faturalar', 'Kartlar', 'Telgraflar'], 0),
  M('Torunu nerede?', 'Where is his grandchild?', ['Yurt dışında', 'Aynı apartmanda', 'Askerde'], 0),
  TF('Rıfat Bey teknolojinin her yanından şikâyetçi.', 'He complains about all technology.', False)], title={'tr': 'Mektuptan pakete', 'en': 'From letters to parcels'})

L('c1-u02-l02', t('Doğu Ekspresi günlüğü', """
sofia: Ankara Garı'ndan akşamüstü bindim, ertesi günün akşamında Kars'taydım. Yolculuk boyunca telefonu çantaya atıp pencereyi izledim. Gece uyumadan önce Kayseri'nin ışıkları geçti; sabah uyanarak baktığımda her yer bembeyazdı. Kompartımandaki yaşlı çift termoslarını çıkarıp çay ikram etti. Adı bile sorulmadan sofraya davet edilmek tuhaf bir duygu. Erzincan yakınında tren bir nehri izleyerek vadilerin arasından kıvrıldı. İnince ilk işim sıcak bir çorba bulmak oldu. Bir yere varmaktan çok, yolda olmayı özleyeceğim.
"""), q=[
  M('Yolculuk nereden başladı?', 'Where did the journey start?', ['Ankara', 'İstanbul', 'Kayseri'], 0),
  M('Yaşlı çift ne ikram etti?', 'What did the old couple offer?', ['Çay', 'Çorba', 'Meyve'], 0),
  M('Tren neyi izledi?', 'What did the train follow?', ['Bir nehri', 'Deniz kıyısını', 'Otoyolu'], 0),
  TF('İnince ilk olarak otele gitti.', 'She went to the hotel first.', False)])

L('c1-u02-l03', t('On yıl sonra mahallemiz', """
narrator: Mahalle meclisinde 'On yıl sonra burada nasıl yaşayacağız?' sorusu tartışıldı. Mühendis Selin Hanım'a göre teslimatların bir bölümü muhtemelen küçük robotlarla yapılabilecek, çatıların çoğu güneş paneliyle kaplanabilecek. Bakkal Osman Bey ise bu görüşe temkinli yaklaşıyor: 'Robot veresiye yazar mı?' Uzmanlar, evden çalışma yaygınlaşırsa kafelerin birer ofise dönüşmesi ihtimalinden söz ediyor. Öte yandan kiraların artması olası; bu durumda genç ailelerin taşınmak zorunda kalabileceği de belirtildi. Toplantı kesin bir sonuca varmadan, yalnızca ortak bir dilekle bitti: ağaçlar kalsın.
"""), q=[
  M('Selin Hanım çatılar için ne diyor?', 'What does Selin say about roofs?', ['Güneş paneliyle kaplanabilir.', 'Bahçe olacak.', 'Yıkılacak.'], 0),
  M('Osman Bey neyi soruyor?', 'What does Osman ask?', ['Robotun veresiye yazıp yazmayacağını', 'Robotun fiyatını', 'Dükkânın kirasını'], 0),
  M('Hangi risk belirtildi?', 'What risk was mentioned?', ['Kiraların artması', 'Suyun bitmesi', 'Okulların kapanması'], 0),
  TF('Toplantı kesin bir kararla bitti.', 'The meeting ended with a firm decision.', False)])

L('c1-u03-l01', t('Babaannenin deyimleri', """
burak: Babaannem düz cümle kurmazdı. Geç kalana 'Ağaç oldun mu beklerken?' değil, 'Ayağını sürüyen yola geç çıkar' derdi. Çocukken sinirlenirdim, çünkü her sözünü çözmek gerekirdi. Bir gün arkadaşıma kızıp kapıyı çarptım. Arkamdan yalnızca 'Öfkeyle kalkan zararla oturur' dedi. O akşam barışmak için arkadaşımın evine giden ben oldum. Şimdi fark ediyorum ki uzun bir nasihati dinlemezdim, ama o kısacık söz aklımda kaldı. Atasözü, insana yanlışını yüzüne vurmadan söylemenin yolu galiba.
"""), q=[
  M('Babaanne nasıl konuşurdu?', 'How did the grandmother speak?', ['Deyim ve atasözleriyle', 'Çok uzun cümlelerle', 'Hiç konuşmazdı'], 0),
  M('Konuşan kişi ne yapıp çıktı?', 'What did the speaker do on leaving?', ['Kapıyı çarptı.', 'Ağladı.', 'Güldü.'], 0),
  M('O akşam ne oldu?', 'What happened that evening?', ['Barışmaya gitti.', 'Arkadaşı taşındı.', 'Babaannesi kızdı.'], 0),
  TF('Ona göre uzun nasihat daha etkilidir.', 'He thinks long advice works better.', False)], title={'tr': 'Kısa söz, uzun iz', 'en': 'Short words, long traces'})

L('c1-u03-l02', t('Sazını kendi yapan adam', """
narrator: Toros köylerinden birinde yaşayan Durmuş Usta, hem çalan hem söyleyen hem de sazını kendi yapan son kişilerden biri olarak tanınıyor. Yetmiş iki yaşındaki ustanın ezberinde dört yüze yakın türkü bulunuyor; bunların bir kısmı hiçbir yere yazılmamış. Dut ağacından oyduğu teknelerin kuruması için en az üç yıl beklediğini anlatan usta, aceleyle yapılan sazın sesinin de aceleci olacağını söylüyor. Geçen yıl köy okulunda başlattığı ücretsiz derslere katılan on bir çocuk var. 'Türkü deftere değil, insana yazılır' diyor.
"""), q=[
  M('Ustanın ezberinde kaç türkü var?', 'How many songs does he know by heart?', ['Yüze yakın', 'Dört yüze yakın', 'Bin'], 1),
  M('Sazı hangi ağaçtan yapıyor?', 'Which wood does he use?', ['Dut', 'Çam', 'Ceviz'], 0),
  M('Tahtayı ne kadar bekletiyor?', 'How long does the wood dry?', ['En az üç yıl', 'Üç ay', 'Bir hafta'], 0),
  TF('Derslere on bir çocuk katılıyor.', 'Eleven children attend the lessons.', True)], title={'tr': 'Bir ustanın portresi', 'en': 'Portrait of a master'})

L('c1-u03-l03', t('Gönderilmemiş mektuplar', """
irem: Teyzemin ölümünden sonra dolabından bir ayakkabı kutusu çıktı. İçinde hiç gönderilmemiş mektuplar vardı; hepsi aynı kişiye yazılmıştı. Birinde şöyle diyordu: 'Sen gittin, ben sanki evin kapısı gibi kaldım; herkes geçiyor, kimse kalmıyor.' Bir başkasında vapurları sayarmışçasına her akşam iskeleye indiğini anlatıyordu. Okumaya hakkım var mıydı, bilmiyorum. Annem yakmamızı istedi. Ben kıyamadım. Kutuyu bağlayıp yerine koydum. O sessiz kadının içinde meğer bir şair yaşıyormuş.
"""), q=[
  M('Mektuplar neyin içindeydi?', 'What were the letters in?', ['Ayakkabı kutusu', 'Sandık', 'Çanta'], 0),
  M('Her akşam nereye iniyormuş?', 'Where did she go every evening?', ['İskeleye', 'Parka', 'Çarşıya'], 0),
  M('Annesi ne istedi?', 'What did the mother want?', ['Yakılmasını', 'Yayımlanmasını', 'Gönderilmesini'], 0),
  TF('Konuşan kişi mektupları yaktı.', 'The speaker burnt the letters.', False)], title={'tr': 'Kutudaki mektuplar', 'en': 'Letters in a box'})

L('c1-u04-l01', t('Kargaların hafızası', """
narrator: Şehirde en az ilgi gören komşularımızdan biri kargadır. Oysa araştırmacılar, kargaların kendilerine kötü davranan bir insanın yüzünü yıllarca hatırlayabildiğini, üstelik bunu diğerlerine de öğretebildiğini gözlemlemiştir. Bazı kargaların cevizleri yola bırakıp arabaların kırmasını beklediği de bilinmektedir. İnsanlara kıyasla küçücük bir beyne sahip olmalarına karşın, basit aletler kullanabilmeleri şaşırtıcıdır. Bizim gibi aile hâlinde yaşar, yavrularını uzun süre korurlar. Belki de balkonunuzdaki karga sizi sandığınızdan çok daha iyi tanıyordur.
"""), q=[
  M('Kargalar neyi hatırlayabiliyor?', 'What can crows remember?', ['İnsan yüzünü', 'Telefon sesini', 'Araba rengini'], 0),
  M('Cevizleri nasıl kırdırıyorlar?', 'How do they get walnuts cracked?', ['Arabalara ezdirerek', 'Gagalarıyla vurarak', 'Suya atarak'], 0),
  TF('Kargalar bilgiyi diğerlerine öğretebiliyor.', 'Crows can teach others.', True),
  M('Yavruları için ne yaparlar?', 'What do they do for their young?', ['Uzun süre korurlar.', 'Hemen bırakırlar.', 'Başka yuvaya verirler.'], 0)], title={'tr': 'Akıllı komşular', 'en': 'Clever neighbours'})

L('c1-u04-l02', t('Tohum kütüphanesi', """
zeynep: Belediyenin eski deposunu bir tohum kütüphanesine çevirdik. Amacımız, yerel sebze çeşitleri kaybolmasın diye tohumları korumak ve paylaşmak. Sistem basit: İlkbaharda bir zarf tohum ödünç alıyorsunuz. Bitki büyüyünce en sağlıklı meyveyi ayırıp tohumunu kurutuyor, sonbaharda geri getiriyorsunuz. Tohumlar nemden korunmak üzere cam kavanozlarda, serin ve karanlık bir odada saklanıyor. İlk yıl kırk aile katıldı; on ikisi tohum getiremedi, çünkü kuraklık vurdu. Kimseye ceza yok. Bahçede başarısız olmak da öğrenmenin parçası.
"""), q=[
  M('Depo neye dönüştürüldü?', 'What did the depot become?', ['Tohum kütüphanesine', 'Pazara', 'Okula'], 0),
  M('Tohumlar ne zaman geri getirilir?', 'When are seeds returned?', ['Sonbaharda', 'İlkbaharda', 'Kışın'], 0),
  M('Tohumlar neyin içinde saklanır?', 'What are seeds stored in?', ['Cam kavanozda', 'Plastik torbada', 'Toprakta'], 0),
  TF('Tohum getiremeyenlere ceza verildi.', 'Those who returned none were fined.', False)], title={'tr': 'Tohumun yolculuğu', 'en': "A seed's journey"})

L('c1-u04-l03', t('Işık kirliliği üzerine', """
narrator: Geceleri şehirlerin aşırı aydınlatılması yalnızca yıldızları görmemizi engellemekle kalmıyor. Göç eden kuşların yönünü şaşırdığı, deniz kaplumbağası yavrularının denize değil ışıklara yürüdüğü, ağaçların ise mevsimi yanlış algıladığı bilinmektedir. İnsan uykusu da bundan payını alıyor. Çözüm aslında zor değildir: Lambalar yalnızca yere bakmalı, gereksiz tabelalar gece yarısından sonra söndürülmeli, sarı ışık tercih edilmelidir. Belediyelerin bu konuda kural koyması gerekmektedir. Karanlık bir kusur değil, korunması şart olan bir kaynaktır. Aksi takdirde çocuklarımız Samanyolu'nu yalnızca ekranda görecek.
"""), q=[
  M('Kaplumbağa yavruları nereye yürüyor?', 'Where do turtle hatchlings walk?', ['Işıklara', 'Ormana', 'Kayalara'], 0),
  M('Hangi ışık tercih edilmeli?', 'Which light is preferable?', ['Sarı', 'Mavi', 'Beyaz'], 0),
  M('Tabelalar ne zaman söndürülmeli?', 'When should signs go off?', ['Gece yarısından sonra', 'Öğlen', 'Akşam altıda'], 0),
  TF('Konuşmacıya göre çözüm imkânsız.', 'The speaker says there is no solution.', False)], title={'tr': 'Karanlığa da yer açmak', 'en': 'Making room for the dark'})

L('c1-u05-l01', t('Bir imzanın peşinde', """
narrator: Yazı, büyük olasılıkla şiir yazmak için değil, hesap tutmak için icat edilmiştir. Mezopotamya'da bulunan en eski tabletlerin çoğunda koyun, arpa ve borç kayıtları yer almaktadır. Zamanla resimler sadeleştirilmiş, işaretler sesleri göstermeye başlamıştır. Ardından harflerden oluşan alfabeler doğmuş ve okuma yazma daha geniş kesimlere yayılmıştır. Kil tabletlerin birinde bir çırağın aynı satırı defalarca yazdığı, altına da ustasının düzeltme yaptığı görülür. Binlerce yıl önce de birileri ödevinden sıkılmıştır belki. Elinizdeki kalemin arkasında işte bu uzun emek vardır.
"""), q=[
  M('Yazı büyük olasılıkla ne için icat edildi?', 'Why was writing probably invented?', ['Hesap tutmak için', 'Şiir için', 'Mektup için'], 0),
  M('En eski tabletlerde ne var?', 'What is on the oldest tablets?', ['Koyun, arpa ve borç kayıtları', 'Aşk şiirleri', 'Haritalar'], 0),
  M('Bir tablette kim düzeltme yapmış?', 'Who made corrections on one tablet?', ['Usta', 'Kral', 'Tüccar'], 0),
  TF('Alfabeler resimlerden önce ortaya çıktı.', 'Alphabets came before pictures.', False)], title={'tr': 'İlk satırlar', 'en': 'The first lines'})

L('c1-u05-l02', t('Müzede bir köy', """
emre: Arkeolog bir arkadaşım bana yeni kazılan bir yerleşimi gezdirdi. 'Burada kalabalık bir aile yaşamış olmalı' dedi. Nasıl anladığını sordum. Ocak büyükmüş, yerde farklı boyda kâseler varmış. Anlaşılan balık da yiyorlarmış, çünkü köşede yüzlerce kılçık bulunmuş. Duvarın dibindeki küçük kil hayvan büyük olasılıkla bir oyuncakmış. Görünüşe göre ev bir yangınla terk edilmiş. 'Kimdiler?' dedim. 'Adlarını bilmiyoruz' dedi, 'ama sol tarafta yemek yaptıklarını biliyoruz.' Tarih bana ilk kez bu kadar yakın geldi.
"""), q=[
  M('Ailenin kalabalık olduğu neden düşünülüyor?', 'Why is the family thought large?', ['Büyük ocak ve kâseler', 'Çok yatak', 'Yazılı bir liste'], 0),
  M('Balık yedikleri nereden anlaşılıyor?', 'How do we know they ate fish?', ['Kılçıklardan', 'Resimlerden', 'Ağlardan'], 0),
  M('Küçük kil hayvan neymiş?', 'What was the clay animal?', ['Oyuncak', 'Para', 'Kapı süsü'], 0),
  TF('Evde yaşayanların adları biliniyor.', 'The names of the residents are known.', False)], title={'tr': 'Kazıda bir ev', 'en': 'A house in the dig'})

L('c1-u05-l03', t('Çeşme başındaki yazı', """
murat: Sokağımızın sonunda eski bir çeşme var. Yıllarca önünden geçtim, üstündeki yazıyı okumadan. Emekli tarih öğretmeni Nevin Hanım mahalleye taşındıktan sonra her şey değişti. Yazıyı çözünceye kadar iki hafta uğraştı. Meğer çeşmeyi bir sultan ya da paşa değil, dul bir kadın yaptırmış; yoldan geçen susuz kalmasın diye. O günden beri suyu akmadığı hâlde herkes ona başka bakıyor. Belediye onarmadan önce biz temizledik. Açılış gününde Nevin Hanım o kadının adını yüksek sesle okudu. Fatma Hatun. Belki üç yüz yıldır kimse söylememişti.
"""), q=[
  M('Yazıyı kim çözdü?', 'Who deciphered the inscription?', ['Nevin Hanım', 'Murat Bey', 'Belediye başkanı'], 0),
  M('Çeşmeyi kim yaptırmış?', 'Who had the fountain built?', ['Dul bir kadın', 'Bir sultan', 'Bir tüccar'], 0),
  TF('Çeşmenin suyu hâlâ akıyor.', 'Water still runs from the fountain.', False),
  M('Yazıyı çözmek ne kadar sürdü?', 'How long did it take?', ['İki gün', 'İki hafta', 'İki yıl'], 1)], title={'tr': 'Taştaki isim', 'en': 'A name in stone'})

L('c1-u06-l01', t('Konuklara duyuru', """
narrator: Sayın katılımcılar, mahalle kültürü buluşmasına gösterdiğiniz ilgi için teşekkür ederiz. Havalimanından gelecek konuklarımız için cuma günü saat on ve on dörtte iki servis kaldırılacaktır. Servisten yararlanmak isteyenlerin uçuş bilgilerini çarşamba akşamına kadar iletmelerini rica ederiz. Toplu taşımayı tercih edecekler metroyla Kadıköy'e ulaştıktan sonra tabelaları takip edebilir. Kayıt masası sekiz buçukta açılacaktır. Özel beslenme ihtiyacı olanların önceden bildirmesi, ikram planlaması açısından büyük önem taşımaktadır. Sizleri aramızda görmekten memnuniyet duyacağız.
"""), q=[
  M('Servisler hangi gün kalkacak?', 'Which day do the shuttles run?', ['Cuma', 'Cumartesi', 'Çarşamba'], 0),
  M('Uçuş bilgileri ne zamana kadar gönderilmeli?', 'By when must flight details be sent?', ['Çarşamba akşamına', 'Cuma sabahına', 'Pazartesiye'], 0),
  M('Kayıt masası kaçta açılacak?', 'When does registration open?', ['Sekiz buçukta', 'Onda', 'On dörtte'], 0),
  TF('Özel beslenme ihtiyacı bildirilmeli.', 'Dietary needs should be notified.', True)], title={'tr': 'Buluşmaya hazırlık', 'en': 'Getting ready for the meeting'})

L('c1-u06-l02', t('Açılış konuşması', """
zeynep: Sayın konuklar, değerli komşularım. Bu kürsüde bulunmaktan onur duyuyorum, biraz da korkuyorum; çünkü ben konuşmacı değil hemşireyim. Üç yıl önce bu buluşma altı kişilik bir masada tasarlanmıştı. Bugün salonda iki yüzü aşkın kişi görüyorum. Emeği geçen herkese, sandalye taşıyandan afiş asana kadar, içtenlikle teşekkür ederim. İki gün boyunca mahallelerin hafızasını, yalnızlığı ve dayanışmayı konuşacağız. Dileğim, buradan yalnızca notlarla değil, yeni bir komşuyla ayrılmanızdır. Hepinize verimli oturumlar diliyorum.
"""), q=[
  M('Konuşmacının mesleği ne?', "What is the speaker's job?", ['Hemşire', 'Profesör', 'Belediye başkanı'], 0),
  M('Buluşma ilk nerede tasarlandı?', 'Where was the meeting first planned?', ['Altı kişilik bir masada', 'Bir üniversitede', 'İnternette'], 0),
  M('Salonda kaç kişi var?', 'How many people are present?', ['Yirmiden az', 'İki yüzü aşkın', 'Bin'], 1),
  TF('Konuşmacı katılımcıların yeni komşular edinmesini diliyor.', 'She hopes people leave with a new neighbour.', True)], title={'tr': 'Kürsüde ilk söz', 'en': 'First words at the lectern'})

L('c1-u06-l03', t('Bir bildiri sunumu', """
sofia: Bildirimde İstanbul ile Sevilla'daki iki mahallede selamlaşma alışkanlıklarını karşılaştırdım. Öncelikle yöntemden söz edeyim: İki ay boyunca sabah saatlerinde bakkal ve kafelerde gözlem yaptım, yirmi kişiyle görüştüm. İkinci olarak bulgular: Her iki yerde de tanımadık birine selam vermek, küçük dükkânlarda süpermarkete göre çok daha yaygın görülmektedir. Fark ise hal hatır sormanın süresinde ortaya çıkmaktadır. Sonuç olarak selamlaşmayı belirleyen şeyin kültürden çok mekânın büyüklüğü olabileceğini düşünüyorum. Örneklemim küçük; bu nedenle kesin konuşmaktan kaçınıyorum.
"""), q=[
  M('Neyi karşılaştırdı?', 'What did she compare?', ['Selamlaşma alışkanlıklarını', 'Yemekleri', 'Kiraları'], 0),
  M('Kaç kişiyle görüştü?', 'How many people did she interview?', ['İki', 'Yirmi', 'İki yüz'], 1),
  M('Ona göre belirleyici ne olabilir?', 'What may be decisive?', ['Mekânın büyüklüğü', 'Hava', 'Yaş'], 0),
  TF('Sonuçların kesin olduğunu söylüyor.', 'She says the results are conclusive.', False)], title={'tr': 'İki mahalle, bir selam', 'en': 'Two neighbourhoods, one greeting'})

L('c1-u07-l01', t('Sıfırın hikâyesi', """
narrator: Hiçliği göstermek için bir işaret kullanmak, bugün bize çok doğal gelse de insanlığın uzun süre aklına gelmemiştir. Bazı eski toplumlar sayılarda boş kalan basamağı yalnızca aralık bırakarak gösteriyordu. Hintli matematikçiler ise sıfırı başlı başına bir sayı olarak ele aldılar. Bu anlayış, İslam dünyasındaki âlimler aracılığıyla geliştirildi ve yaklaşık birkaç yüzyıl içinde Avrupa'ya ulaştı. Avrupa'da başlangıçta kuşkuyla karşılandı; bazı şehirlerde tüccarların yeni rakamları kullanması sınırlandırıldı. Bugün ise cebinizdeki telefon yalnızca sıfırlar ve birlerle çalışıyor. Hiç, meğer ne çok şeymiş.
"""), q=[
  M('Sıfırı bir sayı olarak kimler ele aldı?', 'Who treated zero as a number?', ['Hintli matematikçiler', 'Romalılar', 'Vikingler'], 0),
  M('Avrupa\'da başta nasıl karşılandı?', 'How was it first received in Europe?', ['Kuşkuyla', 'Sevinçle', 'İlgisizce'], 0),
  M('Telefonlar neyle çalışır?', 'What do phones work with?', ['Sıfırlar ve birlerle', 'Harflerle', 'Kesirlerle'], 0),
  TF('Sıfır fikri insanlığın aklına çok erken gelmiştir.', 'The idea of zero came very early.', False)], title={'tr': 'Hiçin değeri', 'en': 'The value of nothing'})

L('c1-u07-l02', t('Burs programı tanıtımı', """
narrator: Semt vakfımızın burs programına bu yıl başvuru sayısı geçen yıla oranla yüzde kırk arttı. Artışın başlıca nedeni, kira giderlerindeki yükseliş olarak görülüyor. Kırk burs için yüz altmış öğrenci başvurdu; yani her dört adaydan yalnızca biri destek alabilecek. Seçimde not ortalaması bakımından en yüksek olanlar değil, ihtiyaç durumu öncelikli olanlar belirleniyor. Burs sekiz ay süreyle ödenecek ve geri istenmeyecek. Vakıf, bağışçı sayısı artırılabildiği takdirde kontenjanı gelecek yıl elliye çıkarmayı hedefliyor. Aylık küçük bir katkının bile fark yarattığı vurgulanıyor.
"""), q=[
  M('Başvuru sayısı ne kadar arttı?', 'By how much did applications rise?', ['Yüzde dört', 'Yüzde kırk', 'Dört kat'], 1),
  M('Kaç burs var?', 'How many grants are there?', ['Kırk', 'Elli', 'Yüz altmış'], 0),
  M('Seçimde öncelik ne?', 'What has priority in selection?', ['İhtiyaç durumu', 'Not ortalaması', 'Yaş'], 0),
  TF('Burs geri ödenecek.', 'The grant must be repaid.', False)], title={'tr': 'Rakamlarla burs', 'en': 'A scholarship in numbers'})

L('c1-u07-l03', t('Uğurlu kalem', """
burak: Üniversite sınavına hep aynı mavi kalemle girerdim. Onun bana şans getirdiğine inanmıyordum, inanmıyormuş gibi de yapmıyordum; sadece yanımda olmazsa rahat edemiyordum. Bir sabah kalemi evde unuttum. Otobüste fark ettiğimde elim ayağım buz kesti. Yanımda oturan teyze kendi kalemini uzattı: 'Bu kalemle üç çocuk okuttum' dedi. Sınavım gayet iyi geçti. Sonradan öğrendim ki teyzenin hiç çocuğu yokmuş. Demek ki işe yarayan kalem değilmiş, birinin bana güvenmesiymiş. Yine de o kalemi hâlâ saklıyorum, ne olur ne olmaz.
"""), q=[
  M('Mavi kalemsiz nasıl hissediyordu?', 'How did he feel without the blue pen?', ['Rahat edemiyordu.', 'Çok mutluydu.', 'Fark etmiyordu.'], 0),
  M('Kalemi kim verdi?', 'Who gave him a pen?', ['Otobüsteki teyze', 'Annesi', 'Gözetmen'], 0),
  TF('Teyzenin üç çocuğu vardı.', 'The woman had three children.', False),
  M('Ona göre ne işe yaramış?', 'What does he think really helped?', ['Birinin güvenmesi', 'Kalemin rengi', 'Şanslı gün'], 0)], title={'tr': 'İnanır mısın, inanmaz mısın?', 'en': 'Do you believe it or not?'})

L('c1-u08-l01', t('Meraklı bir bilim insanı', """
narrator: Kurgu bu ya, adı Nesrin Aral olsun. Çocukluğunda evdeki saatleri söken, geri takarken hep bir vida artıran meraklı bir kızdı. Küçük bir kasabada büyüdü; lisede laboratuvar yoktu, deneyleri annesinin mutfağında yaptı. Üniversiteyi burslu okuduktan sonra toprak bilimine yöneldi. Çalışkan olduğu kadar inatçıydı: Aynı ölçümü kuşku duyduğu sürece yinelerdi. Yıllar süren araştırması, kuraklığa dayanıklı ekim yöntemlerine katkı sağladı. Ödül töreninde alçakgönüllüce şöyle dedi: 'Ben bir şey keşfetmedim; çiftçilerin bildiğini ölçtüm.' Emekli olduktan sonra kasabasındaki liseye bir laboratuvar kurdurdu.
"""), q=[
  M('Deneylerini lisede nerede yaptı?', 'Where did she do experiments?', ['Annesinin mutfağında', 'Laboratuvarda', 'Tarlada'], 0),
  M('Hangi alana yöneldi?', 'Which field did she choose?', ['Toprak bilimi', 'Gökbilim', 'Tıp'], 0),
  TF('Ölçümleri bir kez yapıp bırakırdı.', 'She measured once and stopped.', False),
  M('Emekli olunca ne yaptırdı?', 'What did she have built?', ['Bir laboratuvar', 'Bir kütüphane', 'Bir çeşme'], 0)])

L('c1-u08-l02', t('El yazısı bizi anlatır mı?', """
murat: Geçen akşam bir müşteri peçetedeki imzama bakıp içine kapanık olduğumu söyledi. Ben mi? Bütün mahalle güldü. Merak edip araştırdım. El yazısından karakter okunabileceği sıkça iddia edilmektedir; ancak bunu doğrulayan güvenilir bir kanıt bulunmamaktadır. Yazınız yorgunluğunuzdan, kaleminizden, hatta masanın sallanmasından etkilenebilir. Yorumlar da genellikle herkese uyacak kadar geneldir: 'Bazen neşeli, bazen düşüncelisiniz.' Kim değil ki? Eğlence olarak itirazım yok. Ama bir işe alımda buna bakılıyorsa, o iş yerinden uzak durmanızı öneririm.
"""), q=[
  M('Müşteri Murat Bey için ne dedi?', 'What did the customer say about him?', ['İçine kapanık olduğunu', 'Çok neşeli olduğunu', 'Yalancı olduğunu'], 0),
  TF('El yazısıyla karakter okuma bilimsel olarak kanıtlanmıştır.', 'Graphology is scientifically proven.', False),
  M('Yazıyı ne etkileyebilir?', 'What can affect handwriting?', ['Yorgunluk ve kalem', 'Burç', 'Kan grubu'], 0),
  M('Murat Bey neye karşı uyarıyor?', 'What does he warn against?', ['İşe alımda kullanılmasına', 'Peçeteye yazmaya', 'İmza atmaya'], 0)])

L('c1-u08-l03', t('İlk izlenim', """
irem: Yeni komşumuz Tarık Bey için ilk gün kararımı vermiştim: Kaşları çatık, sesi alçak, selamı kısa. Kibirli bir adam olduğu izlenimini veriyordu. Haftalarca ona mesafeli davrandım. Bir gece Pamuk kayboldu. Kapıyı el feneriyle çalan ilk kişi o oldu. Meğer gözleri iyi görmediği için kaşlarını çatıyormuş; alçak sesle konuşması da karısı hasta olduğundan kalma bir alışkanlıkmış. Yüz hatlarına bakılırsa sertti, davranışlarına bakılırsa mahallenin en yumuşak insanı. İlk izlenim büsbütün boş olmamakla birlikte, ona dayanarak hüküm vermek haksızlıkmış.
"""), q=[
  M('Tarık Bey ilk gün nasıl görünüyordu?', 'How did Tarık seem at first?', ['Kibirli', 'Neşeli', 'Utangaç'], 0),
  M('Pamuk kaybolunca ne yaptı?', 'What did he do when Pamuk was lost?', ['El feneriyle kapıyı çaldı.', 'Şikâyet etti.', 'Uyudu.'], 0),
  M('Kaşlarını neden çatıyormuş?', 'Why did he frown?', ['Gözleri iyi görmediği için', 'Kızgın olduğu için', 'Güneş yüzünden'], 0),
  TF('İrem ilk izlenime dayanarak hüküm vermenin haksız olduğunu düşünüyor.', 'İrem thinks judging on first impressions is unfair.', True)])
