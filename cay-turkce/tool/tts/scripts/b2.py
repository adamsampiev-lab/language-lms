from dsl import *

U('b2', 1, 'İş hayatı', 'Working life')
U('b2', 2, 'Birbirimiz için', 'For one another')
U('b2', 3, 'Kuşaklar', 'Generations')
U('b2', 4, 'Sofrada', 'At the table')
U('b2', 5, 'Nasıl yaşamalı?', 'How should we live?')
U('b2', 6, 'Gök, toprak, ekran', 'Sky, earth and screen')
U('b2', 7, 'Öğrenmenin yolları', 'Ways of learning')
U('b2', 8, 'Ustalar ve misafirler', 'Makers and guests')

L('b2-u01-l01', t('Planlar ve gerçekler', """
zeynep: Üniversiteyi bitirince mimar olacaktım. Hatta ofisimin adını bile bulmuştum. Ama son sınıfta bir sahne tasarımı yarışmasına katıldım. O güne kadar tiyatroya pek gitmezdim. Kazanamadım, ama jürideki bir yönetmen beni aradı. Üç haftalığına yardım edecektim; on iki yıl oldu. Mimar olsaydım belki daha çok kazanırdım. Yine de her perde açılışında doğru yerde olduğumu hissediyorum.
"""), q=[
  M('Zeynep ne olacaktı?', 'What was Zeynep going to be?', ['Mimar', 'Oyuncu', 'Yönetmen'], 0),
  M('Onu kim aradı?', 'Who phoned her?', ['Jürideki bir yönetmen', 'Eski öğretmeni', 'Bir mimar'], 0),
  TF('Yarışmayı kazandı.', 'She won the competition.', False),
  M('Şimdi nasıl hissediyor?', 'How does she feel now?', ['Pişman', 'Doğru yerde', 'Yorgun ve mutsuz'], 1)])

L('b2-u01-l02', t('Fırından çıkan dersler', """
narrator: Kırk yıllık fırıncı Hasan Usta'ya gençler için öğüdünü sorduk.
emre: Hamur kabarıncaya kadar bekleyeceksin, acele edersen ekmek taş gibi olur. İş de böyle. Bir şeyi öğrenene kadar sormaktan utanma. Müşteriye yalan söyleme; bayat ekmeğe taze deme. Son olarak, durmaksızın çalışma. Ben yıllarca tatil yapmadım, pişman olduğum tek şey budur.
"""), q=[
  M('Hasan Usta kaç yıldır fırıncı?', 'How long has he been a baker?', ['On', 'Kırk', 'Altmış'], 1),
  M('Acele edersen ne olur?', 'What happens if you rush?', ['Ekmek taş gibi olur.', 'Fırın bozulur.', 'Müşteri gelmez.'], 0),
  TF('Sormaktan utanmamak gerektiğini söylüyor.', 'He says not to be ashamed to ask.', True),
  M('Neye pişman?', 'What does he regret?', ['Tatil yapmamasına', 'Fırın açmasına', 'Çok sormasına'], 0)], title={'tr': 'Ustalardan öğütler', 'en': 'Advice from old hands'})

L('b2-u01-l03', t('Değişim bilgilendirme toplantısı', """
narrator: Arkadaşlar, gelecek yılın değişim programı için başvurular on beş Mart'a kadar açık. İstenen belgeler şunlar: not dökümü, niyet mektubu ve bir öğretim üyesinden referans. Dil sınavından geçer not almayan aday görüşmeye çağrılmayacak. Burs, kira masrafının yaklaşık yarısını karşılıyor. Gideceğiniz üniversitede okunası çok ders, gezilesi çok yer var, ama ders seçiminizi gitmeden onaylatmayı unutmayın.
"""), q=[
  M('Son başvuru tarihi ne?', 'What is the deadline?', ['On beş Mart', 'Bir Nisan', 'On beş Mayıs'], 0),
  M('Aşağıdakilerden hangisi istenmiyor?', 'Which is not required?', ['Niyet mektubu', 'Referans', 'Sağlık raporu'], 2),
  TF('Burs kiranın tamamını karşılıyor.', 'The grant covers the whole rent.', False),
  M('Gitmeden önce neyi onaylatmalı?', 'What must be approved before leaving?', ['Ders seçimini', 'Uçak biletini', 'Ev sözleşmesini'], 0)], title={'tr': 'Bir yıl yurt dışında', 'en': 'A year abroad'})

L('b2-u02-l01', t('Bir düğün, iki aile', """
sofia: Hafta sonu ilk kez bir Türk düğününe gittim. Salona girdiğim zaman davul çalıyordu. Gelinle damat dans ederken herkes onların etrafında dönüyordu. Takı töreni sırasında insanlar sıraya girip altın taktılar. Ben ne yapacağımı bilemedim. Yanımdaki teyze elime küçük bir zarf tutuşturdu. İspanya'da evlendiğim zaman ben de davul isteyeceğim.
"""), q=[
  M('Sofia salona girdiğinde ne oluyordu?', 'What was happening when she entered?', ['Davul çalıyordu.', 'Yemek dağıtılıyordu.', 'Fotoğraf çekiliyordu.'], 0),
  M('Takı töreninde insanlar ne yaptı?', 'What did people do at the gift ceremony?', ['Altın taktılar.', 'Şiir okudular.', 'Pasta kestiler.'], 0),
  M('Sofia\'ya kim yardım etti?', 'Who helped Sofia?', ['Yanındaki teyze', 'Gelin', 'Garson'], 0),
  TF('Sofia kendi düğününde davul istemiyor.', "Sofia doesn't want a drum at her wedding.", False)])

L('b2-u02-l02', t('Yıllar süren dostluk', """
irem: Babaannemin Eleni adında bir arkadaşı varmış. İkisi aynı avluda büyümüşler. Eleni yirmi yaşında Atina'ya taşınmış. Her ay mektup yazarlarmış. Babaannem anlatırdı: Eleni bir gün mutlaka dönecekmiş. Elli yıl sonra gerçekten dönmüş. Kapıyı açtığı zaman babaannem onu sesinden tanımış. O akşam sabaha kadar gülmüşler. İyi dost eskimezmiş.
"""), q=[
  M('Eleni nereye taşınmış?', 'Where did Eleni move?', ['Atina', 'İzmir', 'Roma'], 0),
  M('Nasıl haberleşirlermiş?', 'How did they keep in touch?', ['Mektupla', 'Telefonla', 'Haber almadan'], 0),
  M('Babaanne onu nasıl tanımış?', 'How did the grandmother recognise her?', ['Sesinden', 'Gözlerinden', 'Fotoğraftan'], 0),
  TF('Eleni hiç dönmemiş.', 'Eleni never came back.', False)])

L('b2-u02-l03', t('Elektrikler kesilince', """
murat: Dün gece bütün sokak karanlıkta kaldı. Üst kattaki Necla Hanım mum getirdi, giriştekiler pişmiş kestane. Merdivende oturduk. Yaşlılar anlattı: eskiden komşular birbirinden tuz, soğan, hatta sandalye istermiş; kapılar kilitlenmezmiş. Unutulmuş hikâyeler ortaya çıktı. Elektrik geldiği zaman kimse evine dönmek istemedi.
"""), q=[
  M('Dün gece ne oldu?', 'What happened last night?', ['Elektrik kesildi.', 'Su kesildi.', 'Yangın çıktı.'], 0),
  M('Necla Hanım ne getirdi?', 'What did Necla bring?', ['Mum', 'Çay', 'Fener'], 0),
  TF('Eskiden kapılar kilitlenmezmiş.', 'Doors used not to be locked.', True),
  M('Elektrik gelince ne oldu?', 'What happened when power returned?', ['Kimse dönmek istemedi.', 'Herkes hemen uyudu.', 'Kavga çıktı.'], 0)])

L('b2-u03-l01', t('Adı ne olsun?', """
burak: Ablam bebek bekliyor. Evde herkes başka bir isim söylüyor. Annem dedemin adının verilmesi gerektiğini söylüyor. Eniştem kısa ve modern bir isim istediğini söyledi. Ablam ise bebeğin yüzünü görmeden karar vermeyeceğini açıkladı. Ben 'Deniz' dedim, çünkü kıza da erkeğe de olur. Kimse cevap vermedi, ama ablamın listeye yazdığını gördüm.
"""), q=[
  M('Anne ne istiyor?', 'What does the mother want?', ['Dedenin adını', 'Modern bir isim', 'Deniz adını'], 0),
  M('Abla ne zaman karar verecek?', 'When will the sister decide?', ['Bebeğin yüzünü görünce', 'Yarın', 'Hiçbir zaman'], 0),
  M('Konuşan kişi hangi ismi önerdi?', 'Which name did the speaker suggest?', ['Deniz', 'Umut', 'Ege'], 0),
  TF('Abla ismi listeye yazdı.', 'The sister added it to the list.', True)], title={'tr': 'Bebeğe isim arıyoruz', 'en': 'Looking for a baby name'})

L('b2-u03-l02', t('Gençler ne istiyor?', """
narrator: Üniversite öğrencilerine en çok neyin sıkıntı verdiğini sorduk.
tom: Ailem sürekli mezun olunca ne yapacağımı soruyor. Bilmiyorum.
irem: Ev sahibi kirayı artırıp artırmayacağını bile söylemiyor. Geleceğimi planlayamıyorum.
burak: Annem arayıp yemek yiyip yemediğimi soruyor. Bundan şikâyetçi değilim, ama derste telefonum çalmasın istiyorum.
"""), q=[
  M('Tom\'un ailesi ne soruyor?', "What does Tom's family ask?", ['Mezun olunca ne yapacağını', 'Ne zaman evleneceğini', 'Nerede yaşadığını'], 0),
  M('İrem\'nin derdi ne?', "What is İrem's worry?", ['Kira', 'Sınavlar', 'Yalnızlık'], 0),
  M('Burak\'ın annesi ne soruyor?', "What does Burak's mother ask?", ['Yemek yiyip yemediğini', 'Para isteyip istemediğini', 'Ders çalışıp çalışmadığını'], 0),
  TF('Burak annesinden çok şikâyetçi.', 'Burak complains a lot about his mother.', False)])

L('b2-u03-l03', t('Dedemin sandalyesi', """
zeynep: Dedem seksen altı yaşında. Geçen kış artık yalnız yaşayamayacağını anladık. Bizimle oturmasını istedik, kabul etmedi. Sonunda bir sandalyeyle geldi: kendi sandalyesiyle. Ondan başka bir şey getirmedi. Şimdi oğlum ona ne istediğini sorunca 'Sofrada yerim olsun, yeter' diyor. Akşamları herkesin telefonu bırakmasını rica etti. İlk hafta zordu, şimdi en güzel saatimiz o.
"""), q=[
  M('Dede kaç yaşında?', 'How old is the grandfather?', ['Yetmiş altı', 'Seksen altı', 'Doksan altı'], 1),
  M('Yanında ne getirdi?', 'What did he bring?', ['Sandalyesini', 'Radyosunu', 'Yatağını'], 0),
  M('Ne rica etti?', 'What did he ask for?', ['Telefonların bırakılmasını', 'Televizyonun açılmasını', 'Erken yatılmasını'], 0),
  TF('Başta hemen kabul etti.', 'He agreed at once.', False)], title={'tr': 'Dedelerin sofrası', 'en': "Grandfather's place at the table"})

L('b2-u04-l01', t('Diyetisyende', """
tom: İnternette okudum, iki hafta boyunca sadece lahana çorbası içersem on kilo verirmişim.
zeynep: Böyle listelere güvenmeyin. Aç kaldığınız sürece vücudunuz enerjiyi saklar.
tom: Ne yapmalıyım?
zeynep: Üç öğün yiyin. Gün boyunca su için. Sofraya sebze koyun. Haftada dört gün, yarım saat yürüyün. Yavaş yediğiniz sürece daha az yersiniz.
tom: Peki baklava?
zeynep: Haftada bir dilim. Keyfini çıkararak.
"""), q=[
  M('Tom ne okumuş?', 'What had Tom read?', ['Lahana çorbasıyla kilo verildiğini', 'Koşunun zararlı olduğunu', 'Suyun kilo aldırdığını'], 0),
  M('Diyetisyen kaç öğün öneriyor?', 'How many meals does she advise?', ['Bir', 'Üç', 'Altı'], 1),
  M('Haftada kaç gün yürümeli?', 'How many days should he walk?', ['İki', 'Dört', 'Yedi'], 1),
  TF('Baklava tamamen yasak.', 'Baklava is completely forbidden.', False)])

L('b2-u04-l02', t('Misafirler yolda', """
elif: Telefon çalar çalmaz anladım: teyzemler yoldaymış, altı kişi. Evde yalnız yoğurt ve un vardı. Markete koşacağım sırada komşum kapıyı çaldı. Durumu duyunca kıymasını getirdi. Birlikte mantı açtık. Son mantıyı kapatır kapatmaz zil çaldı. Teyzem tabağına bakıp 'Bu kadar küçük mantıyı ancak ben yaparım sanıyordum' dedi.
"""), q=[
  M('Kaç misafir geliyordu?', 'How many guests were coming?', ['Üç', 'Altı', 'On'], 1),
  M('Komşu ne getirdi?', 'What did the neighbour bring?', ['Kıyma', 'Yoğurt', 'Ekmek'], 0),
  M('Ne pişirdiler?', 'What did they make?', ['Mantı', 'Pilav', 'Börek'], 0),
  TF('Zil mantılar bitmeden çaldı.', 'The bell rang before they had finished.', False)])

L('b2-u04-l03', t('Bir lokanta, tek tencere', """
narrator: Moda'da küçük bir lokantada menü yok. Aşçı Sevim Hanım sabah pazarda ne bulursa onu pişiriyor. Mevsim değiştikçe tencerenin rengi de değişiyor: kışın mercimek, yazın taze fasulye. Sevim Hanım'a göre yemek paylaşıldıkça güzelleşiyor. Parası olmayan öğrenciler için duvarda bir defter duruyor. Ödeyebildikçe öderler, diyor. Deftere yazılan borcun çoğu geri gelmiş.
"""), q=[
  M('Lokantada ne yok?', "What doesn't the restaurant have?", ['Menü', 'Masa', 'Aşçı'], 0),
  M('Yazın ne pişiyor?', 'What is cooked in summer?', ['Taze fasulye', 'Mercimek', 'Balık'], 0),
  M('Defter kimler için?', 'Who is the notebook for?', ['Parası olmayan öğrenciler', 'Turistler', 'Komşular'], 0),
  TF('Borçların çoğu ödenmemiş.', 'Most debts were never paid.', False)], title={'tr': 'Tencerede ne var?', 'en': "What's in the pot?"})

L('b2-u05-l01', t('Köye dönen mühendis', """
emre: Sekiz yıl İstanbul'da yazılım mühendisi olarak çalıştım. Her gün üç saatim yolda geçtiği için yorgundum. Dedemin bağı boş kaldığından köye dönmeye karar verdim. Kolay olmadı. İnternet yavaş olduğu için ilk ay işimi zor yaptım. Kışın yollar kapanabiliyor. Ama sabah horoz sesiyle uyanıyorum. Şehri özlemiyor değilim; yine de geri dönmeyi düşünmüyorum.
"""), q=[
  M('Kaç yıl İstanbul\'da çalıştı?', 'How long did he work in Istanbul?', ['Üç', 'Sekiz', 'On iki'], 1),
  M('Neden köye döndü?', 'Why did he return to the village?', ['Dedesinin bağı boş kaldığı için', 'İşten çıkarıldığı için', 'Evlendiği için'], 0),
  M('İlk ay ne sorun oldu?', 'What was the problem in the first month?', ['İnternet yavaştı.', 'Su yoktu.', 'Komşular gürültülüydü.'], 0),
  TF('Şehre dönmeyi planlıyor.', 'He plans to go back to the city.', False)])

L('b2-u05-l02', t('Vardiya ve ev', """
narrator: Hemşire Derya gece vardiyasında çalışıyor. Eşi Kerem iki yıldır evde çocuklara bakıyor. Kerem, yakında işe döneceği için kızını kreşe alıştırmaya çalışıyor. Derya'ya göre insanlar onlara hâlâ tuhaf sorular soruyor: 'Yemeği kim yapıyor?' Kerem gülüyor: 'Evde kim varsa o.' İkisi de zor olanın iş değil, herkese açıklama yapmak olduğunu söylüyor.
"""), q=[
  M('Derya ne iş yapıyor?', "What is Derya's job?", ['Hemşire', 'Öğretmen', 'Polis'], 0),
  M('Evde çocuklara kim bakıyor?', 'Who looks after the children?', ['Kerem', 'Derya', 'Anneanne'], 0),
  M('Kerem kızını neye alıştırıyor?', 'What is Kerem getting his daughter used to?', ['Kreşe', 'Okul servisine', 'Yeni eve'], 0),
  TF('Onlara göre en zor şey yemek yapmak.', 'For them cooking is the hardest thing.', False)])

L('b2-u05-l03', t('Yavaşlama dersi', """
murat: Geçen ay doktorum yavaşlamam gerektiğini söyledi. Güldüm, çay bahçesinde yavaşlanır mı? Kızım da her gün bir saat hiçbir şey yapmamam gerektiğini söyledi. Denedim. İlk gün on dakika dayanabildim. Şimdi öğleden sonra nar ağacının altında oturuyorum. Ağaçta üç çeşit kuş varmış, yirmi yılda fark etmemişim. Yaşamayı biraz da izlemek lazımmış.
"""), q=[
  M('Doktor ne söyledi?', 'What did the doctor say?', ['Yavaşlaması gerektiğini', 'Emekli olması gerektiğini', 'Çay içmemesi gerektiğini'], 0),
  M('İlk gün ne kadar dayandı?', 'How long did he last on the first day?', ['On dakika', 'Bir saat', 'Yarım gün'], 0),
  M('Nerede oturuyor?', 'Where does he sit?', ['Nar ağacının altında', 'Mutfakta', 'Sahilde'], 0),
  TF('Ağaçtaki kuşları yeni fark etti.', 'He has only just noticed the birds.', True)], title={'tr': 'Yavaş yaşamak', 'en': 'Living slowly'})

L('b2-u06-l01', t('Hava raporu ve diz', """
narrator: Yarın Marmara'da hava sabah açık olmasına rağmen öğleden sonra kapanacak. Kuvvetli lodos bekleniyor; bazı vapur seferleri iptal edilebilir. Sıcaklık yüksek olduğu hâlde rüzgâr yüzünden serin hissedilecek.
murat: Ben bunu dün akşamdan biliyordum. Dizlerim sızladı mı yağmur gelir.
"""), q=[
  M('Yarın sabah hava nasıl olacak?', 'What will tomorrow morning be like?', ['Açık', 'Karlı', 'Sisli'], 0),
  M('Ne iptal edilebilir?', 'What might be cancelled?', ['Vapur seferleri', 'Uçuşlar', 'Okullar'], 0),
  M('Hangi rüzgâr bekleniyor?', 'Which wind is expected?', ['Lodos', 'Poyraz', 'Meltem'], 0),
  TF('Murat Bey havayı dizlerinden anlıyor.', 'Murat Bey reads the weather from his knees.', True)])

L('b2-u06-l02', t('Televizyonsuz bir hafta', """
sofia: Bir hafta hiçbir dizi izlememeye karar verdik. Telefonlarımızı bile bir kutuya kaldırttım. İlk akşam herkes birbirine bakıp durdu. Üçüncü gün Burak bizi satrançla tanıştırdı. Beşinci gün eski radyoyu tamir ettirdik. Hafta bitince televizyon yine açıldı, ama artık yemekte kapalı. Ne kadar çok şey izletiliyormuş bize!
"""), q=[
  M('Telefonlar nereye kaldırıldı?', 'Where were the phones put?', ['Bir kutuya', 'Dolaba', 'Arabaya'], 0),
  M('Burak onları neyle tanıştırdı?', 'What did Burak introduce them to?', ['Satrançla', 'Tavlayla', 'Resimle'], 0),
  M('Neyi tamir ettirdiler?', 'What did they have repaired?', ['Radyoyu', 'Saati', 'Televizyonu'], 0),
  TF('Televizyon artık yemekte açık.', 'The TV is now on during meals.', False)])

L('b2-u06-l03', t('Balonlar kalkmayınca', """
tom: Kapadokya'ya balona binmek için gitmiştik. Sabah dörtte uyandık. Tam bineceğimiz sırada rüzgâr çıktı; uçacağımız hâlde yerde kaldık. Çok üzüldüm. Rehberimiz bizi vadiye yürüttü. Taşların nasıl oluştuğunu anlattı: yanardağ külü, sonra binlerce yıl yağmur. Bir mağara evde bize çay ikram edildi. Balona binemememe rağmen en güzel günümdü.
"""), q=[
  M('Neden gitmişlerdi?', 'Why had they gone?', ['Balona binmek için', 'Kayak yapmak için', 'Düğün için'], 0),
  M('Neden uçamadılar?', "Why couldn't they fly?", ['Rüzgâr çıktı.', 'Geç kaldılar.', 'Bilet yoktu.'], 0),
  M('Rehbere göre taşlar neyden oluştu?', 'What are the rocks made from?', ['Yanardağ külünden', 'Kumdan', 'Mermerden'], 0),
  TF('Tom o günü çok kötü hatırlıyor.', 'Tom remembers the day as very bad.', False)], title={'tr': 'Kapadokya gezisi', 'en': 'A trip to Cappadocia'})

L('b2-u07-l01', t('Nasıl öğreniyorsun?', """
narrator: Üç öğrenci kelime ezberleme yöntemini anlatıyor.
sofia: Ben listeyi okumak yerine resim çizerim. Görmeden aklımda kalmaz.
burak: Ben yazmaktansa yüksek sesle söylerim. Hatta şarkı yaparım.
tom: Masada oturacağıma evde dolaşırım. Her eşyaya Türkçe adını yapıştırdım. Buzdolabını her açtığımda tekrar ediyorum.
"""), q=[
  M('Sofia ne yapar?', 'What does Sofia do?', ['Resim çizer.', 'Liste okur.', 'Film izler.'], 0),
  M('Burak ne yapar?', 'What does Burak do?', ['Yüksek sesle söyler.', 'Sessizce yazar.', 'Uyumadan önce okur.'], 0),
  M('Tom eşyalara ne yapıştırdı?', 'What did Tom stick on things?', ['Türkçe adlarını', 'Resimler', 'Fiyatlar'], 0),
  TF('Tom masada oturarak çalışmayı seviyor.', 'Tom likes studying at a desk.', False)], title={'tr': 'Senin yolun hangisi?', 'en': 'Which way is yours?'})

L('b2-u07-l02', t('Sınav salonu kuralları', """
narrator: Sevgili adaylar, sınav saat onda başlayacaktır. Kimliğiniz yanınızda olmadığı takdirde salona alınmayacaksınız. Telefonlar kapıdaki görevliye teslim edilmelidir. Telefonunuzun çalması durumunda sınavınız geçersiz sayılır. İlk otuz dakika dışarı çıkmak yasaktır. Rahatsızlanmanız hâlinde elinizi kaldırın. Hepinize başarılar.
"""), q=[
  M('Sınav kaçta başlayacak?', 'When does the exam start?', ['Dokuzda', 'Onda', 'On birde'], 1),
  M('Kimliği olmayan ne olur?', 'What happens without ID?', ['Salona alınmaz.', 'Geç girer.', 'Ceza öder.'], 0),
  TF('Telefon çalarsa sınav geçersiz sayılır.', 'A ringing phone voids the exam.', True),
  M('Rahatsızlanan ne yapmalı?', 'What should someone who feels ill do?', ['Elini kaldırmalı.', 'Dışarı çıkmalı.', 'Telefon etmeli.'], 0)], title={'tr': 'Sınava bir hafta', 'en': 'A week before the exam'})

L('b2-u07-l03', t('Kırk yaşında diploma', """
irem: Hatice teyze ortaokulu yarıda bırakmış. Otuz sekiz yaşında yeniden kaydolmuş. Akşam evde oturacağı yerde kursa gitmiş. Çocuklarına yardım edeceğine onlardan yardım istemiş: oğlu matematik anlatmış, kızı İngilizce sormuş. Geçen haziran üniversiteyi bitirdi. Sırrını sorunca 'Her gün yirmi dakika, ama her gün' diyor.
"""), q=[
  M('Kaç yaşında yeniden kaydolmuş?', 'At what age did she enrol again?', ['Yirmi sekiz', 'Otuz sekiz', 'Kırk sekiz'], 1),
  M('Matematiği kim anlatmış?', 'Who taught her maths?', ['Oğlu', 'Kızı', 'Eşi'], 0),
  M('Sırrı ne?', 'What is her secret?', ['Her gün yirmi dakika', 'Gece boyunca çalışmak', 'Özel ders'], 0),
  TF('Üniversiteyi henüz bitirmedi.', 'She has not finished university yet.', False)])

L('b2-u08-l01', t('Kahve nasıl yapılır?', """
murat: Misafir gelince hemen bir kahve yapıvereyim dersin, ama kahve aceleyi sevmez. Cezveye soğuk su koy. Bir fincana iki kaşık kahve. Şekerini baştan sor. Kısık ateşte bekle; karıştırıp durma. Köpük yükselince al, fincanlara paylaştır, sonra bir kez daha kaynat. Yanına bir bardak su koymayı unutma. Bir de lokum oldu mu tamam.
"""), q=[
  M('Cezveye nasıl su konur?', 'What water goes in the pot?', ['Soğuk', 'Sıcak', 'Kaynar'], 0),
  M('Şeker ne zaman sorulur?', 'When do you ask about sugar?', ['Baştan', 'İçerken', 'Sonunda'], 0),
  TF('Kahveyi sürekli karıştırmak gerekir.', 'You must keep stirring.', False),
  M('Yanına ne konur?', 'What is served with it?', ['Su', 'Süt', 'Ayran'], 0)])

L('b2-u08-l02', t('Bakır ustasının atölyesi', """
sofia: Dar bir sokakta bakır ustası Halil'in atölyesine girdim. Çekiç sesini duyunca kapıda kalakaldım. Usta elli yıldır çay tepsileri yapıyor. Bir ara elimi sıcak bakıra değdireyazdım. 'Dikkat!' dedi. Bir tepsi üç günde bitiyormuş. Çırağı yokmuş; torunu hafta sonları gelip öğreniyormuş. Giderken bana küçük bir kaşık hediye etti.
"""), q=[
  M('Usta elli yıldır ne yapıyor?', 'What has the master made for fifty years?', ['Çay tepsisi', 'Halı', 'Çömlek'], 0),
  M('Bir tepsi kaç günde bitiyor?', 'How many days per tray?', ['Bir', 'Üç', 'On'], 1),
  M('Hafta sonu kim öğreniyor?', 'Who learns at weekends?', ['Torunu', 'Komşusu', 'Oğlu'], 0),
  TF('Usta Sofia\'ya bir kaşık verdi.', 'He gave Sofia a spoon.', True)], title={'tr': 'Bakır ustası', 'en': 'The coppersmith'})

L('b2-u08-l03', t('Üç kısa gülüş', """
narrator: Büyüklerimiz öteden beri zor günde gülmeyi öğütlegelmiştir. İşte mahalleden bir örnek.
emre: Geçen gün merdivenden yuvarlandım. Komşum koştu, 'Bir şey oldu mu?' dedi. 'Olmadı, ineyazdım sadece, biraz hızlı indim' dedim. O da 'İyi, yukarıda unuttuğun şapkayı da öyle al' dedi. O günden beri asansör kullanıyorum.
"""), q=[
  M('Emre nereden yuvarlandı?', 'What did Emre fall down?', ['Merdivenden', 'Ağaçtan', 'Damdan'], 0),
  M('Komşu ne sordu?', 'What did the neighbour ask?', ["'Bir şey oldu mu?'", "'Saat kaç?'", "'Nereye?'"], 0),
  M('Emre şimdi ne kullanıyor?', 'What does Emre use now?', ['Asansör', 'Baston', 'Kask'], 0),
  TF('Büyükler zor günde gülmeyi öğütlemiş.', 'Elders advise laughing in hard times.', True)], title={'tr': 'Gülmenin tadı', 'en': 'The taste of laughter'})
