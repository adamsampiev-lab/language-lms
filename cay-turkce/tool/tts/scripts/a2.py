from dsl import *

U('a2', 1, 'Zaman akıp gidiyor', 'Time flies')
U('a2', 2, 'Kendine iyi bak', 'Take care of yourself')
U('a2', 3, 'İş güç bitince', 'When the work is done')
U('a2', 4, 'Yola çıkalım', "Let's hit the road")
U('a2', 5, 'Çarşı pazar', 'Out shopping')
U('a2', 6, 'İçimizden geçenler', 'What we feel')
U('a2', 7, 'Fişe takılı hayat', 'Plugged-in life')
U('a2', 8, 'Kimsin sen?', 'Who are you?')

L('a2-u01-l01', t('Zeynep kendini anlatıyor', """
zeynep: Merhaba, ben Zeynep. Bursa'da doğdum. Liseden sonra İzmir'e gittim ve orada hemşirelik okudum. Okulu bitirdikten sonra bir yıl Van'da çalıştım. Şimdi Kadıköy'de bir hastanede çalışıyorum. İşe gitmeden önce her sabah çay bahçesine uğruyorum. Bir kızım var, adı Defne. Hafta sonları Defne'yle bisiklete biniyoruz.
"""), q=[
  M('Zeynep nerede doğdu?', 'Where was Zeynep born?', ["İzmir'de", "Bursa'da", "Van'da"], 1),
  M('Okulu bitirdikten sonra nerede çalıştı?', 'Where did she work after school?', ["Van'da", "Bursa'da", "İzmir'de"], 0),
  M('İşe gitmeden önce ne yapıyor?', 'What does she do before work?', ['Spor yapıyor.', 'Çay bahçesine uğruyor.', 'Kızını uyutuyor.'], 1),
  TF('Zeynep hafta sonları kızıyla yüzüyor.', 'At weekends Zeynep swims with her daughter.', False)])

L('a2-u01-l02', t('Dedemin dükkânı', """
emre: Dedem eskiden küçük bir köyde yaşarmış. On beş yaşında İstanbul'a gelmiş. Cebinde hiç parası yokmuş. Önce bir fırında çalışmış. Sabahları simit satmış, akşamları okula gitmiş. Yıllar sonra Kadıköy'de küçük bir dükkân açmış. Babaannemle o dükkânda tanışmış. Babaannem her gün gelip aynı poğaçayı alırmış. Şimdi o dükkânda ben çalışıyorum.
"""), q=[
  M('Dede İstanbul\'a kaç yaşında gelmiş?', 'How old was the grandfather when he came to Istanbul?', ['On', 'On beş', 'Yirmi'], 1),
  M('Önce nerede çalışmış?', 'Where did he work first?', ['Bir fırında', 'Bir okulda', 'Bir bankada'], 0),
  M('Babaanneyle nerede tanışmış?', 'Where did he meet the grandmother?', ['Okulda', 'Köyde', 'Dükkânda'], 2),
  TF('Şimdi dükkânda konuşan kişi çalışıyor.', 'The speaker works in the shop now.', True)])

L('a2-u01-l03', t('Dört şehir, dört kişi', """
murat: Benim dört eski arkadaşım var. Hepsi başka bir şehirde yaşıyor. Kemal Antalya'da yaşıyor, bir otelde aşçı. Sevim Trabzon'da, balık lokantası var. Orhan Konya'da, müzede rehber. Nermin de Gaziantep'te, baklava yapıyor. Seneye hepsini ziyaret edeceğim.
"""), t('Otogar anonsu', """
narrator: Sayın yolcular, dikkat lütfen! Saat on dört otuzda kalkacak olan Eskişehir otobüsü yirmi dakika gecikecek. Yolcularımız üç numaralı perondan binecek. İyi yolculuklar dileriz.
"""), pairs=[['Kemal', 'Antalya'], ['Sevim', 'Trabzon'], ['Orhan', 'Konya'], ['Nermin', 'Gaziantep']],
  also=[M('Otobüs saat kaçta kalkacaktı?', 'When was the bus due to leave?', ['On dörtte', 'On dört otuzda', 'On beşte'], 1),
        M('Otobüs kaç dakika gecikecek?', 'How late will the bus be?', ['On', 'Yirmi', 'Otuz'], 1),
        TF('Yolcular üç numaralı perondan binecek.', 'Passengers board at platform three.', True)],
  tutor="Track 1: Murat Bey talks about four friends and their cities. Pause after each and ask 'Hangi şehir?'. Track 2: a bus station announcement. Ask about the time and the platform.",
  study='Listen to both tracks, then do the two sets of questions below.')

L('a2-u02-l01', t('Grip mi, nezle mi?', """
irem: Alo, Elif? Sesin çok kötü.
elif: Evet, hastayım. Başım ağrıyor, burnum akıyor. Yüzüm bembeyaz.
irem: Ateşin var mı?
elif: Hayır, ateşim yok.
irem: O zaman nezle olabilirsin. Bol bol su iç. Ihlamur yap, içine limon koy.
elif: İlaç almalı mıyım?
irem: Önce doktora sormalısın. Bugün işe gitme, evde dinlen.
elif: Tamam, Murat Bey'e haber vereceğim.
"""), q=[
  M('Elif\'in nesi var?', "What's wrong with Elif?", ['Dişi ağrıyor.', 'Başı ağrıyor, burnu akıyor.', 'Ayağı ağrıyor.'], 1),
  TF('Elif\'in ateşi var.', 'Elif has a temperature.', False),
  M('İrem ne içmesini söylüyor?', 'What does İrem tell her to drink?', ['Kahve', 'Ihlamur', 'Ayran'], 1),
  M('Elif kime haber verecek?', 'Who will Elif tell?', ["Murat Bey'e", 'Doktora', "Tom'a"], 0)])

L('a2-u02-l02', t('Mahallede temizlik günü', """
narrator: Sevgili komşular! Bu pazar mahallemizde temizlik günü var. Saat onda parkın girişinde buluşacağız. Eldiven ve büyük torbaları belediye verecek. Siz su şişenizi getirin. Plastik, cam ve kâğıdı ayrı torbalara koyacağız. Temizlikten sonra Nar Çay Bahçesi herkese çay ikram edecek. Parkımız yine pırıl pırıl olsun!
"""), q=[
  M('Temizlik hangi gün?', 'Which day is the clean-up?', ['Cumartesi', 'Pazar', 'Cuma'], 1),
  M('Nerede buluşacaklar?', 'Where will they meet?', ['Parkın girişinde', 'Okulun önünde', 'Sahilde'], 0),
  M('Komşular ne getirmeli?', 'What should the neighbours bring?', ['Eldiven', 'Su şişesi', 'Torba'], 1),
  TF('Temizlikten sonra çay ücretli.', 'After the clean-up you pay for tea.', False)])

L('a2-u02-l03', t('Sabah trafik bülteni', """
narrator: Günaydın, İstanbul! Köprüden Kadıköy'e kadar trafik çok yoğun. Sahil yolunda bir otobüs bozuldu, lütfen ara sokakları kullanın. Vapurlar ise rahat. Bisiklet gibi küçük araçlarla yola çıkanlar kask takmayı unutmasın.
"""), t('Eczanede', """
burak: Merhaba, bisikletten düştüm. Dizim biraz acıyor.
zeynep: Geçmiş olsun! Bakayım. Kırık yok, küçük bir yara var. Önce temizleyelim, sonra bant yapıştıralım.
burak: Koşabilir miyim?
zeynep: Bugün koşma. İki gün dinlen.
"""), q=[
  M('Sahil yolunda ne oldu?', 'What happened on the coast road?', ['Bir otobüs bozuldu.', 'Yol kapandı, çünkü kar yağdı.', 'Bir vapur gecikti.'], 0),
  TF('Vapurlarda da yoğunluk var.', 'The ferries are crowded too.', False),
  M('Burak nereden düştü?', 'What did Burak fall off?', ['Merdivenden', 'Bisikletten', 'Otobüsten'], 1),
  M('Zeynep kaç gün dinlenmesini söylüyor?', 'How many days should he rest?', ['Bir', 'İki', 'Beş'], 1)])

L('a2-u03-l01', t('Benim okuma köşem', """
sofia: Ben akşamları kitap okurum. Pencerenin yanında küçük bir köşem var. Orada eski bir koltuk ve bir lamba duruyor. Genellikle yemekten sonra yarım saat okurum. Polisiye romanları çok severim. Telefonumu başka odaya bırakırım. Cumartesi günleri de arkadaşlarımla buluşurum, okuduklarımızı konuşuruz.
"""), q=[
  M('Sofia ne zaman okur?', 'When does Sofia read?', ['Sabahları', 'Akşamları', 'Öğle arasında'], 1),
  M('Köşesinde ne var?', 'What is in her corner?', ['Koltuk ve lamba', 'Masa ve bilgisayar', 'Yatak'], 0),
  M('Ne tür kitaplar sever?', 'What kind of books does she like?', ['Şiir', 'Polisiye', 'Tarih'], 1),
  TF('Okurken telefonu yanındadır.', 'Her phone is next to her while she reads.', False)])

L('a2-u03-l02', t('Akşam hangi film?', """
tom: Bu akşam parkta film var. Bence gidelim.
sofia: Ne filmi?
tom: Bir komedi. Adı Kayıp Çaydanlık. Bir adam çaydanlığını arıyor, bütün mahalle ona yardım ediyor.
sofia: Komik gibi. Ama hava soğuk, belki yağmur yağar.
tom: Bu yüzden battaniye getireceğim.
sofia: Tamam. Sen battaniye getir, ben de ya börek ya kek getiririm.
tom: Saat dokuzda başlıyor. Sekiz buçukta burada buluşalım.
"""), q=[
  M('Film nerede?', 'Where is the film?', ['Sinemada', 'Parkta', 'Evde'], 1),
  M('Filmde adam ne arıyor?', 'What is the man in the film looking for?', ['Çaydanlığını', 'Kedisini', 'Arabasını'], 0),
  M('Tom ne getirecek?', 'What will Tom bring?', ['Börek', 'Battaniye', 'Şemsiye'], 1),
  TF('Film saat sekiz buçukta başlıyor.', 'The film starts at half past eight.', False)])

L('a2-u03-l03', t('Boş zamanlarımız', """
zeynep: Ben Gülay'ı anlatayım. Gülay hem yemek kursuna gider hem de bahçeyle uğraşır.
burak: Bizim Barış ise ne spor yapar ne televizyon izler. O satranç oynar ve fotoğraf çeker.
irem: Ece de müziği çok sever. Koroda şarkı söyler, hafta sonu da dans eder.
"""), pairs=[['Gülay', 'yemek kursuna gider ve bahçeyle uğraşır'], ['Barış', 'satranç oynar ve fotoğraf çeker'], ['Ece', 'koroda şarkı söyler ve dans eder']],
  tutor="Three friends talk about other people's hobbies. Pause after each one and ask: 'Ne yapar?'",
  study='Listen and match each person with what they do.')

L('a2-u04-l01', t('Müzede rehber', """
narrator: Hoş geldiniz. Bu antik tiyatro yaklaşık iki bin yıllık. Burada on bin kişi oturabiliyordu. Önce sahneyi göreceğiz, sonra en üst sıraya çıkacağız. Yukarıdan deniz görünüyor. Lütfen taşlara yazı yazmayın ve yanınızdan su eksik etmeyin. Turumuz bir saat sürecek.
"""), q=[
  M('Tiyatro kaç yıllık?', 'How old is the theatre?', ['İki yüz', 'İki bin', 'On bin'], 1),
  M('En üstten ne görünüyor?', 'What can you see from the top?', ['Dağ', 'Deniz', 'Şehir'], 1),
  TF('Taşlara yazı yazmak yasak.', 'Writing on the stones is not allowed.', True),
  M('Tur ne kadar sürecek?', 'How long is the tour?', ['Yarım saat', 'Bir saat', 'İki saat'], 1)])

L('a2-u04-l02', t('Pansiyona telefon', """
tom: İyi günler. Ağustosta iki gece için bir oda istiyorum.
zeynep: Tabii. Kaç kişisiniz?
tom: İki kişiyiz. Deniz gören oda var mı?
zeynep: Deniz görmüyor ama bahçeye bakan sakin bir oda var. Kahvaltı fiyata dahil.
tom: Güzel. Girişte bir şey yapmamız gerekiyor mu?
zeynep: Kimliklerinizi getirmenizi rica ediyorum. Bir de saat ikiden sonra gelmenizi söylüyoruz.
"""), t('Kastamonu\'da yaz', """
emre: Yazları Karadeniz serin olur ve sık sık yağmur yağar. Annem her zaman 'Yanına bir hırka al' der. Köyde sabahları sis olur, öğleden sonra güneş açar. Herkes bahçede mısır pişirir.
"""), q=[
  M('Tom kaç gece kalmak istiyor?', 'How many nights does Tom want?', ['Bir', 'İki', 'Yedi'], 1),
  M('Oda nereye bakıyor?', 'What does the room look onto?', ['Denize', 'Bahçeye', 'Yola'], 1),
  TF('Kahvaltı için ayrıca para ödenecek.', 'Breakfast costs extra.', False),
  M('Anne ne der?', 'What does the mother say?', ["'Şemsiyeni unutma.'", "'Yanına bir hırka al.'", "'Erken dön.'"], 1)])

L('a2-u04-l03', t('Sütlaç tarifi', """
irem: Bugün sütlaç yapıyoruz. Yarım su bardağı pirinci yıkayın ve suda pişirin. Sonra bir litre süt ekleyin. Kaynayınca bir su bardağı şeker koyun. Karıştırmayı unutmayın. En sonunda kâselere paylaştırın ve soğutun. Üstüne tarçın serpin. Afiyet olsun!
"""), q=[
  M('Önce ne yapıyoruz?', 'What do we do first?', ['Pirinci pişiriyoruz.', 'Sütü soğutuyoruz.', 'Tarçın koyuyoruz.'], 0),
  M('Ne kadar süt gerekiyor?', 'How much milk is needed?', ['Yarım litre', 'Bir litre', 'İki litre'], 1),
  M('Üstüne ne serpiyoruz?', 'What do we sprinkle on top?', ['Ceviz', 'Tarçın', 'Fıstık'], 1),
  TF('Bu tarifte şeker yok.', 'There is no sugar in this recipe.', False)])

L('a2-u05-l01', t('Pazarda', """
narrator: Gel, gel! Taze domates, kilosu otuz lira!
murat: Kolay gelsin. İki kilo domates, bir kilo da biber.
emre: Buyurun abi. Çilek de var, mis gibi.
murat: Çileği seçerek alabilir miyim?
emre: Tabii, seçip alın.
murat: Toplam ne kadar?
emre: Yüz elli lira. Maydanoz da benden hediye.
"""), q=[
  M('Domatesin kilosu kaç lira?', 'How much is a kilo of tomatoes?', ['Yirmi', 'Otuz', 'Elli'], 1),
  M('Murat Bey kaç kilo domates alıyor?', 'How many kilos does he buy?', ['Bir', 'İki', 'Üç'], 1),
  TF('Satıcı maydanozu ücretsiz veriyor.', 'The seller gives the parsley free.', True),
  M('Toplam ne kadar?', "What's the total?", ['Yüz lira', 'Yüz elli lira', 'İki yüz lira'], 1)])

L('a2-u05-l02', t('Kumbara', """
burak: Küçükken bir kumbaram vardı. Harçlığımın hepsini harcamadan yarısını oraya atardım. Bir yıl sonra kumbarayı açıp kendime bir bisiklet aldım. Şimdi maaşımın bir kısmını bankaya koyuyorum. Dışarıda yemeyip evde yemek yapıyorum. Böylece her ay biraz para artıyor.
"""), q=[
  M('Burak harçlığının ne kadarını biriktirirdi?', 'How much of his pocket money did Burak save?', ['Hepsini', 'Yarısını', 'Hiçbirini'], 1),
  M('Kumbaradaki parayla ne aldı?', 'What did he buy with it?', ['Bir bisiklet', 'Bir telefon', 'Bir kitap'], 0),
  TF('Burak şimdi her gün dışarıda yemek yiyor.', 'Burak eats out every day now.', False),
  M('Maaşının bir kısmını nereye koyuyor?', 'Where does he put part of his salary?', ['Kumbaraya', 'Bankaya', 'Cebine'], 1)])

L('a2-u05-l03', t('Mont alışverişi', """
sofia: Merhaba, kışlık bir mont bakıyorum.
emre: Kaç beden giyiyorsunuz?
sofia: Otuz sekiz.
emre: Lacivert ve yeşil var.
sofia: Yeşili deneyebilir miyim?
emre: Tabii, kabinler sağda.
sofia: Biraz büyük. Otuz altısı var mı?
emre: Var. Bu hafta yüzde yirmi indirimde.
sofia: Harika, baka baka bunu seçtim. Alıyorum.
"""), q=[
  M('Sofia ne arıyor?', 'What is Sofia looking for?', ['Bot', 'Mont', 'Kazak'], 1),
  M('Hangi rengi deniyor?', 'Which colour does she try?', ['Lacivert', 'Yeşil', 'Siyah'], 1),
  M('Sonunda hangi bedeni alıyor?', 'Which size does she take?', ['Otuz altı', 'Otuz sekiz', 'Kırk'], 0),
  TF('Montta indirim yok.', "There's no discount on the coat.", False)])

L('a2-u06-l01', t('Yeni şehirden sesli mesaj', """
irem: Selam Elif! Ankara'ya geldim, yurda yerleştim. Odamdan bütün kampüsü görebiliyorum. Oda arkadaşım Nil çok iyi biri, ama geceleri horluyor, bu yüzden pek uyuyamıyorum. Derslerim güzel. Seni ve Pamuk'u çok özledim. Bayramda gelebilirim. Kendine iyi bak!
"""), q=[
  M('İrem şimdi nerede?', 'Where is İrem now?', ["Ankara'da", "İzmir'de", "Eskişehir'de"], 0),
  M('Neden pek uyuyamıyor?', "Why can't she sleep much?", ['Oda çok soğuk.', 'Nil horluyor.', 'Çok ders çalışıyor.'], 1),
  TF('İrem derslerini sevmiyor.', "İrem doesn't like her classes.", False),
  M('Ne zaman gelebilir?', 'When might she come?', ['Yazın', 'Bayramda', 'Yarın'], 1)])

L('a2-u06-l02', t('Seni ne mutlu eder?', """
narrator: Kadıköy'de insanlara sorduk: Sizi ne mutlu eder?
zeynep: Sabah kızımın gülmesi. Bundan güzel bir şey olamaz.
murat: Benim için dolu bir çay bahçesi. Müşteriler sohbet edince çok seviniyorum.
burak: İyi bir uyku! Bazen hafta sonu öğlene kadar uyuyabiliyorum, o gün çok mutlu oluyorum.
"""), q=[
  M('Zeynep\'i ne mutlu eder?', 'What makes Zeynep happy?', ['Kızının gülmesi', 'Alışveriş', 'Uyku'], 0),
  M('Murat Bey ne zaman seviniyor?', 'When is Murat Bey glad?', ['Müşteriler sohbet edince', 'Bahçe boş olunca', 'Tatile çıkınca'], 0),
  M('Burak neyi seviyor?', 'What does Burak love?', ['Koşmayı', 'İyi bir uykuyu', 'Yemek yapmayı'], 1),
  TF('Bu konuşma Kadıköy\'de yapılıyor.', 'These interviews are in Kadıköy.', True)])

L('a2-u06-l03', t('Pamuk ve balık', """
murat: Dün akşam eve balık almışım, mutfağa koymuşum. Sonra telefon çalmış, on dakika konuşmuşum. Bir de baktım, tabak boş! Pamuk koltukta uyuyor. 'Pamuk, balığı sen mi yedin?' dedim. Gözünü bile açmadı. Ama bıyığında küçük bir balık pulu vardı. O günden beri balığı dolaba koyuyorum.
"""), q=[
  M('Murat Bey balığı nereye koymuş?', 'Where did Murat Bey put the fish?', ['Mutfağa', 'Balkona', 'Çantaya'], 0),
  M('Pamuk nerede uyuyordu?', 'Where was Pamuk sleeping?', ['Koltukta', 'Masanın altında', 'Bahçede'], 0),
  M('Pamuk\'un bıyığında ne vardı?', "What was on Pamuk's whiskers?", ['Süt', 'Balık pulu', 'Tüy'], 1),
  TF('Murat Bey artık balığı dolaba koyuyor.', 'Murat Bey now puts fish in the fridge.', True)])

L('a2-u07-l01', t('Evdeki yardımcılar', """
zeynep: Benim evimde en çok çalışan alet çamaşır makinesi. Çamaşır yıkamak için haftada dört kez açıyorum. Çay yapmak için elektrikli çaydanlık kullanıyorum. Ama bulaşık makinem yok, bulaşıkları elde yıkıyorum. Geçen hafta ütüm bozuldu. Tamir ettirmek için servisi aradım, cuma günü gelecekler.
"""), q=[
  M('En çok hangi alet çalışıyor?', 'Which appliance works the most?', ['Çamaşır makinesi', 'Fırın', 'Süpürge'], 0),
  TF('Zeynep\'in bulaşık makinesi var.', 'Zeynep has a dishwasher.', False),
  M('Ne bozuldu?', 'What broke?', ['Ütü', 'Buzdolabı', 'Çaydanlık'], 0),
  M('Servis ne zaman gelecek?', 'When is the repair service coming?', ['Pazartesi', 'Cuma', 'Pazar'], 1)])

L('a2-u07-l02', t('Ne izliyorsunuz?', """
narrator: Üç kişiye 'Televizyon izliyor musunuz?' diye sorduk.
murat: Ben her akşam yemek programı izlerim, yeni tarifler öğrenmek için.
zeynep: Benim televizyonum yok. Dizileri hafta sonu bilgisayardan izliyorum.
emre: Sadece belgesel izlerim. Hayvanları çok seviyorum.
"""), pairs=[['Murat Bey', 'yeni tarifler için yemek programı izler'], ['Zeynep', 'dizileri bilgisayardan izler'], ['Emre', 'sadece belgesel izler']],
  tutor="Three people answer the question. Pause after each and ask: 'Ne izliyor? Neden?'",
  study='Listen and match each person with what they watch.')

L('a2-u07-l03', t('Veterinerde', """
elif: İyi günler. Pamuk dünden beri yemek yemiyor.
zeynep: Bakalım. Ateşi yok. Dışarıda bir şey yemiş olabilir mi?
elif: Dün bahçede otların arasındaydı.
zeynep: Karnı biraz şiş. Bu ilacı vereceğiz. Akşama kadar sadece su içsin.
elif: Teşekkür ederim. Tam ağlamak üzereydim.
zeynep: Merak etmeyin, iki güne iyi olur.
"""), q=[
  M('Pamuk ne zamandan beri yemek yemiyor?', 'Since when has Pamuk not eaten?', ['Dünden beri', 'Bir haftadır', 'Sabahtan beri'], 0),
  TF('Pamuk\'un ateşi var.', 'Pamuk has a temperature.', False),
  M('Akşama kadar ne yapmalı?', 'What should she do until evening?', ['Sadece su içmeli.', 'Balık yemeli.', 'Koşmalı.'], 0),
  M('Doktora göre ne zaman iyi olur?', 'When will she be well?', ['İki güne', 'Bir aya', 'Hemen'], 0)])

L('a2-u08-l01', t('Komşularım', """
emre: Apartmanımızda ilginç insanlar var. Üst katta oturan Necla Hanım çok cömerttir, her hafta bize börek getirir. Karşı dairede yaşayan Selim Bey sessiz ve sabırlı biridir. Giriş kattaki çocuk ise çok meraklı. Kapıdan giren herkese 'Sen kimsin?' diye soruyor. Ben de her şeyi unutan komşuyum. Anahtarımı hep Selim Bey'e bırakıyorum.
"""), q=[
  M('Börek getiren kim?', 'Who brings börek?', ['Necla Hanım', 'Selim Bey', 'Çocuk'], 0),
  M('Selim Bey nasıl biri?', 'What is Selim Bey like?', ['Gürültücü', 'Sessiz ve sabırlı', 'Meraklı'], 1),
  M('Meraklı olan kim?', 'Who is curious?', ['Necla Hanım', 'Giriş kattaki çocuk', 'Emre'], 1),
  TF('Emre anahtarını Selim Bey\'e bırakıyor.', 'Emre leaves his key with Selim Bey.', True)])

L('a2-u08-l02', t('Fırıncı kadın', """
narrator: Gül Aksoy bin dokuz yüz seksen beşte Sivas'ta doğdu. Üniversitede muhasebe okudu ve sekiz yıl bir şirkette çalıştı. Ama ekmek yapmayı hep çok seven biriydi. Otuz beş yaşında işinden ayrıldı ve küçük bir fırın açtı. İlk ay çok az müşteri geldi. Vazgeçmedi. Bugün fırınında altı kişi çalışıyor.
"""), q=[
  M('Gül Hanım nerede doğdu?', 'Where was Gül born?', ["Sivas'ta", "Bursa'da", "Adana'da"], 0),
  M('Üniversitede ne okudu?', 'What did she study?', ['Aşçılık', 'Muhasebe', 'Hukuk'], 1),
  M('Fırınında kaç kişi çalışıyor?', 'How many people work at her bakery?', ['Üç', 'Altı', 'On'], 1),
  TF('İlk ay çok müşteri geldi.', 'Lots of customers came in the first month.', False)])

L('a2-u08-l03', t('Bir günlüğüne yerinde olsam', """
sofia: Geçen hafta elimde iki ağır torbayla merdiven çıktım ve alt komşumu düşündüm. O yetmiş sekiz yaşında ve her gün bu merdivenleri çıkıyor. Ona yardım edebilirim dedim. Şimdi salı günleri onun alışverişini yapıyorum. O da bana Türkçe hikâyeler anlatıyor. Bence insan önce dinlemeli, sonra yardım etmeli.
"""), q=[
  M('Komşu kaç yaşında?', 'How old is the neighbour?', ['Altmış sekiz', 'Yetmiş sekiz', 'Seksen sekiz'], 1),
  M('Sofia hangi gün alışveriş yapıyor?', 'Which day does Sofia shop?', ['Salı', 'Perşembe', 'Cumartesi'], 0),
  M('Komşu Sofia\'ya ne veriyor?', 'What does the neighbour give Sofia?', ['Para', 'Türkçe hikâyeler', 'Yemek'], 1),
  TF('Sofia\'ya göre önce dinlemek gerekir.', 'Sofia thinks you should listen first.', True)])
