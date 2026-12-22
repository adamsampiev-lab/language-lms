from dsl import *

U('b1', 1, 'Olan biten', "What's going on")
U('b1', 2, 'Sence?', 'What do you think?')
U('b1', 3, 'Sıralar ve raflar', 'Desks and shelves')
U('b1', 4, 'Tanıştıkça', 'Getting to know each other')
U('b1', 5, 'Kendi yolumda', 'On my own path')
U('b1', 6, 'Anlat bakalım', 'Tell us a story')
U('b1', 7, 'Mumlar ve şekerler', 'Candles and sweets')
U('b1', 8, 'Hayat yolu', "Life's road")

L('b1-u01-l01', t('Apartmandan dedikodular', """
zeynep: Duydun mu? Üçüncü kata yeni biri taşınmış.
irem: Evet, dün merdivenden çıkarken gördüm. Uzun boylu, gözlüklü, kıvırcık saçlı bir adam.
zeynep: Ne iş yapıyormuş?
irem: Bilmiyorum. Ama eşyaları taşınırken kocaman bir piyano vardı.
zeynep: Demek müzisyen. Geceleri çalarken uyuyamayız.
irem: Belki güzel çalıyordur. Hoş geldine giderken kek götürelim.
"""), q=[
  M('Yeni komşu hangi kata taşınmış?', 'Which floor did the new neighbour move to?', ['İkinci', 'Üçüncü', 'Dördüncü'], 1),
  M('Adam nasıl görünüyor?', 'What does he look like?', ['Kısa, sakallı', 'Uzun boylu, gözlüklü', 'Yaşlı, saçsız'], 1),
  M('Eşyalarının arasında ne vardı?', 'What was among his things?', ['Piyano', 'Bisiklet', 'Akvaryum'], 0),
  TF('İrem komşuya kek götürmek istiyor.', 'İrem wants to take him a cake.', True)])

L('b1-u01-l02', t('Akşam bülteni', """
narrator: İyi akşamlar. Kadıköy'de öğleden sonra ilginç bir olay yaşandı. Bir martı, açık pencereden bir eczaneye girdi. Eczacı o sırada bir müşteriyle konuşuyordu. Martı rafların arasında dolaşırken müşteriler fotoğraf çekiyordu. İtfaiye gelmeden önce martı kendi kendine kapıdan çıkıp gitti. Kimse yaralanmadı. Hava durumuna gelince, yarın hafif yağmur bekleniyor.
"""), q=[
  M('Eczaneye ne girdi?', 'What got into the pharmacy?', ['Bir kedi', 'Bir martı', 'Bir köpek'], 1),
  M('Eczacı o sırada ne yapıyordu?', 'What was the pharmacist doing then?', ['Yemek yiyordu.', 'Bir müşteriyle konuşuyordu.', 'Uyuyordu.'], 1),
  TF('Martıyı itfaiye çıkardı.', 'The fire brigade got the gull out.', False),
  M('Yarın hava nasıl olacak?', 'What will the weather be tomorrow?', ['Karlı', 'Güneşli', 'Hafif yağmurlu'], 2)])

L('b1-u01-l03', t('Nar Çay Bahçesi nasıl açıldı?', """
murat: Yirmi yıl önce bir postanede çalışıyordum. Bir gün eve yürürken boş bir bahçe gördüm. Ortasında küçük bir nar ağacı vardı. O sırada yaşlı bir kadın ağacı suluyordu. Sohbet ederken bana bahçeyi kiraya vermek istediğini söyledi. O gece hiç uyuyamadım. Bir ay sonra işimi bıraktım ve üç masayla çay satmaya başladım.
"""), q=[
  M('Murat Bey önce nerede çalışıyordu?', 'Where did Murat Bey work before?', ['Bankada', 'Postanede', 'Okulda'], 1),
  M('Bahçenin ortasında ne vardı?', 'What was in the middle of the garden?', ['Nar ağacı', 'Havuz', 'Çeşme'], 0),
  M('Yaşlı kadın ne yapıyordu?', 'What was the old woman doing?', ['Ağacı suluyordu.', 'Kitap okuyordu.', 'Çay içiyordu.'], 0),
  TF('Murat Bey on masayla başladı.', 'Murat Bey started with ten tables.', False)])

L('b1-u02-l01', t('Bir ebru ustasıyla söyleşi', """
tom: Nermin Hanım, ebruya nasıl başladınız?
zeynep: Komşum bir ustaydı. Onunla balkonda karşılaşır, selamlaşırdık. Bir gün beni atölyesine çağırdı.
tom: Öğrenmek zor muydu?
zeynep: İlk yıl hiçbir lalem laleye benzemedi. Ustamla çok tartıştık ama hiç küsmedik.
tom: Şimdi neler yapıyorsunuz?
zeynep: Haftada iki gün ders veriyorum. Öğrencilerimle birbirimizden çok şey öğreniyoruz.
"""), q=[
  M('Nermin Hanım\'ı atölyeye kim çağırdı?', 'Who invited her to the workshop?', ['Komşusu', 'Annesi', 'Öğretmeni'], 0),
  M('İlk yıl ne zordu?', 'What was hard in the first year?', ['Lale yapmak', 'Atölye bulmak', 'Boya almak'], 0),
  TF('Ustasıyla küstüler.', 'She and her master stopped speaking.', False),
  M('Haftada kaç gün ders veriyor?', 'How many days a week does she teach?', ['Bir', 'İki', 'Beş'], 1)])

L('b1-u02-l02', t('İş görüşmesi', """
murat: Hoş geldin. Daha önce garsonluk yaptın mı?
burak: İki yaz bir sahil kafesinde çalıştım.
murat: Yoğun günlerde ne yaparsın?
burak: Arkadaşlarımla yardımlaşırım. İşi aramızda paylaşırız.
murat: Müşteriyle tartışırsan?
burak: Tartışmam. Önce dinlerim, sonra anlaşmaya çalışırım.
murat: Güzel. Cumartesi dokuzda gel, bir gün deneyelim.
"""), q=[
  M('Burak daha önce nerede çalıştı?', 'Where did Burak work before?', ['Sahil kafesinde', 'Otelde', 'Markette'], 0),
  M('Yoğun günlerde ne yapar?', 'What does he do on busy days?', ['Erken çıkar.', 'Arkadaşlarıyla yardımlaşır.', 'Müşteri almaz.'], 1),
  TF('Burak müşteriyle tartışacağını söylüyor.', 'Burak says he would argue with a customer.', False),
  M('Deneme günü ne zaman?', 'When is the trial day?', ['Cuma', 'Cumartesi', 'Pazar'], 1)])

L('b1-u02-l03', t('Kâğıt mı, ekran mı?', """
murat: Bence gazete kâğıttan okunur. Sayfaları çevirmeyi seviyorum.
sofia: Size katılmıyorum. Telefonda haberler hemen geliyor.
murat: Hızlı geliyor ama kimse sonuna kadar okumuyor.
sofia: Bu konuda haklısınız. Ben de çoğu zaman sadece başlıklara bakıyorum.
murat: Bana göre ikisi de yaşayacak. Hafta içi ekran, pazar günü gazete.
sofia: Anlaştık. Bu pazar gazeteyi birlikte okuyalım.
"""), q=[
  M('Murat Bey neyi seviyor?', 'What does Murat Bey like?', ['Sayfaları çevirmeyi', 'Televizyon izlemeyi', 'Radyo dinlemeyi'], 0),
  M('Sofia\'ya göre telefonun iyi yanı ne?', 'What is good about the phone, says Sofia?', ['Haberler hemen geliyor.', 'Ucuz.', 'Gözleri yormuyor.'], 0),
  TF('Sofia çoğu zaman sadece başlıklara bakıyor.', 'Sofia often only reads headlines.', True),
  M('Ne zaman birlikte okuyacaklar?', 'When will they read together?', ['Pazartesi', 'Pazar', 'Cuma'], 1)])

L('b1-u03-l01', t('Keşke daha erken kalksaydım', """
burak: Ehliyet sınavını kaçırdım.
elif: Nasıl olur? Haftalardır çalışıyordun.
burak: Alarm çalmadı. Uyandığımda saat ondu. Keşke iki alarm kursaydım.
elif: Üzülme. Bir daha ne zaman girebilirsin?
burak: Gelecek ayın on beşinde. Keşke hemen olsa.
elif: Bir ay daha çalışırsan daha rahat geçersin. O sabah seni ben ararım.
"""), q=[
  M('Burak hangi sınavı kaçırdı?', 'Which exam did Burak miss?', ['Üniversite', 'Ehliyet', 'Dil'], 1),
  M('Neden kaçırdı?', 'Why did he miss it?', ['Alarm çalmadı.', 'Otobüs gelmedi.', 'Hastaydı.'], 0),
  M('Tekrar ne zaman girebilir?', 'When can he retake it?', ['Gelecek hafta', 'Gelecek ayın on beşinde', 'Seneye'], 1),
  TF('Elif sınav sabahı Burak\'ı arayacak.', 'Elif will call him that morning.', True)])

L('b1-u03-l02', t('Veli toplantısı', """
narrator: Sevgili veliler, okulumuza hoş geldiniz. Dersler dokuzda başlar, üçte biter. Çocuğunuz hasta olursa lütfen sabah sekize kadar haber verin. Hava güzelse öğle arasını bahçede geçireceğiz. Yağmur yağarsa kütüphanede resim yapacağız. İlk hafta ağlayan çocuklar olabilir. Endişelenmeyin, sabırlı olursak herkes alışacaktır.
"""), q=[
  M('Dersler kaçta biter?', 'When do lessons end?', ['İkide', 'Üçte', 'Dörtte'], 1),
  M('Çocuk hastaysa ne yapmalı?', 'What if a child is ill?', ['Sekize kadar haber vermeli.', 'Mektup yazmalı.', 'Okula getirmeli.'], 0),
  M('Yağmur yağarsa ne yapacaklar?', 'What will they do if it rains?', ['Eve dönecekler.', 'Kütüphanede resim yapacaklar.', 'Bahçede oynayacaklar.'], 1),
  TF('İlk hafta ağlamak yasak.', 'Crying is forbidden in the first week.', False)], title={'tr': 'Okula başlıyoruz', 'en': 'Starting school'})

L('b1-u03-l03', t('Kütüphanede ilk gün', """
zeynep: Üye olmak isterseniz kimliğiniz yeterli. Ücret ödemiyorsunuz.
sofia: Kaç kitap alabilirim?
zeynep: Üç kitap, on beş gün için. Bitiremezseniz süreyi bir kez uzatabilirsiniz.
sofia: Gecikirse ne olur?
zeynep: Para cezası yok, ama geciktiğiniz gün kadar kitap alamazsınız.
sofia: Keşke bu kütüphaneyi daha önce bilseydim. Bilseydim o kadar kitap satın almazdım.
"""), q=[
  M('Üye olmak için ne gerekiyor?', 'What do you need to join?', ['Kimlik', 'Fotoğraf', 'Para'], 0),
  M('Kaç kitap alınabilir?', 'How many books can you borrow?', ['İki', 'Üç', 'Beş'], 1),
  TF('Geç getirince para cezası var.', 'There is a fine for late books.', False),
  M('Sofia neye üzülüyor?', 'What does Sofia regret?', ['Kütüphaneyi daha önce bilmemesine', 'Kitabı kaybetmesine', 'Geç kalmasına'], 0)], title={'tr': 'Kütüphanede bir gün', 'en': 'A day at the library'})

L('b1-u04-l01', t('Ne zamandır Türkçe öğreniyorsun?', """
tom: İstanbul'a geleli on sekiz ay oldu. Geldiğimden beri her gün yeni bir kelime yazıyorum. İlk aylarda sadece 'bir çay lütfen' diyebiliyordum. Murat Bey'le tanışalı konuşmam çok gelişti, çünkü benimle hiç İngilizce konuşmuyor. Altı aydır bir de Türkçe radyo dinliyorum. Artık rüyalarımda bile bazen Türkçe konuşuyorum.
"""), q=[
  M('Tom İstanbul\'a geleli ne kadar oldu?', 'How long has Tom been in Istanbul?', ['Sekiz ay', 'On sekiz ay', 'Üç yıl'], 1),
  M('Geldiğinden beri her gün ne yapıyor?', 'What has he done daily since?', ['Kelime yazıyor.', 'Spor yapıyor.', 'Mektup gönderiyor.'], 0),
  M('Konuşması neden gelişti?', 'Why has his speaking improved?', ['Murat Bey onunla İngilizce konuşmuyor.', 'Kursa gidiyor.', 'Film izliyor.'], 0),
  TF('Bir yıldır radyo dinliyor.', 'He has listened to the radio for a year.', False)])

L('b1-u04-l02', t('Kiralık daire', """
emre: Daire ikinci katta, iki oda bir salon. Balkonu güneye bakıyor.
sofia: Kirası ne kadar?
emre: On sekiz bin lira. Bir kira da depozito ödemelisiniz.
sofia: Eşyalı mı?
emre: Mutfakta buzdolabı ve ocak var. Yatağı siz almalısınız.
sofia: Kedi getirebilir miyim?
emre: Ev sahibi izin veriyor, ama koltuklara dikkat etmelisiniz.
"""), q=[
  M('Daire kaçıncı katta?', 'Which floor is the flat on?', ['Giriş', 'İkinci', 'Beşinci'], 1),
  M('Balkon nereye bakıyor?', 'Which way does the balcony face?', ['Kuzeye', 'Güneye', 'Denize'], 1),
  TF('Yatak eve dahil.', 'A bed comes with the flat.', False),
  M('Ev sahibi neye izin veriyor?', 'What does the landlord allow?', ['Kediye', 'Partiye', 'Boyaya'], 0)])

L('b1-u04-l03', t('Müşteri hizmetleri', """
narrator: Müşteri hizmetlerine hoş geldiniz. Arıza kaydı için biri, sipariş takibi için ikiyi tuşlayın.
zeynep: İyi günler. Yeni aldığımız buzdolabı soğutmuyor.
emre: Fatura tarihiniz nedir?
zeynep: Üç hafta önce aldık, garantisi devam ediyor.
emre: Yarın öğleden önce teknisyen gönderiyorum. Parçayı ücretsiz değiştirtiriz.
zeynep: Yemekler bozulmadan gelsin lütfen.
"""), q=[
  M('Ne arızalı?', 'What is faulty?', ['Çamaşır makinesi', 'Buzdolabı', 'Fırın'], 1),
  M('Ne zaman alınmış?', 'When was it bought?', ['Üç hafta önce', 'Üç yıl önce', 'Dün'], 0),
  M('Teknisyen ne zaman gelecek?', 'When will the technician come?', ['Bugün akşam', 'Yarın öğleden önce', 'Haftaya'], 1),
  TF('Parça için ücret alınacak.', 'The part will be charged.', False)])

L('b1-u05-l01', t('Âşık Dursun', """
narrator: Âşık Dursun bin dokuz yüz otuz yılında Erzincan'ın bir köyünde dünyaya gelir. Sekiz yaşında bir ateşli hastalık yüzünden sağ kulağı duymaz olur. Dayısı oyalansın diye ona eski bir saz verir. Dursun yıllarca kendi kendine çalışır, koyun güderken türkü söyler. Kırk yaşına doğru radyoda sesi duyulur. Dağları, gurbeti ve dostluğu anlatır. Bin dokuz yüz doksan beşte hayata veda eder.
"""), q=[
  M('Dursun nerede doğar?', 'Where is Dursun born?', ["Erzincan'da", "Konya'da", "Muğla'da"], 0),
  M('Sağ kulağı neden duymaz olur?', 'Why does he lose hearing in one ear?', ['Bir kaza yüzünden', 'Ateşli bir hastalık yüzünden', 'Yaşlılık yüzünden'], 1),
  M('Sazı ona kim verir?', 'Who gives him the saz?', ['Dayısı', 'Öğretmeni', 'Kardeşi'], 0),
  TF('Kırk yaşından sonra çalmayı bırakır.', 'He gives up playing after forty.', False)])

L('b1-u05-l02', t('Film gecesi hazırlığı', """
irem: Cuma akşamı bahçede film göstereceğiz. Neler yapmamız lazım?
burak: Önce belediyeden izin almamız gerekiyor. Ben yarın gidip soracağım.
irem: Perde için beyaz bir çarşaf yeter mi?
burak: Yeter, ama rüzgâr varsa iyi bağlamak şart.
irem: Ben de battaniye toplayacağım. Murat Bey mısır yapmak zorunda kalacak, çünkü söz verdi.
"""), q=[
  M('Film ne zaman?', 'When is the film?', ['Cuma akşamı', 'Cumartesi', 'Pazar sabahı'], 0),
  M('Önce ne yapmaları gerekiyor?', 'What must they do first?', ['İzin almaları', 'Bilet satmaları', 'Sandalye almaları'], 0),
  M('Perde ne olacak?', 'What will the screen be?', ['Beyaz çarşaf', 'Duvar', 'Karton'], 0),
  TF('Mısırı Murat Bey yapacak.', 'Murat Bey will make the popcorn.', True)])

L('b1-u05-l03', t('Elli yaşında yüzmek', """
zeynep: Ben elli yaşıma kadar yüzme bilmiyordum. Sudan çok korkuyordum. Torunum doğunca kendime bir söz verdim. Haftada üç sabah havuza gittim. İlk ay sadece kenarda durabildim. Birkaç kez vazgeçmek istedim. Altıncı ayda havuzu baştan sona geçtim. Geçen yaz Büyükada'da denize girdim. Kendimle gurur duyuyorum.
"""), q=[
  M('Ne zamana kadar yüzme bilmiyordu?', 'Until what age could she not swim?', ['Otuz', 'Elli', 'Yetmiş'], 1),
  M('Haftada kaç sabah havuza gitti?', 'How many mornings a week did she go?', ['Bir', 'Üç', 'Yedi'], 1),
  TF('Hiç vazgeçmeyi düşünmedi.', 'She never thought of giving up.', False),
  M('Geçen yaz nerede denize girdi?', 'Where did she swim in the sea last summer?', ["Büyükada'da", "Bodrum'da", "Sinop'ta"], 0)], title={'tr': 'Yılmayanlar', 'en': "Those who don't give up"})

L('b1-u06-l01', t('Kaplumbağa ile martı', """
narrator: Bir zamanlar sahilde yaşlı bir kaplumbağa varmış. Her gün bir martı gelip onunla alay edilmesine neden olurmuş. 'Senin evin sırtında, hiçbir yere gidilmez seninle' dermiş. Bir gece büyük bir fırtına çıkmış. Martının yuvası rüzgârla götürülmüş. Kaplumbağa ona seslenmiş: 'Gel, kabuğumun arkasında dur.' O günden sonra martı bir daha kimseyle alay etmemiş.
"""), q=[
  M('Kaplumbağa nerede yaşıyormuş?', 'Where did the tortoise live?', ['Sahilde', 'Ormanda', 'Dağda'], 0),
  M('Fırtınada ne olmuş?', 'What happened in the storm?', ['Martının yuvası götürülmüş.', 'Kaplumbağa kaybolmuş.', 'Sahil kapanmış.'], 0),
  M('Kaplumbağa ne yapmış?', 'What did the tortoise do?', ['Gülmüş.', 'Martıyı korumuş.', 'Uyumuş.'], 1),
  TF('Martı alay etmeye devam etmiş.', 'The gull kept mocking.', False)])

L('b1-u06-l02', t('Sette bir gün', """
sofia: Geçen hafta mahallemizde bir film çekildi. Sokak sabah altıda kapatıldı. Bütün arabalar kaldırıldı ve dükkânların tabelaları değiştirildi. Nar Çay Bahçesi eski bir kahvehaneye dönüştürüldü. Murat Bey'e küçük bir rol verildi. Sadece 'Çaylar geliyor' diyecekti, ama sahne tam on iki kez çekildi.
"""), q=[
  M('Sokak kaçta kapatıldı?', 'When was the street closed?', ['Altıda', 'Sekizde', 'On ikide'], 0),
  M('Çay bahçesi neye dönüştürüldü?', 'What was the tea garden turned into?', ['Eski bir kahvehaneye', 'Bir okula', 'Bir bankaya'], 0),
  M('Murat Bey ne diyecekti?', 'What was Murat Bey to say?', ["'Çaylar geliyor'", "'Hoş geldiniz'", "'Film bitti'"], 0),
  TF('Sahne bir kerede çekildi.', 'The scene was done in one take.', False)])

L('b1-u06-l03', t('Festival programı', """
narrator: Kadıköy Kitap ve Müzik Günleri yarın başlıyor. Açılış saat on birde meydanda yapılacak. Öğleden sonra çocuklar için masal çadırı kurulacak. Cumartesi akşamı genç öykü yazarlarına ödülleri verilecek. Konserler ücretsiz, ama atölyeler için önceden kayıt yaptırılması gerekiyor. Yağmur durumunda etkinlikler kültür merkezine taşınacak.
"""), q=[
  M('Açılış nerede yapılacak?', 'Where is the opening?', ['Meydanda', 'Sahilde', 'Okulda'], 0),
  M('Ödüller kime verilecek?', 'Who gets the awards?', ['Genç öykü yazarlarına', 'Aşçılara', 'Sporculara'], 0),
  M('Ne için kayıt gerekiyor?', 'What needs registration?', ['Konserler', 'Atölyeler', 'Açılış'], 1),
  TF('Yağmur yağarsa festival iptal edilecek.', 'The festival is cancelled if it rains.', False)])

L('b1-u07-l01', t('Bizim evde yılbaşı', """
emre: Bizim evde yılbaşı akşamı hiç değişmez. Annemin yaptığı iç pilavı yeriz. Babamın aldığı kestaneleri sobada pişiririz. Gece yarısına kadar uyumayan kazanır ve ilk hediyeyi açar. Geçen yıl en çok sevdiğim şey yeğenimin hazırladığı kartlardı. Her kartta o yıl yaptığımız komik bir şey yazıyordu.
"""), q=[
  M('Pilavı kim yapar?', 'Who makes the pilaf?', ['Annesi', 'Babası', 'Yeğeni'], 0),
  M('Kestaneleri nerede pişirirler?', 'Where do they roast chestnuts?', ['Fırında', 'Sobada', 'Mangalda'], 1),
  M('İlk hediyeyi kim açar?', 'Who opens the first present?', ['En küçük olan', 'Gece yarısına kadar uyumayan', 'Misafir'], 1),
  TF('Kartları yeğeni hazırlamış.', 'The cards were made by the nephew or niece.', True)])

L('b1-u07-l02', t('Bayram sabahı', """
irem: Çocukken bayram sabahlarında en sevdiğim şey yeni ayakkabılarımdı. Onları giydiğim an koşmak isterdim. Dedemin elini öptüğümüz oda hep kolonya kokardı. Anneannemin şekerleri sakladığı yeri herkes bilirdi ama kimse söylemezdi. Şimdi yaşadığım şehirde ailem yok. Yine de bayramda komşularıma baklava götürüyorum ve 'Bayramınız kutlu olsun' diyorum.
"""), q=[
  M('Çocukken en sevdiği şey neydi?', 'What did she love most as a child?', ['Yeni ayakkabıları', 'Harçlık', 'Tatil'], 0),
  M('Oda ne kokardı?', 'What did the room smell of?', ['Kahve', 'Kolonya', 'Çiçek'], 1),
  TF('Şekerlerin yerini kimse bilmezdi.', 'Nobody knew where the sweets were.', False),
  M('Şimdi bayramda ne yapıyor?', 'What does she do at bayram now?', ['Komşulara baklava götürüyor.', 'Tatile gidiyor.', 'Çalışıyor.'], 0)])

L('b1-u07-l03', t('Gizli plan', """
elif: Cumartesi Murat Bey'in doğum günü. Hiçbir şey bilmeyecek.
tom: Pastayı alacak olan kim?
elif: Sofia. Ben süsleri asacağım.
tom: Benim yapacağım şey ne?
elif: Onu bahçeden uzak tutacaksın. Balık pazarına götür.
tom: Ne zaman döneceğiz?
elif: Saat beşte. Kapıdan gireceği an herkes 'İyi ki doğdun' diye bağıracak.
"""), q=[
  M('Parti ne zaman?', 'When is the party?', ['Cuma', 'Cumartesi', 'Pazar'], 1),
  M('Pastayı kim alacak?', 'Who will get the cake?', ['Tom', 'Elif', 'Sofia'], 2),
  M('Tom Murat Bey\'i nereye götürecek?', 'Where will Tom take him?', ['Balık pazarına', 'Sinemaya', 'Berbere'], 0),
  TF('Saat beşte dönecekler.', 'They will return at five.', True)])

L('b1-u08-l01', t('Kuyu başındaki söz', """
narrator: Eski zamanlarda bir köyde Yusuf adında genç bir marangoz yaşarmış. Su almaya giderken Gülsüm'ü görmüş ve âşık olmuş. Gülsüm'ün babası 'Kendi elinle bir ev yapmadan olmaz' demiş. Yusuf üç yıl çalışmış. Ev biterken Gülsüm'ün ailesi başka bir şehre göç etmiş. Yusuf kapıyı yapmış, pencereleri takmış ve beklemiş. Bir bahar sabahı kuyunun başında yine karşılaşmışlar.
"""), q=[
  M('Yusuf ne iş yaparmış?', "What was Yusuf's trade?", ['Marangoz', 'Çoban', 'Fırıncı'], 0),
  M('Gülsüm\'ün babası ne istemiş?', "What did Gülsüm's father ask?", ['Bir ev yapmasını', 'Altın vermesini', 'Şehre gitmesini'], 0),
  M('Kaç yıl çalışmış?', 'How many years did he work?', ['Bir', 'Üç', 'Yedi'], 1),
  TF('Sonunda tekrar karşılaşmışlar.', 'In the end they met again.', True)], title={'tr': 'Aşk hikâyeleri', 'en': 'Love stories'})

L('b1-u08-l02', t('Başarı nedir?', """
narrator: Bir radyo programında dinleyicilere başarının sırrını sorduk.
burak: Bence her gün az da olsa çalışmak lazım. Ben gitarı böyle öğrendim.
zeynep: Hata yapmaktan korkmamak gerekiyor. Korksaydım hemşire olamazdım.
murat: Sabır! Ayrıca iyi bir çay. Dükkânı açtığımdan beri ikisi de hiç eksik olmadı.
"""), q=[
  M('Burak\'a göre ne lazım?', 'What does Burak think is needed?', ['Her gün çalışmak', 'Para', 'Şans'], 0),
  M('Zeynep neyden korkmamalı diyor?', 'What should one not fear, says Zeynep?', ['Hata yapmaktan', 'Sınavdan', 'İnsanlardan'], 0),
  M('Burak neyi öğrendi?', 'What did Burak learn?', ['Gitarı', 'Fransızcayı', 'Yüzmeyi'], 0),
  TF('Murat Bey sabrın önemli olduğunu söylüyor.', 'Murat Bey says patience matters.', True)])

L('b1-u08-l03', t('Murat Bey anlatıyor', """
murat: İzmir'de doğdum, zeytin toplayarak büyüdüm. On sekizimde İstanbul'a gelen bir kamyona bindim. Beni yanına alan bir fırıncı oldu. Sonra postanede işe girdim. Eşimle mektup gönderirken tanıştık. Bahçeyi açacağım gün çok korkuyordum. Şimdi iki çocuğum, bir torunum ve bir de Pamuk var. Yaptıklarımdan hiç pişman değilim.
"""), q=[
  M('Murat Bey nerede doğdu?', 'Where was Murat Bey born?', ["Ankara'da", "İzmir'de", "Bursa'da"], 1),
  M('İstanbul\'a neyle geldi?', 'How did he come to Istanbul?', ['Kamyonla', 'Trenle', 'Uçakla'], 0),
  M('Eşiyle nerede tanıştı?', 'Where did he meet his wife?', ['Postanede', 'Fırında', 'Düğünde'], 0),
  TF('Yaptıklarına pişman.', 'He regrets what he has done.', False)])
