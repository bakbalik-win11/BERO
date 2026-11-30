# MOD5-GRV001 — BERO Enerji Ölçer mimarisi V1.0

- **Tarih:** 2026-11-30
- **Durum:** TASARIM KARARI — donanım doğrulaması ve uygulama başlamadı
- **Modül:** MODÜL 5 — Ana Pano
- **Ürün hedefi:** ESP32-P4 tabanlı bağımsız BERO Enerji Ölçer; PREBERO geliştirmesinde Wi-Fi/Home Assistant, saha mimarisinde RS485.
- **Kapsam kararı:** İlk firmware/ölçüm çekirdeği geliştirme sırası Vrms ile başlar; iki ZMPT101B karşılaştırması ve PF hesabı bu ilk aşamanın dışındadır. FNIRSI ile dalga gözlemi ise ayrı, donanım teşhis ve osiloskop öğrenme deney kolu olarak [deney planında](DENEY-PLANI-OSILOSKOP-V1.0.md) tanımlanmıştır.

## 1. Sistem hedefi

BERO Enerji Ölçer, evin ana hattındaki elektriksel büyüklükleri kendi ölçüm zinciriyle okuyup yerel olarak işleyen ve Home Assistant'a aktarabilen bağımsız bir cihaz olacaktır. PZEM-004T geliştirme sırasında karşılaştırma referansıdır; BERO ölçüm zincirinin zorunlu parçası değildir ve mutlak doğruluk standardı olarak kabul edilmez.

İlk hedef, ölçüm zincirini katmanlarına ayırmak ve gerilim kanalından başlayarak güvenilir, izlenebilir Vrms verisi üretmektir. Sistem daha sonra akım, aktif güç ve enerji ölçümüne genişletilebilir. PF hesabı bu mimari sürümün kapsamı dışındadır.

## 2. Donanım mimarisi

### 2.1 Gerilim algılama — birincil yol

**EL-KOM RN130024, 0–12 VAC, 2 VA PCB tipi trafo**, şebeke gerilimini galvanik olarak ayrılmış düşük gerilimli ikincil tarafa aktarmak için birincil adaydır.

Akış:

`Şebeke L/N → RN130024 primer → izole sekonder → analog ölçekleme/koruma/bias → ADC gerilim kanalı`

Önemli doğrulama kapıları:
- Tam ürün etiketi, üretici veri sayfası, VA değeri, primer/sekonder pinleri ve izolasyon sınıfı fiziksel ürün üzerinden doğrulanacak. Kullanıcının paylaştığı fiziksel etiket fotoğrafında model RN130024, 2 VA ve 0–12 VAC olarak okunmuştur. Bu fiziksel etiket, önceki 20 VA ürün başlığı bilgisinin yerine geçer. Primer/sekonder pinleri ve bağlantı yönü yine fiziksel olarak doğrulanacaktır.
- Sekonder boşta ve yük altı gerilimi ölçülmeden direnç bölücü oranı kesinleştirilmeyecek.
- Sekonder sinyalin ADC giriş aralığına taşınması için direnç bölücü, bias, koruma ve gerekirse filtreleme ayrı tasarlanacak. Girişin mutlak ve ortak-mod sınırları aşılmayacak.
- PZEM ile karşılaştırma, birden fazla kararlı çalışma noktasında gerilim ölçeği katsayısını değerlendirmek için kullanılabilir. Bu, izlenebilir kalibrasyon veya faz doğruluğu kanıtı değildir.
- Trafo oranı, regülasyonu, frekans davranışı ve faz kayması henüz ölçülmüş kabul edilmeyecek.

### 2.2 ZMPT101B'nin mimarideki yeri

ZMPT101B mevcut MOD2-GRV002 deneyinin parçası olarak korunur. MOD5'in ilk gerilim yolunda RN130024 birincil adaydır; ZMPT101B başlangıçta ikinci bir eşzamanlı kanal veya çift P4 karşılaştırma düzeneği olarak kullanılmayacaktır.

ZMPT101B ileride alternatif/karşılaştırmalı gerilim algılama seçeneği olarak yeniden değerlendirilebilir. Bu karar, ilk RN130024 gerilim zinciri kurulup temel Vrms davranışı görüldükten sonra ayrı bir görev kararıyla alınır. MOD2-GRV002'nin mevcut kodu, verisi ve açık işleri değiştirilmez.

### 2.3 Akım algılama

**SCT013-030 (30 A / 1 V)** akım algılama adayıdır. Bu model dahili burden içerir; harici burden direnci eklenmez. Akış:

`Hat iletkeni → SCT013 → analog giriş koruma/ölçekleme/bias → ADC akım kanalı`

Akım kanalı, gerilim kanalından bağımsız bir donanım yolu olarak tasarlanır. İlk uygulama adımında gerilim kanalı doğrulanmadan akım kanalının kalibrasyonuna geçilmez. Düşük akım bölgesindeki çözünürlük ve gürültü sınırları ayrıca test edilir.

### 2.4 ADC ve örnekleme

ESP32-P4 işlemci ve haberleşme/görüntüleme ana birimidir; ölçüm ADC'sinin uygunluğu ayrıca seçilecektir. P4 üzerinde ADC bulunduğu varsayımıyla hassas ölçüm tasarımı yapılmaz.

- İlk gerilim RMS denemesi için ADC çözünürlüğü, giriş aralığı, gürültü, örnekleme hızı ve referans kararlılığı belgelenir.
- İleride gerilim-akım örneklerinden aktif güç üretilecekse iki kanalın zaman eşleşmesi gerekir. Bu nedenle nihai ADC seçimi yalnız bit çözünürlüğüne göre değil, kanal eşzamanlılığı ve örnekleme zamanlamasına göre yapılır.
- ADS1115'in çoklayıcılı kanal yapısı eşzamanlı iki kanal örneklemesi değildir. Bu nedenle nihai güç ölçümü için uygunluğu kanıtlanmadan varsayılmayacak; gerekirse eşzamanlı örneklemeli harici ADC değerlendirilecektir.
- Bu mimari sürümde PF hesabı, faz düzeltme fonksiyonu veya PF kalibrasyon eğrisi bulunmaz.

## 3. Analog ön uç katmanları

Her sensör çıkışı ADC'ye doğrudan bağlanmaz. Her kanal için aşağıdaki işlevler ayrı tasarım kalemleridir:

1. Giriş koruması ve aşırı gerilim sınırlandırma.
2. ADC giriş aralığına uygun genlik ölçekleme.
3. ADC tek beslemeli ise uygun DC bias/orta nokta oluşturma.
4. ADC girişine uygun kaynak empedansı.
5. Yalnız ölçüm bant genişliği ve faz etkisi değerlendirildikten sonra gerekçelendirilen analog filtre.
6. Kanal referansı, analog toprak ve besleme gürültüsü düzeni.

Direnç ve kondansatör değerleri RN130024'ün gerçek sekonder gerilimi, seçilen ADC ve ölçüm aralığı doğrulanmadan sabitlenmeyecektir. Filtre elemanları ölçüm genliğini veya ilerideki zaman ilişkisini bilinçsizce değiştirecek şekilde seçilmeyecektir.

## 4. İşlemci ve yazılım katmanları

ESP32-P4 firmware'i aşağıdaki bağımsız katmanlara ayrılır:

1. **Board / HAL:** Kart modeli, pin eşlemesi, güç ve çevrebirim başlatma.
2. **Acquisition:** ADC yapılandırması, örnek alma, örnek sayısı ve zaman bilgisi.
3. **Signal conditioning:** Bias kaldırma, ölçek dönüşümü ve gerekçelendirilmiş filtreleme.
4. **Measurement:** İlk sürümde Vrms; devamında Irms, aktif güç ve enerji gibi bağımsız ölçüm fonksiyonları.
5. **Quality / diagnostics:** Örnek sayısı, pencere süresi, min/max, ortalama, tepe-tepe, offset, geçersiz/kararsız durum işaretleri.
6. **Transport abstraction:** Ölçüm verisini Wi-Fi/HA veya RS485/Modbus gibi taşıyıcılara bağımsız sunma.
7. **Application / UI:** İlk aşamada ekran zorunlu değil; 7 inç ekran daha sonraki yerel gösterim katmanıdır.

Ölçüm hesapları haberleşme veya ekran görevlerine bağımlı olmayacaktır. Ekran yenileme, Wi-Fi trafiği veya RS485 sorguları örnekleme zamanlamasını bozmamalıdır.

## 5. Haberleşme ve görüntüleme

### PREBERO geliştirme
- İlk hedef ekransız ESP32-P4 kartıdır.
- Wi-Fi üzerinden Home Assistant'a ölçüm ve teşhis verileri gönderilir.
- Amaç geliştirme sırasında ölçümün zaman içindeki kararlılığını ve veri kalitesini gözlemlemektir.

### BERO saha
- Saha haberleşmesi için ana tercih RS485'tir.
- Uygulama protokolü ve fiziksel katman ayrıntıları ayrı görevde belirlenir.
- Wi-Fi/HA geliştirme bağlantısı saha haberleşme kararını değiştirmez.

### Yerel ekran
- Waveshare ESP32-P4-WIFI6-Touch-LCD-7B, 7 inç 1024×600 dokunmatik ekranlı kart ileriki arayüz aşaması için ayrılmıştır.
- Ekran arayüzü ölçüm çekirdeğinden bağımsız olacaktır. İlk doğrulama ekransız kartta yapılır.

## 6. Referans ve karşılaştırma yaklaşımı

- PZEM-004T: gerilim/akım/güç sonuçlarını karşılaştırmak için referans cihaz; mutlak doğru veya BERO'nun zorunlu bileşeni değildir.
- FNIRSI 2D15P ve uygun multimetreler: düşük gerilimli sekonder ve analog ön uç kontrollerinde kullanılır.
- Karşılaştırmalar aynı kararlı yük koşulunda, cihazların ölçüm aralığı ve bant genişliği dikkate alınarak yapılır.
- FNIRSI 2D15P ile kontrollü osiloskop öğrenme ve iki kanallı gerilim/akım dalga gözlemi, ayrı deney planı olarak tanımlanmıştır: [DENEY-PLANI-OSILOSKOP-V1.0.md](DENEY-PLANI-OSILOSKOP-V1.0.md). Bu deney firmware ölçüm çekirdeğinden ayrıdır.
- Şebeke tarafında ölçüm ve osiloskop bağlantısı, izolasyon ve cihaz giriş sınırları doğrulanmadan yapılmaz. FNIRSI'nin bataryalı olması tek başına prob girişinin galvanik izole olduğunu kanıtlamaz.

## 7. Geliştirme sırası ve geçiş kapıları

| Aşama | İş | Çıkış / geçiş şartı |
|---|---|---|
| 0 — Envanter ve kod | Ekransız P4 modeli, mevcut Codex kaynak kodu, RN trafo etiketi/pinleri ve ADC kartı doğrulanır | Gerçek kart ve donanım listesi; kod veri akış haritası |
| 1 — RN gerilim yolu | RN sekonderi, güvenli analog ön uç ve ADC bağlantısı tasarlanır | Güvenli düşük gerilim ölçüm düzeni; hesaplanmış giriş sınırları |
| 2 — Vrms çekirdeği | Ham örneklerden Vrms ve teşhis istatistikleri üretilir | Tekrarlanabilir ölçüm pencereleri ve gerçek log |
| 3 — HA gözlemi | Vrms ve kalite verileri Wi-Fi ile HA'ya aktarılır | HA'da izlenebilir veri; zaman damgalı log |
| 4 — SCT akım yolu | SCT013 analog ön ucu ve Irms ölçümü eklenir | Akım kanalı için ayrı doğrulama raporu |
| 5 — Güç/enerji | Zaman eşlemeli V/I edinimi ve aktif güç/enerji hesapları değerlendirilir | ADC zamanlama yeterliliği ve karşılaştırmalı test kanıtı |
| 6 — Saha haberleşmesi | RS485 taşıma katmanı eklenir | Modbus/RS485 test kaydı |
| 7 — Yerel ekran | 7 inç dokunmatik arayüz eklenir | Ölçüm zamanlamasını etkilemediği doğrulanmış UI |

PF hesabı bu yol haritasına dahil edilmemiştir. Daha sonra ihtiyaç ve donanım yeterliliği görülürse ayrı karar/görev olarak ele alınır.

## 8. İlk çalışma için gerekli girdiler

İlk uygulama başlamadan şu bilgiler doğrulanmalıdır:

- RN130024 trafonun fiziksel etiketi ve gerçek ürün veri sayfası; primer/sekonder pin eşlemesi ve VA değeri.
- Ekransız ESP32-P4 kartının tam model/revizyonu.
- Kullanılacak ADC'nin tam modeli ve bağlantı kartı.
- Codex'in oluşturduğu mevcut P4 proje kaynakları.
- RN sekonderi için güvenli test düzeneği ve uygun ölçüm cihazı aralıkları.

Bu bilgiler olmadan pin numarası, direnç/kondansatör değeri, ADC modeli veya kalibrasyon katsayısı uydurulmaz.

## 9. Kapsam dışında

- Osiloskop ekranından doğrudan ve doğrulanmış True PF sonucu çıkarma; bu deneyin kapsamı dalga gözlemi ve teşhistir.
- İki ZMPT101B modülüyle iki kanal/iki kart eşzamanlı karşılaştırması.
- PF, cosφ, faz düzeltmesi veya PF kalibrasyonu.
- Kanıtlanmamış trafo oranı, ADC performansı veya ölçüm doğruluğu iddiası.
- 7 inç ekran firmware'i ve saha RS485 uygulaması (kendi aşamalarına kadar).

## 10. Osiloskop deneyinin yeri

Osiloskop çalışması MOD5-GRV001 içinde ölçüm zincirini tanıma/teşhis alt çalışmasıdır. Önce CH1'de trafo sekonderi, sonra CH2'de SCT013, son olarak iki kanal birlikte incelenir. Osiloskopta faz ilişkisi ve bozulma gözlemi yapılabilir; gerçek PF için eşzamanlı sayısal v[n]/i[n] örnekleri ve aktif güç/RMS hesabı gerekir. Bağlantı güvenliği ve FNIRSI kanal ground yapısı doğrulanmadan iki kanal birlikte bağlanmaz. Ayrıntı deney planındadır.

## 11. Kanıt ve kayıt standardı

Her gerçek kod sürümü, bağlantı şeması, derleme/çalışma logu, ham veri ve yorumlu rapor görev klasöründe ayrı saklanır. Başarılı, başarısız ve sonuçsuz testler korunur. Planlanan testler yapılmış gibi yazılmaz; gerçek donanım modeli ve ölçüm koşulu her kayıtta belirtilir.

### 2.2.1. ZMPT101B'nin ilk aşamada ertelenme gerekçesi — 2026-11-30

2026-11-30 tarihli osiloskop gözlemlerinde ZMPT101B OUT-GND sinyalinde yaklaşık 1,83–2,00 Vpp göstergeleri, sinüs üzerine binmiş tekrarlayan dar pozitif darbeler ve farklı yakalamalarda 26,095–66,560 Hz arasında değişen otomatik frekans okumaları görüldü. Bu okumalar gerçek 50 Hz sinyal frekansını doğrulamıyor; otomatik ölçüm/trigger davranışı ve sinyaldeki darbelerin kaynağı ayrıştırılmadı. RMS göstergeleri de kalibrasyonlu, tekrarlanabilir bir gerilim ölçeği olarak doğrulanmış değildir. Bu nedenle ZMPT101B'nin arızalı olduğu sonucuna varılmadan, MOD5'in ilk Vrms zincirinden çıkarılıp sonraki ayrı değerlendirmeye bırakılmasına karar verilmiştir.

İlk MOD5 yolunda fiziksel etiketi EL-KOM RN130024 / 2 VA / 0–12 VAC olarak okunan izolasyon trafosunun sekonderi doğrudan karakterize edilecek; analog ölçekleme, koruma ve mevcut bias yapısı ile ADC aralığına taşınacaktır. Mevcut breadboard biası korunur; yeniden bias tasarımı yapılmaz. Sekonderin gerçek boşta ve kontrollü yük altı gerilimi ölçülmeden direnç bölücü kesinleştirilmez. Ayrıntı ve gözlem kanıtı: [2026-11-30 ZMPT101B çıkış gözlemi ve RN gerilim yolu kararı](../DENEYLER/2026-11-30-ZMPT101B-CIKIS-GOZLEMI-VE-RN-GERILIM-YOLU-KARARI.md).

Bu erteleme MOD2-GRV002 ZMPT101B/PF deneyini iptal etmez; MOD2'nin kodu, verileri ve açık işleri kendi görevinde korunur.
