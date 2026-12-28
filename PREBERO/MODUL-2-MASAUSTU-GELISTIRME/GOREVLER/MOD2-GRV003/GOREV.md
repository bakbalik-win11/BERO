# MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi

- **Açılış tarihi:** 2026-12-05
- **Durum:** KAPALI — Kullanıcının 2026-12-28 tarihli kararıyla MOD2-GRV003 kapsamındaki SCT013 5A/1V–15A/1V karşılaştırma ve ADS1115 aralık karakterizasyonu tamamlanmış kabul edilmiştir. Deneyin amacı, yüksek akımda 5A sensörün neden BERO/ADS1115 zincirinde okuma üretmediğini açıklamaktı; UT61E+ RMS ölçümleri ve yaklaşık 10 W seviyesinde iki sensörün de ADS1115 ile okunduğuna ilişkin kullanıcı gözlemi bu amacı pratik karar için karşılamıştır. Ham ADC clipping ve A0/A1 pinlerinin GND'ye göre ayrı güvenlik doğrulaması kapanış şartı değildir; gerektiğinde bağımsız yeni görev açılır. Önceki alt deneyler kendi kayıtlarında kapalıdır. **ZMCT206-1500 karşılaştırmalı sensör deneyi 2026-12-13 tarihinde tamamlandı ve OK kabul edildi (bkz. bölüm 33). AKIM-KATSAYI-TEST-0.2 alt çalışması 2026-12-05 tarihinde tamamlanıp kapatıldı.**
- **Geliştirme alanı:** PREBERO / Modül 2 – Masaüstü Geliştirme Laboratuvarı.
- **İlgili donanım:** Daha önceki ölçüm kayıtlarında YHDC SCT013-030 (30 A / 1 V) kullanılmıştır. Yeni sensör üretim çalışmasının başlangıç donanımı YHDC SCT013 100 A / 1 V'tur. ADS1115, ESP32D2, FNIRSI 2D15P, UNI-T UT61E+ ve PZEM karşılaştırma cihazı da görev kapsamındadır.
- **Önceki referans:** MOD2-GRV001 V1.6 akım modeli ve mevcut SCT ölçüm kayıtları korunur; bu görev bunların üzerine yazmaz.
- **Ana rapor:** [2026-12-05 SCT sinyal kalitesi ön gözlem raporu](RAPOR/2026-12-05-SCT-AKIM-ARALIGI-SINYAL-KALITESI-ON-GOZLEM.md)

## 1. Amaç

Önceki YHDC SCT013-030 (30 A / 1 V) ölçümlerinden ayrı olarak, başlangıç donanımı YHDC SCT013 100 A / 1 V olan iki akım trafosunu yalnız direnç değişikliğiyle daha düşük akım aralıklarında çalışacak şekilde uyarlamak; 100 W altındaki yüklerde sinyalin netliğini/kararlılığını incelemek ve üretilen 5–6 A / 1 V ile 15 A / 1 V hedefli sensörleri aynı ölçüm yöntemiyle karşılaştırmak.

Bu görev bir yazılım yeniden kalibrasyon görevi değildir. İlk aşamada sensör çıkışı, dalga biçimi ve ölçüm zincirinin sinyal davranışı gözlenecektir.

## 2. Kullanıcı ön gözlemi

- Bu görevdeki mevcut ölçümler YHDC SCT013-030 (30 A / 1 V) ile alınmıştır.
- Mevcut BERO yazılımı, bu sensörden gelen sinyalle bazı yük noktalarında PZEM'e yakın ölçüm üretebilmektedir.
- Kullanıcının değerlendirmesine göre 100 W altı bölge mevcut SCT ile net değildir.
- Kullanıcı, SCT 5 A ve 15 A aralıklarına uyarlandığında düşük akım bölgesinin daha net görüleceğini beklemektedir.
- Bu görüş, deney hipotezidir; henüz 5 A/15 A fiziksel test sonucu değildir.

## 2A. Açık üretim işi — SCT013 100 A / 1 V sensörlerin direnç değişimiyle uyarlanması

### Kullanıcının bildirdiği üretim yaklaşımı

**Güncel durum (2026-12-15):** 390 Ω modifikasyonlu ilk sensörün düşük akım algılama deneyi kapatıldı. BERO ESP32D2 + ADS1115 + HA zinciriyle yaklaşık 0,030 A seviyesinde tekrarlı ölçüm alındı. Bu kapanış, kullanıcının algılama kriterine göredir; 5–6 A / 1 V tam ölçek çıkışı veya 1 V RMS hedefi doğrulanmış değildir. Ayrıntı: [5A/1V düşük akım algılama kapanış raporu](RAPOR/2026-12-15-SCT013-5A-1V-DUSUK-AKIM-ALGILAMA-KAPANIS.md).

- Türkiye'de hazır 5 A ve 15 A / 1 V SCT sensör bulunmadığı için bu aralıklar BERO çalışması kapsamında mevcut SCT013 100 A / 1 V sensörlerden üretilecektir.
- Başlangıç sensörünün çekirdeği ve sarım sayısı korunacaktır; kullanıcı, üreticinin de aynı sarım sayısına sahip sensörlerde aralığı direnç değiştirerek oluşturduğunu belirtmiştir.
- Kart üzerindeki iki mevcut SMD direnç birlikte sökülecek ve bunların yerine tek bir yeni direnç takılacaktır. Fotoğrafta mevcut direnç işaretleri **2200 (220 Ω)** ve **22R0 (22 Ω)** olarak okunmuştur.
- **SCT-05/06 hedefi:** iki mevcut direnç yerine tek **390 Ω, 1206, ¼ W** direnç takılarak 5–6 A / 1 V hedefli sensör oluşturmak.
- **SCT-15 hedefi:** iki mevcut direnç yerine tek **120 Ω, 1206, ¼ W** direnç takılarak 15 A / 1 V hedefli sensör oluşturmak.
- Yeni dirençler kullanıcı tarafından temin edilmiştir. Bu değerler üretim adayları/hedef tasarımıdır; ölçümle kabul edilene kadar doğrulanmış sensör aralığı olarak yazılmayacaktır.
- Bu işte primer/sekonder sarım sayısı veya manyetik çekirdek değiştirilmeyecektir; planlanan değişiklik direnç değişimidir.

### Üretim ve doğrulama adımları

1. İki ayrı SCT013 100 A / 1 V sensörün başlangıç durumunu, etiketini ve kart fotoğraflarını kaydet.
2. Her sensörde mevcut 220 Ω ve 22 Ω dirençleri birlikte sök; ilgili sensör için yalnız tek yeni direnç tak: SCT-05/06 için 390 Ω, SCT-15 için 120 Ω.
3. Lehimleme sonrası kısa devre, lehim köprüsü, pad hasarı ve direnç değerini enerjisiz durumda kontrol et.
4. Akım trafosunun sekonder yük/burden yolunun kesintisiz ve güvenli olduğunu doğrula. Primerden akım geçerken sekonderi açık devre bırakma.
5. İlk elektriksel doğrulamayı güvenli, akım sınırlı ve uygun izolasyonlu test düzeneğinde yap; her iki sensörde bilinen primer akım basamaklarında sekonder çıkış RMS gerilimini ölç.
6. 5–6 A / 1 V ve 15 A / 1 V hedeflerine karşı gerçek V/A oranını, doğrusallığı, tekrarlanabilirliği ve direnç/komponent ısınmasını kaydet.
7. Hedef aralık doğrulanmadan sensörü BERO ölçüm zincirine nihai sensör olarak alma; mevcut yazılım ve V1.6 K(x) modelini bu donanım deneyi nedeniyle değiştirme.

### Kayıt ve kabul

- Her sensörün seri/ayırt edici etiketi, orijinal 100 A / 1 V bilgisi, sökülen dirençler, takılan direnç, kartın önce/sonra fotoğrafları ve ölçüm noktaları kaydedilecek.
- Her test noktasında primer akım referansı, sekonder Vrms, frekans, ölçüm cihazı/kademe, süre ve sıcaklık/gözlem notu tutulacak.
- **Orijinal teknik kabul ölçütü:** SCT-05/06 için hedeflenen 5–6 A primer akımda yaklaşık 1 V RMS; SCT-15 için hedeflenen 15 A primer akımda yaklaşık 1 V RMS çıkışın ölçülmesiydi. **2026-12-15 kullanıcı kararı:** 390 Ω prototipin düşük akım algılama deneyi, yaklaşık 0,030 A'da tekrarlı ölçüm görüldüğü için daha dar kullanıcı kabul ölçütüyle kapatıldı. Bu kapanış orijinal 1 V tam ölçek/lineerlik kabulünün yerine geçmez; bu karakterizasyon yapılmamıştır.
- Bu kayıt bir üretim planıdır. Modifikasyon, elektriksel test, hedef aralık doğrulaması ve BERO ile karşılaştırma henüz tamamlanmış olarak kabul edilmez.

## 2B. Tarihsel karşılaştırmalı sensör deneyi planı — ZMCT116A ve ZMCT206-1500

### Deney önceliği ve sıra

1. **Deney 1 — ZMCT116A:** İlk fiziksel sensör deneyi olarak seçildi. Önce tek bir ZMCT116A örneği (tercihen ZMCT116A-01) veri sayfası/pinout ve güvenli sekonder yükleme koşulları doğrulandıktan sonra karakterize edilecek.
2. **Deney 2 — ZMCT206-1500:** ZMCT116A deneyinin güvenli bağlantı ve ham sinyal kayıt aşaması tamamlandıktan sonra aynı ölçüm disipliniyle ele alınacak.

Bu sıralama yalnızca deney planı önceliğidir; ZMCT116A'nın test edildiği veya başarılı sonuç verdiği anlamına gelmez.

### Kullanıcının bildirdiği deney kapsamı

- Aynı MOD2-GRV003 sensör geliştirme/karakterizasyon çalışmasına iki ek akım trafosu modeli dahil edilmiştir:
  - **ZMCT116A akım trafosu**
  - **ZMCT206-1500 akım trafosu**
- Kullanıcının paylaştığı ürün listesi ekran görüntüsünde her iki model için de 2 adet miktarı görünmektedir. Bu ekran görüntüsü tek başına parçaların teslim alındığını veya fiziksel testin yapıldığını kanıtlamaz.
- **ZMCT116A Deney 1 platformu:** Ana BERO ölçüm ESP'sinden bağımsız bir ESP32-C3 (QFN32, revision v0.4) kullanılacaktır. Bu kart kullanıcı tarafından deney ESP'si olarak belirlenmiştir.
- **Deney kartı ağ kimliği (kullanıcı bildirimi):** Host adı `esp32-c3-1`; MAC `90-64-9B-E8-6C-04`; IPv4 `192.168.0.83`. Bu bilgiler deney kartını HA/ESPHome ağı üzerinde ayırt etmek için kaydedilmiştir; ağ erişimi veya cihazın çevrimiçi olduğu ayrıca doğrulanmış değildir.
- ZMCT116A için bağımsız firmware/YAML geliştirilecek; amaç ham sinyal gözleminin yanında sensöre özgü akım katsayısını çıkarmak ve doğrulandıktan sonra BERO ölçüm koduna entegre ederek iyileştirmektir.
- SCT013-030/1V ana BERO ESP'sinde ve mevcut final YAML'da korunacaktır. ZMCT116A test kodu bu dosyayı değiştirmeyecek.
- ZMCT116A analog okuma yolu (ESP32-C3 dahili ADC veya harici ADS1115) henüz kesinleştirilmedi. ADS1115 kullanılırsa modül kimliği, I²C adresi ve giriş devresi ayrıca kaydedilecektir.
- PZEM referans ölçüm cihazı; SCT013-030/1V mevcut BERO yazılımının karşılaştırma noktası olacaktır.
- Sabit yüklerle katsayı/algoritma çalışması yapılacak; gerçek ölçüm kayıtları kalibrasyon raporunda saklanacaktır.
- Bu kayıt, ZMCT116A veya ZMCT206-1500 için pin dizilimi, dönüşüm oranı, dahili burden direnci, akım aralığı ya da doğrudan ADS1115 bağlantı uyumluluğu hakkında doğrulanmamış teknik özellik varsaymaz.

### Deney öncesi zorunlu kontrol

1. Her iki modelin üretici veri sayfası ve tam parça işaretlemesi bulunup doğrulanacak.
2. Pin dizilimi, primer/sekonder uçları, sekonder çıkış tipi, dahili burden durumu ve izin verilen çalışma koşulları belirlenecek.
3. Sekonder çıkışın mevcut ADS1115 giriş aralığına ve mevcut analog ön koşullandırma devresine uygunluğu bağlantıdan önce kontrol edilecek. Doğrudan bağlantı uyumluluğu varsayılmayacak.
4. Sekonderin açık devre kalma riski ve gerekli yükleme/burden koşulu belirlenecek; primerden akım geçerken sekonder açık bırakılmayacak.
5. Elektriksel uyumluluk doğrulanırsa her sensör ayrı ayrı mevcut ESP32 + ADS1115 düzeninde, mevcut kodun ham ölçüm/diagnostik çıktıları izlenerek denenecek.
6. İlk aşamada mevcut yazılım katsayısı, V1.6 K(x), PF düzeltmesi ve diğer kalibrasyonlar değiştirilmeden yalnız ham ADC/RMS davranışı kaydedilecek.
7. Her sensör için sıfır yük ve kontrollü akım basamaklarında ham ADC min/max, RMS, örnek sayısı, efektif SPS, clipping/geçerlilik durumu, I2C/timeout sayaçları ve referans akım kaydedilecek.
8. Sensörler arasında karşılaştırma yapılırken aynı primer akım, aynı ölçüm düzeneği ve aynı ADS1115 ayarları kullanılacak.

### Kayıt ve durum

- Deney adayları ve sırası: **1) ZMCT116A (ilk deney), 2) ZMCT206-1500 (ikinci deney).**
- Ölçüm platformu: bağımsız ESP32-C3 (QFN32, revision v0.4) test kartı. ADC seçimi (dahili ADC / harici ADS1115) ve pin eşlemesi bağlantı tasarımında kesinleştirilecek.
- Ön koşul: veri sayfası/pinout ve elektriksel giriş uyumluluğu doğrulaması.
- **Tarihsel durum notu:** Bu satır ilk deney planının oluşturulduğu tarihteki durumu kaydeder ve güncel iş listesi değildir. ZMCT206-1500 deneyi bölüm 33'te tamamlandı/OK olarak kapatılmıştır. Kullanıcının güncel kapsam kararına göre açık deney listesinde yalnız SCT013 5–6 A / 1 V ve 15 A / 1 V modifikasyon testleri bulunur. ZMCT116A'nın önceki sıfır-RMS teşhisi tarihsel kayıt olarak korunur; aktif açık deney olarak takip edilmez.
- Sonuçlar geldikçe gerçek YAML sürümü, gerçek log, ham veri ve yorum ilgili görev klasörüne eklenecek.

## 3. Korunacaklar

- MOD2-GRV001 V1.6 K(x) ve mevcut çalışan yazılım değiştirilmeyecek.
- Bu görevde yeni katsayı veya PF düzeltmesi uygulanmayacak.
- PZEM karşılaştırma referansıdır; mutlak ground truth değildir.
- Eski ölçüm tabloları ve raporları tarihsel kanıt olarak korunur.
- 5 A ve 15 A konfigürasyonlarının fiziksel bağlantı/modifikasyon yöntemi, uygulamadan önce fotoğraf ve ölçümle kaydedilir; henüz bilinmeyen bağlantı ayrıntısı varsayılmaz.

## 4. Deney sırası

1. Mevcut SCT konfigürasyonunu ve fiziksel bağlantılarını kaydet.
2. Sıfır yükte DMM AC mV ve osiloskop taban/gürültü gözlemi al.
3. 100 W altındaki birkaç sabit yükte DMM, osiloskop, PZEM ve BERO değerlerini aynı zaman penceresinde kaydet.
4. SCT013 100 A / 1 V sensörlerden ilkini iki mevcut direnç yerine tek 390 Ω dirençle 5–6 A / 1 V hedefi için uyarla; güvenli elektriksel kontrolleri yap.
5. İkinci SCT013 100 A / 1 V sensörü iki mevcut direnç yerine tek 120 Ω dirençle 15 A / 1 V hedefi için uyarla; güvenli elektriksel kontrolleri yap.
6. Her iki sensörün hedef akım noktalarında sekonder çıkış RMS gerilimini ölç; 1 V hedefini, doğrusallığı ve tekrarlanabilirliği kontrol et.
7. Mevcut SCT, 5–6 A hedefli ve 15 A hedefli sensör sonuçlarını aynı yükler ve aynı ölçüm yöntemiyle karşılaştır.
8. Ham ADC/RMS ve BERO IRMS değerleri mevcutsa bunları analog DMM/osiloskop gözlemleriyle ilişkilendir.
9. Sonuç yeterli tekrar ve kanıt içerirse ayrı kalibrasyon değerlendirmesi aç; mevcut V1.6 modelini doğrudan değiştirme.

## 5. Her deneyde kaydedilecek veriler

- Sensör tam modeli, dönüşüm/bağlantı değişikliği ve fotoğrafı.
- Fiziksel ESP/ADS1115 kimliği ve gerçek pin/hat bağlantıları.
- Yük tanımı, PZEM V/A/W/PF ve zaman damgası.
- DMM AC mV değeri, kademe ve tekrar aralığı.
- Osiloskop ayarları, Vrms, Vp-p, Vmax/Vmin, otomatik frekans ve sinyal şekli notu.
- BERO ham ADC/RMS/IRMS çıktısı, pencere ve filtre bilgisi.
- Gerçek ESPHome logu; log satırlarının alan alan yorumu.
- Kararsız, geçersiz ve eşzamanlı olmayan ölçümlerin açık işareti.

## 6. Başarı ölçütü

5 A ve 15 A konfigürasyonları, aynı düşük yük noktalarında mevcut düzene göre daha büyük/okunabilir ve tekrarlanabilir sensör çıkışı üretiyor mu? Bu değişim BERO IRMS ile PZEM karşılaştırmasındaki saçılmayı/sapmayı azaltıyor mu?

Başarı yalnızca bir ekranda değer görülmesiyle kabul edilmez. Aynı yük koşulunda tekrarlı DMM/osiloskop ve BERO/PZEM karşılaştırması gerekir.

## 7. Başlangıç durumu

- Ön gözlem raporu yazıldı ve mevcut ölçüm tabloları özetlendi.
- 100 W altı bölge mevcut SCT ile net değil şeklindeki kullanıcı gözlemi kaydedildi.
- Mevcut yazılımın bazı orta akım noktalarında PZEM'e yakın sonuç ürettiği kaydedildi.
- Kullanıcı, üretim başlangıç sensörlerinin SCT013 100 A / 1 V olduğunu ve 5–6 A / 1 V ile 15 A / 1 V hedefli iki sensörün direnç değişimiyle üretileceğini bildirdi.
- Mevcut kart fotoğrafında iki direnç 2200 (220 Ω) ve 22R0 (22 Ω) olarak okundu; ikisi birlikte sökülerek tek direnç takılması planlanıyor.
- Temin edilen dirençler: 390 Ω (1206, ¼ W) ve 120 Ω (1206, ¼ W). 390 Ω, 5–6 A / 1 V; 120 Ω, 15 A / 1 V hedefi için ayrıldı.
- Modifikasyon ve elektriksel doğrulama henüz yapılmadı; hedefler ölçümle kabul edilmedi.
- Bu görev kapsamında yeni YAML, derleme, firmware yükleme veya yeni runtime logu yoktur.
- Görev AÇIK durumdadır.


## 8. Deney 2 — ZMCT103C ham sensör çıkışı

- **Tarih:** 2026-12-05
- **Çalışma:** ZMCT103C entegreli akım sensörü kartının beslemesiz durumda tarif edilen çıkış padlerinden UNI-T UT61E+ AC mV ve FNIRSI 2D15P ile ham çıkış gözlemi.
- **Gözlenen sonuç:** DMM'de 18,40–463,50 W etiketli noktalar yaklaşık 97,88–98,35 mV/A bandında; osiloskopta dört noktanın Vrms/PZEM akımı oran ortalaması yaklaşık 98,59 mV/A. 7,80 W ve 10,60 W LED noktalarında DMM oranları yaklaşık 94,3 mV/A.
- **Yorum:** Orta aralıkta yaklaşık 98 mV/A ön ölçek ilişkisi tutarlı görünmektedir. Düşük akım LED noktaları farklılık gösterdiği için ayrıca tekrarlanmalıdır. Ölçüm noktalarının pad işlevi ve kart şeması doğrulanmış değildir.
- **Sınır:** Bu aşamada ESP32/ADS1115 ham ADC okuması, YAML, firmware veya kalibrasyon yapılmadı. PZEM referanstır, mutlak standart değildir. DMM ve osiloskop yük noktaları tam eşzamanlı değildir.
- **Ayrıntılı rapor:** [Deney 2 — ZMCT103C ham sensör çıkışı](RAPOR/2026-12-05-ZMCT103C-HAM-SENSOR-OKUMA-DENEY-2.md).
- **Sonraki adım:** Entegre parça numarasını/devre işlevini ve çıkış padlerini doğrula; güvenli ADC giriş koşullarını belirle; önce ham ESP32 ADC örneklerini al.

## 9. Deney 3 — FNIRSI ile SCT / gerilim trafosu dalga ve yük gözlemleri

- **Tarih:** 2026-12-05
- **Çalışma:** FNIRSI 2D15P ile SCT çıkışı ve izole gerilim trafosu sinyali iki kanalda birlikte gözlendi. Amaç ham dalga biçimi ve görünür zaman ilişkisini incelemekti.
- **Yük koşulları:** Kullanıcı kettle yükünü yaklaşık 0,682 A olarak bildirdi; kettle içinde elektronik devre bulunduğunu belirtti. Aynı temel düzeneğe daha sonra bir ampul eklenerek yük artırıldı.
- **Gözlem:** Yük artışı sonrasındaki görüntüde SCT dalgasının gerilim referansına daha çok yaklaştığı yönündeki son yorum kullanıcı tarafından teyit edildi. Bu görsel ön gözlemdir; doğrulanmış faz veya doğruluk sonucu değildir.
- **Prob koşulu:** Bir görüntüde probun çıktığı/temas sorunu yaşandığı, daha sonra SCT probunun çevrilip yeniden konumlandırıldığı belirtildi. Bu nedenle yakalamalar arası doğrudan genlik karşılaştırması sınırlıdır.
- **Sınır:** Bu deneyde ADS1115/ESP32 okuması, PF hesabı, formül, katsayı veya kalibrasyon yapılmadı. Otomatik frekans ve imleç okumaları farklı yakalamalarda olduğundan faz/PF hesabına dönüştürülmedi.
- **Karar:** Mevcut YAML, V1.6 K(x), PF hesabı ve kalibrasyon korunur. Sonraki tekrar için CH1/CH2 eşlemesi, prob x1/x10, kanal ölçekleri ve yük durumu açıkça kaydedilir.
- **Ayrıntılı rapor:** [2026-12-05 FNIRSI SCT / trafo dalga ve yük gözlemleri](RAPOR/2026-12-05-FNIRSI-SCT-TRAFO-FAZ-VE-YUK-GOZLEMLERI.md).


## 10. Bağımsız akım katsayısı testi 0.2

- **Tarih:** 2026-12-05
- **Amaç:** Akkor ampul verilerinden türetilen K=27.0829 A/V katsayısını PF/faz/güç hesapları içermeyen bağımsız bir SCT akım okuma kodunda doğrulamak.
- **Eski kodun korunması:** `KOD/AKKOR-AMPUL-KALIBRASYON-0.1/esp32d2.yaml` değiştirilmedi. Ön analiz raporu da korunuyor.
- **Yeni kod:** `KOD/AKIM-KATSAYI-TEST-0.2/esp32d2.yaml`. Yalnız ADS1115 A0-A1 SCT ham RMS okuması ve `Irms = SCT_HAM_RMS × 27.0829` hesabı yapar. Gerilim, güç, PF, faz açısı, sinüs fit ve V-I eşleştirmesi içermez.
- **Donanım:** ESP32D2, ADS1115 0x48; GPIO21 SDA, GPIO22 SCL; SCT013-030 A0-A1 diferansiyel.
- **Ölçüm:** 200 ms pencere, 860 SPS single-shot; RMS, katsayılı akım, örnek sayısı/SPS, I2C hata ve timeout tanıları yayınlanır.
- **Test sırası:** Önce akkor ampullerle yeni kodun akım çıktısı PZEM ile doğrulanır. Sonra katsayı değiştirilmeden LED yükleri ölçülür. Ampul ve LED noktaları aynı grafikte farklı yük türü olarak gösterilir.
- **Durum:** YAML depoya kaydedildi; derleme, yükleme ve fiziksel runtime henüz yapılmadı. Başarılı log yok; sonuç iddiası yok.
- **Hazırlık raporu:** [Bağımsız akım katsayısı testi 0.2](RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-KOD-HAZIRLIK.md).


## 11. AKIM-KATSAYI-TEST-0.2 — yükleme sonrası ampul doğrulama sırası

- **Çalışma noktası:** Kullanıcı birinci kol için `KOD/AKIM-KATSAYI-TEST-0.2/esp32d2.yaml` dosyasını yükleyecek. Bu kod yalnız SCT RMS ve sabit `K=27.0829 A/V` ile akım hesabı yapar; gerilim/güç/PF/faz hesabı içermez.
- **İlk kontrol:** Firmware yükleme sonucu, ESPHome logu, HA entity'leri, `Olcum Gecerliligi`, örnek sayısı, efektif SPS, I2C hata ve timeout sayaçları.
- **Fiziksel test:** Akkor ampuller tek tek bağlanacak. Her yük değişiminden sonra kararlı ölçüm beklenecek. BERO ham SCT RMS ve katsayılı akım, aynı zaman aralığındaki PZEM akımıyla kaydedilecek.
- **Sapma hesabı:** `(BERO Irms - PZEM I) / PZEM I × 100`.
- **Deney disiplini:** 27.0829 katsayısı test boyunca değiştirilmeyecek. Önce ampul ölçüm kararlılığı ve sapma değerlendirilecek. Sorun varsa LED testine geçilmeyecek.
- **Sonraki aşama:** Ampul serisi doğrulanırsa aynı katsayıyla LED yükleri test edilecek; ampul ve LED noktaları aynı grafikte ayrı gruplar halinde gösterilecek.
- **Ayrı gelecek kol:** İkinci ADS1115 ile deneysel gerilim/akım ve güç-faz çalışması daha sonra tasarlanacak; bu kodun kapsamına alınmayacak. ADC örnek zamanlarının eşlemesi ayrıca doğrulanacak.
- **Durum:** Bu kayıt bir deney planıdır. Derleme, yükleme, fiziksel ölçüm ve başarılı log henüz kanıtlanmış değildir.
- Ayrıntı: [Yükleme sonrası deney devam noktası](RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).


## 12. AKIM-KATSAYI-TEST-0.2 — ilk derleme / OTA sonucu

- 2026-12-05 21:26 +0300 logunda ESPHome 2026.11.2 + ESP-IDF 5.5.6 ile derleme başarılı: `Successfully compiled program`.
- Firmware OTA dosyası üretildi. RAM %24,6, Flash %38,9; bellek/partition sınırı sorunu görünmüyor.
- OTA hedefi `192.168.0.82:3232`; bağlantı `[Errno 113] No route to host` ile başarısız. Kullanıcının paylaştığı çıktı 4/5 denemede bitiyor; son durum bilinmiyor.
- **Durum:** Derleme başarılı; OTA yükleme, cihaz runtime ve fiziksel ampul testi henüz doğrulanmadı.
- **Sonraki adım:** ESP32 güç/Wi-Fi/IP erişimini kontrol et; OTA son logunu veya seri port boot logunu al. Firmware çalıştığı doğrulandıktan sonra ampul karşılaştırmasına geç.
- Ayrıntı: [Derleme ve OTA ilk sonucu](RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).


## 13. AKIM-KATSAYI-TEST-0.2 — ikinci OTA denemesi / flash yazma hatası

- 2026-12-05 21:37:18 +0300 derlemesi başarılı; RAM %24,6, Flash %38,9 ve uygulama bölümünde %61 boş alan.
- ESP32D2 `192.168.0.82:3232` adresinde bulundu; OTA v2 bağlantısı ve handshake tamamlandı.
- Cihaz OTA verisini flash belleğe yazarken `Writing OTA data to flash memory failed` hatası verdi; ESPHome `Install failed` bildirdi.
- **Karar:** Ağ erişim sorunu aşılmıştır; firmware yüklemesi hâlâ başarısızdır. Kapasite taşması logla desteklenmiyor. Kesin neden için USB/seri cihaz logu gerekir.
- **Sonraki adım:** USB seri logunu al; mümkünse USB üzerinden yükleme dene. Bu kanıt gelmeden YAML, partition veya katsayı değiştirme. Runtime ve ampul testi başlamadı.
- Ayrıntı: [İkinci OTA flash yazma hatası raporu](RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).


## 14. AKIM-KATSAYI-TEST-0.2 — ilk runtime / geçersiz örnekler (2026-12-05)

- ESP32D2 API bağlantısı başarılı; ESPHome 2026.11.2 firmware'i çalışıyor.
- Kullanıcının paylaştığı 9 pencerede N=97–108, T=0.200–0.202 s, efektif hız 481.1–535.8 sample/s; I2C hata ve timeout sayaçları 0.
- Buna rağmen ham RMS ve Irms `nan`, geçerlilik 0. Ölçüm geçerli değil; akkor ampul/PZEM deneyi başlamadı.
- Kaynak YAML'daki geçerlilik şartları incelendi: örnek sayısı ve hata sayaçları uygun; clipping en güçlü şüphe. Mevcut runtime logu sample min/max göstermediğinden kesin teşhis yok.
- 860 SPS ADC ayarı gerçek yazılım okuma hızını garanti etmez; mevcut 1.3 ms minimum bekleme ve I2C sorguları ile yaklaşık 500 sample/s görülmesi tek başına arıza değildir.
- **Sonraki adım:** Ham ADC min/max veya örnek min/max tanısını görünür kıl; sonra A0/A1 pinlerinin mutlak gerilim ve diferansiyel aralığını güvenli biçimde kontrol et. Bu kanıt olmadan kablo, bias, PGA, K katsayısı veya partition değiştirme.
- Ayrıntı: [İlk runtime logu ve teşhis raporu](RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).


## 15. Kapanış — AKIM-KATSAYI-TEST-0.2 bağımsız akım ölçer kodu

- **Karar tarihi:** 2026-12-05
- **Durum:** TAMAMLANDI / ALT ÇALIŞMA KAPATILDI.
- **Kod:** `KOD/AKIM-KATSAYI-TEST-0.2/esp32d2.yaml`
- **Nihai formül:** `Irms = SCT Ham RMS × 27.0829 A/V`. Katsayı sabit tutuldu; PF düzeltmesi eklenmedi.
- **Doğrulama:** Kullanıcının sağladığı 7 akım bandında toplam 500 eşleşmiş PZEM kaydı ve 2 LED, 3 LED, LED+vantilatör, farklı vantilatör kademeleri ve ısı tabancası yüklerine ait HA akım grafikleri.
- **Kapsam:** Kod yalnız SCT RMS ve Irms üretir; gerilim, aktif güç, PF ve faz hesaplamaz.
- **Sonuç:** Kullanıcı mevcut doğruluk ve yük takibini yeterli kabul etti. Yeni katsayı arayışı durduruldu; K=27.0829 korunacak.
- **Ayrıntılı sonuç:** [AKIM-KATSAYI-TEST-0.2 kapanış raporu](RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).
- **Ana görev durumu:** MOD2-GRV003 bütünüyle kapanmadı. Güncel açık deneyler yalnız 5–6 A / 1 V ve 15 A / 1 V hedefli SCT013 direnç modifikasyonlarının fiziksel testleridir. Bu satırın önceki tarihsel kapsamı 2026-12-13 durum kaydıyla güncellenmiştir.


## 16. AKTIF-GUC-PF-TEST-0.3-FINAL — 78,96° final test (2026-12-06)

- **Kod:** `KOD/AKTIF-GUC-PF-TEST-0.3-FINAL/esp32d2.yaml`. Önceki 78,96° adayı ve 80° çalışan snapshot değiştirilmedi.
- **Kod iyileştirmesi:** `current_raw_rms > 0.0f` yerine `current_raw_rms >= 0.0f`; tam sıfır akım RMS tek başına pencereyi geçersiz kılmaz.
- **Kalibrasyon sabitleri:** K=27.0829 A/V, RN ölçeği 1420.4, faz=78.96°.
- **Test sonucu:** 13:50:45–13:57:45 ev yükü bölümündeki 64 eşleşik güç noktasında PZEM 74.531 W, BERO 75.369 W; ortalama fark +0.838 W (+%1.12). 71 Vrms, 44 Irms ve 18 PF eşleşmesiyle çapraz kontrol raporda verilmiştir.
- **Kabul:** Vrms, ev yükü bölümünde aktif güç ve yük altı PF güçlü sonuç verdi. Irms genel olarak yakın, ancak yüksek akım ve kademe geçişlerinde farklar var. VA, PZEM V×I türetilmiş referansıyla kontrol edildi.
- **Açık:** Yüksüz bölümde PZEM 0 W iken BERO ortalama Irms=0.01315 A ve VA=3.021 VA gösterdi. 2 VA no-load eşiği mevcut boşta gürültüsünü sıfırlamıyor. Sıfırlama eşiği, en küçük gerçek yükü yanlışlıkla sıfırlamayacak yeni veriyle belirlenmeli.
- **Rapor:** [78,96° final test sonuçları](RAPOR/2026-12-06-BERO-FINAL-TEST-78-96-FAZ-SONUCLARI.md).
- **Ham veri:** [HA history CSV](RAPOR/KAYIT/2026-12-06-BERO-FINAL-TEST-HISTORY.csv), [64 nokta eşleştirme](RAPOR/KAYIT/2026-12-06-BERO-FINAL-64-NOKTA-ESLESTIRILMIS-VERI.csv), [kademe özeti](RAPOR/KAYIT/2026-12-06-BERO-FINAL-YUK-KADEMESI-OZETI.csv).
- **Sınır:** Ayrı ESPHome runtime log dosyası bu test için paylaşılmadı. MOD2-GRV003 ana görevi bu raporla kapatılmadı; yüksüz sıfırlama konusu açık kaldı.


## 17. AKTIF-GUC-PF-TEST-0.4-FINAL — boşta PF=0 ve SCT polarite açıklaması (2026-12-06)

- **Kod:** `KOD/AKTIF-GUC-PF-TEST-0.4-FINAL-BOS-PF0-SCT-POLARITE/esp32d2.yaml`.
- **Rapor:** [0.4 boşta PF sıfır ve SCT polarite raporu](RAPOR/2026-12-06-AKTIF-GUC-PF-TEST-0.4-BOS-PF-SIFIR-SON-KOD.md).
- **Kullanıcı gözlemi:** Boşta ana PF artık 1 değil 0 oldu. Kodda 5 VA altındaki görünür güçte ana PF=0.0, PF geçerliliği=0 ve ham PF=NAN davranışı açıklığa kavuşturuldu. PF=0 fiziksel PF ölçümü değil, no-load sentinel değeridir.
- **SCT bağlantı kuralı:** Akım ADS1115 0x48 A0-A1 diferansiyel girişidir. Aynı SCT sekonder ucu daima A0, diğeri A1 üzerinde kalmalıdır. Uçlar ters çevrilirse RMS genliği değişmeyebilir; akım dalgasının işareti, aktif güç işareti ve faz düzeltme yönü değişebilir. PF mutlak oranla hesaplandığı için polarite hatasını gizleyebilir. Kablo renk/pad eşlemesi bilinmediğinden fiziksel bağlantı tahmin edilmedi; mevcut yön korunacak.
- **Kod açıklama düzeltmeleri:** Gerilim fit dalgasının güç/PF hesabında kullanıldığı doğru yazıldı; 78,96° evrensel kalibrasyon değil deneysel aday olarak tanımlandı; 5 VA eşiğinin küçük gerçek yükleri de bastırabileceği belirtildi. Logda yayımlanan PF değerini göstermek için `published_pf` kullanıldı.
- **Log/kanıt:** Kullanıcı PF=0 sonucunu bildirdi; bu oturumda ham runtime logu veya zaman damgalı HA CSV verilmedi. Rapor içindeki log satırı biçim şablonudur, gerçek log değildir.
- **Doğrulama durumu:** Yeni 0.4 YAML'ın derlemesi ve cihaza yüklenmesi henüz yapılmadı. Önceki sürümlerin başarılı sonuçları 0.4'ün doğrulaması sayılmaz.
- **Açık işler:** 0.4 derleme logu, cihaz runtime logu, boşta ve 5 VA eşik çevresi HA kaydı, mevcut SCT A0/A1 polaritesinin fiziksel teyidi.
- **Ana görev:** MOD2-GRV003 AÇIK kalır; bu kod kaydı görevi kapatmaz.


## 18. AKIM-KATSAYI-TEST-0.3-FINAL-ACIKLAMA-REV1 — derlenmiş final arşivi (2026-12-06)

- **Kod:** `KOD/AKIM-KATSAYI-TEST-0.3-FINAL-ACIKLAMA-REV1/esp32d2.yaml`.
- **Durum:** Kullanıcı bu onaylı REV1 YAML'ın derlendiğini teyit etti; derlenmiş final olarak ayrı klasöre kaydedildi.
- **Değişiklik:** Yalnız açıklama/yorum metinleri düzenlendi; C++ hesaplama mantığı değiştirilmedi. Lambda içindeki 50 Hz fit açıklaması güç hesabındaki gerçek kullanımı yansıtacak şekilde düzeltildi.
- **Derleme kanıt sınırı:** Ham build logu bu kayıt sırasında paylaşılmadı. Bu nedenle log satırı, ESPHome/ESP-IDF sürümü ve bellek kullanım bilgisi uydurulmadı.
- **Runtime kanıt sınırı:** Bu onay derleme başarısını kapsar; yeni cihaz yükleme/runtime veya fiziksel test sonucu olarak yorumlanmaz.
- **Rapor:** [0.3 final derleme kaydı](RAPOR/2026-12-06-AKIM-KATSAYI-TEST-0.3-FINAL-DERLEME-KAYDI.md). Raporda YAML'ın beklenen ESP_LOGI biçimi ve alan yorumları, gerçek log olmadığı açıkça belirtilerek tutuldu.
- **Koruma:** Önceki 0.3/0.4 kodları ve MOD2-GRV001 V1.6 değiştirilmedi.
- **Ana görev:** MOD2-GRV003 açık kalır; 5 A/15 A SCT fiziksel testleri ve ZMCT103C araştırması ayrı işlerdir.


## 19. Gerçek ESP32D2 REV1 OTA boşta logu eklendi (2026-12-06)

- Kullanıcının verdiği 3.556 satırlık gerçek OTA logu `LOG/2026-12-06-ESP32D2-REV1-OTA-LOG.txt` yolunda ham haliyle saklandı.
- ESPHome 2026.11.2; firmware 14:28:37 +0300'de derlenmiş; ESP32 rev3.1; API bağlantısı/handshake başarılı.
- 506 ölçüm satırı: Vrms ortalama 230.28 V, medyan 230.33 V; Irms tüm satırlarda 0; Pphase/Praw/VA tüm satırlarda 0; HA ana PF tüm satırlarda 0.000; PF_VALID tüm satırlarda 0.
- Ortalama SPS 271.22; N ortalama 54.91.
- Bu kayıt boşta sıfırlama davranışını runtime seviyesinde doğrular. PFphase tanı alanındaki NAN değerleri, HA ana PF sensörünün 0 yayınlamasından ayrı bir alandır.
- **Yük altı testleri tamamlanmıştır:** 2026-12-06 78.96° final testinde 64 aktif güç, 71 gerilim, 44 akım ve 18 PF eşleşmesi analiz edilmiştir. Ayrıntı: `RAPOR/2026-12-06-BERO-FINAL-TEST-78-96-FAZ-SONUCLARI.md`.
- Bu OTA boşta kaydı yük testinin yerine geçmez ve tamamlanmış yük testlerini açık/eksik hale getirmez. İki kanıt farklı koşulları doğrular.
- Detaylı boşta log analizi: [derleme ve test raporu](RAPOR/2026-12-06-AKIM-KATSAYI-TEST-0.3-FINAL-DERLEME-KAYDI.md).


## 20. Yeni sensörlerde akım katsayısı kalibrasyon yöntemi — akkor ampul + ütü

- **Karar:** Diğer akım sensörleri için yazılım başlangıç noktası, donanım referans arşivindeki [SCT013-030 1 V final YAML](../../REFERANS/M2-REF-01-BERO-MASAUSTU-ENERJI-OLCUM/DONANIM/SCT013-030-1V/FINAL/esp32d2.yaml) olacaktır. Bu dosya korunur; yeni sensör denemeleri ayrı sensör adı ve ayrı sürüm dosyasıyla yürütülür.
- **Değiştirilecek alanlar:** Yeni sensöre ait açıklama/kimlik bilgileri ve o sensörün ölçümünden hesaplanacak akım dönüşüm katsayısı. Sensör bağlantısı veya ADC kanalı farklıysa ilgili donanım tanımı ayrıca doğrulanır; aynı olduğu varsayılmaz.
- **Korunacak hesaplama davranışı:** Kullanıcı aksini ayrıca istemedikçe mevcut final YAML'ın gerilim ölçümü/ölçeği, faz düzeltme yaklaşımı, güç ve PF hesaplama akışı, polarite davranışı, no-load mantığı, tanı alanları ve tüketim gücünü pozitif yayımlama davranışı değiştirilmez. Bu koruma, yeni sensörde fiziksel doğrulama gereğini ortadan kaldırmaz.
- **Kalibrasyon yük düzeni:** Sabit akkor ampul temel yük olarak kullanılacak. Ardından ütü aynı düzeneğe eklenerek ikinci, daha yüksek yük noktası oluşturulacak. Böylece yalnız ampul ve ampul+ütü koşulları karşılaştırılacak; yüklerin gerçek elektriksel değerleri ölçümle kaydedilecek, nominal etiket değerleri gerçek akım yerine kullanılmayacak.
- **Her yük noktasında kaydedilecekler:** Sensörün tam modeli ve donanım revizyonu; ham SCT RMS gerilimi; PZEM referans akımı; aynı zaman aralığına ait gerilim/güç/PF; ölçüm penceresi ve örnekleme tanıları; yükün bağlanma durumu; tarih/saat ve gerçek ESPHome log satırları.
- **Katsayı hesabı:** Her eşleşmiş nokta için K_i = I_PZEM / V_SCT_HAM_RMS hesaplanır. Ampul ve ampul+ütü noktaları birlikte değerlendirilerek orijinden geçen en küçük kareler katsayısı K = Σ(V_i × I_i) / Σ(V_i²) bulunur. Tek nokta oranı doğrudan final katsayı ilan edilmez; iki noktanın uyumu, tekrar ölçümleri ve saçılma kontrol edilir.
- **Ayrıştırma:** Katsayı sensör donanımına özgüdür. Bir sensörün katsayısı başka SCT/ZMCT modeline veya direnç modifikasyonu yapılmış başka bir örneğe otomatik aktarılmaz. Yeni sensörün katsayısı ölçüm verisiyle hesaplanır.
- **Dosya adlandırma:** Yeni YAML, sensörün tam modeli/akım aralığı ve kalibrasyon yöntemini belirten ayrı bir adla saklanır. Mevcut SCT013-030 final dosyasının adı veya içeriği değiştirilmez.
- **Kabul kapısı:** Ampul ve ampul+ütü koşullarında tekrarlı, eşzamanlı PZEM/BERO kayıtları alınmadan katsayı FINAL olarak işaretlenmez. Derleme, cihaz yükleme ve fiziksel runtime sonuçları ayrı ayrı kanıtlanır; gerçek log ve alan alan yorumuyla birlikte ilgili sensörün DONANIM arşivine eklenir.
- **Durum:** Bu bölüm kalibrasyon yöntemini ve kod değişikliği sınırını tanımlar. Yeni sensörün fiziksel ölçümü, katsayı hesabı, yeni YAML, derleme, yükleme ve runtime doğrulaması henüz bu kayıtla tamamlanmış sayılmaz.


## 21. Deney 1 — ZMCT116A ilk sensör deneyi (2026-12-12)

- **Öncelik:** MOD2-GRV003 kapsamındaki yeni akım trafoları arasında ilk fiziksel deney ZMCT116A ile yapılacak.
- **İlk örnek:** Envanter kimliği ZMCT116A-01. İkinci örnek ZMCT116A-02 yedek/karşılaştırma için korunacak; kullanıcı farklı bir örnek seçerse kimlik kaydı güncellenecek.
- **Başlangıç yaklaşımı:** Ana BERO ESP32 + ADS1115 ve çalışan SCT referans YAML'ı korunacak. ZMCT116A için bağımsız ESP32-C3 (QFN32, rev v0.4) test kartı ve ayrı ESPHome firmware'i kullanılacak. İlk aşamada kalibrasyon katsayısı, PF/faz düzeltmesi ve ana BERO ölçüm kodu değiştirilmeyecek.
- **Zorunlu ön kontrol:** Üretici pinout'u gerçek parçayla eşleştirilecek; sekonder pinleri 1–2, kullanılmayan 3–4 pinlerinin bağlantı durumu doğrulanacak. Burden direncinin kart üzerinde dahili olduğu varsayılmayacak. Uygun burden, bias/koruma ve ADS1115 giriş/ortak-mod sınırları hesaplanıp kontrol edilmeden ESP32/ADS1115 bağlantısı yapılmayacak.
- **Güvenlik:** Primer akım varken sekonder açık devre bırakılmayacak. İlk test kontrollü, akım sınırlı ve uygun izolasyonlu düzenekte yapılacak.
- **Ölçüm sırası:** (1) Parça işaretlemesi ve pin yönü fotoğrafı; (2) sekonder/burden devresinin enerjisiz kontrolü; (3) güvenli düşük akımda DMM/osiloskop ile ham sekonder sinyali; (4) giriş koşulları doğrulandıktan sonra ADS1115 ham ADC/RMS gözlemi; (5) aynı akım noktasında PZEM referansıyla karşılaştırma; (6) tekrar ölçümleri ve sensör ısınma/gözlem notları.
- **Her ölçümde kaydedilecekler:** Tarih/saat, ZMCT116A kimliği, primer akım referansı, gerilim, burden değeri/toleransı/gücü, sekonder RMS ve tepe değerleri, frekans, osiloskop ayarları, ADS1115 PGA/SPS/kanal ve ham min/max/RMS, örnek sayısı, efektif SPS, I²C hata/timeout sayaçları, gerçek ESPHome logu ve alan alan yorumu.
- **Kabul kapısı:** Önce elektriksel güvenlik ve giriş aralığı; sonra kararlı ham sinyal; ardından tekrarlanabilir ADC verisi. Tek nokta ölçümü kalibrasyon katsayısı veya FINAL sensör kabulü için yeterli değildir.
- **İkinci deney geçişi:** ZMCT116A'nın ilk karakterizasyon kayıtları tamamlandıktan sonra ZMCT206-1500 deneyine geçilecek. ZMCT116A sonucu ZMCT206-1500 için otomatik parametre/katsayı oluşturmaz.
- **Temel ESPHome YAML:** [esp32-c3-1.yaml](KOD/ZMCT116A-ESP32-C3-TEST-0.1/esp32-c3-1.yaml). Kullanıcı onayıyla cihaz adı `esp32-c3-1` korunarak I²C pinleri SDA=GPIO5, SCL=GPIO6 olarak güncellendi; I²C taraması etkin. Bu yalnızca I²C veri yolunu tanımlar; ADS1115 bileşeni/ADC ölçümü henüz eklenmedi. GPIO5/GPIO6'nın bu kartın fiziksel pinlerine çıkarıldığı ve başka işlevle kullanılmadığı kablolamadan önce teyit edilecek.
- **Durum:** Temel YAML depoya eklendi. Derleme, firmware yükleme, Wi-Fi/API runtime doğrulaması, fiziksel bağlantı ve ölçüm henüz yapılmadı.
- **Donanım kaydı:** [ZMCT116A envanter ve karakterizasyon kaydı](../../../../DONANIM/ZMCT116A/README.md).

## 22. ZMCT116A ESP32-C3 ilk OTA bağlantı logu ve RMS hesaplama adımı (2026-12-12)

### Gerçek kullanıcı logu — ESP32-C3-1 OTA

- **ESPHome:** 2026.11.3; firmware derleme zamanı 2026-12-12 21:38:58 +0300.
- **Kart:** ESP32-C3 rev0.4; tek çekirdek.
- **OTA/API:** 192.168.0.83 adresinde cihaz çözümlendi, API bağlantısı ve handshake başarılı.
- **I²C:** SDA GPIO5, SCL GPIO6, 100 kHz; bus recovery başarılı; taramada ADS1115 adresi **0x48** bulundu.
- **Ağ:** Wi-Fi bağlı; MAC 90:64:9B:E8:6C:04; IP 192.168.0.83; hostname esp32-c3-1.
- **HA sensörü:** ZMCT116A Akım entity yapılandırması görüldü; her saniye NAN A yayınladı.
- **Yorum:** OTA/API, ESP32-C3 ve I²C veri yolu ile 0x48 adresli cihazın haberleşme/varlık kontrolü başarılıdır. Bu log ADS1115 dönüşüm register'ından örnek okunduğunu, ZMCT116A analog sinyalinin bulunduğunu veya akım ölçümünün çalıştığını kanıtlamaz. NAN, önceki test YAML'ındaki açık placeholder davranışıdır.
- **Log sınırı:** Kullanıcının paylaştığı log gerçek runtime kanıtıdır; ham logun tam metni konuşmada bulunur. Bu kayıt yalnız doğrulanan satırların özetidir.

### Hesaplama firmware'i eklendi

- **Dosya:** `KOD/ZMCT116A-ESP32-C3-TEST-0.1/esp32-c3-1.yaml`.
- **Yeni işlev:** ADS1115 0x48, A0-A1 diferansiyel, ±2.048 V PGA, 860 SPS single-shot okuma; 200 ms pencere; DC ortalama çıkarma; AC ham RMS hesabı.
- **Formül:** `Vsample = signed_count × (2.048 / 32768)`; `V_AC_RMS = sqrt(Σ(Vsample − mean)^2 / N)`.
- **Tanılar:** örnek sayısı, efektif SPS, ölçüm süresi, I²C hata sayısı, dönüşüm timeout sayısı, clipping ve ölçüm geçerliliği.
- **Akım katsayısı:** `K_ZMCT116A_A_PER_V = 0.0` bırakıldı. ZMCT116A'ya özgü K henüz gerçek PZEM eşleşmiş yük ölçümlerinden çıkarılmadı. Bu nedenle ham RMS yayınlanabilir; ZMCT116A Akım entity'si K belirlenene kadar NAN kalır. Başka sensörün katsayısı kullanılmaz.
- **Kapsam:** Yalnız akım sensörü örnekleme/RMS hazırlığıdır. Gerilim, güç, PF, faz, sinüs fit ve V-I eşleştirmesi yoktur.
- **Güvenlik/ön koşul:** A0/A1 analog ön uç bağlantısı, burden, bias/koruma ve ADS1115 giriş/ortak-mod sınırları doğrulanmadan fiziksel sensör sinyali uygulanmamalıdır. I²C taramasında 0x48 görülmesi analog giriş bağlantısının güvenli veya doğru olduğunu kanıtlamaz.
- **Doğrulama durumu:** YAML GitHub'a eklendi; bu yeni sürüm için derleme, OTA yükleme ve ham RMS runtime logu henüz alınmadı. Önceki OTA logu yalnız temel bağlantı sürümüne aittir; yeni ölçüm kodunun doğrulaması sayılmaz.
- **Sonraki adım:** Analog ön uç/pin bağlantısını doğrula; yeni YAML'ı derle ve yükle; boşta ve kontrollü sabit yük altında ham RMS, örnek sayısı/SPS, hata/timeout ve clipping loglarını al. Sonra akkor ampul ve ampul+ütü ölçümlerinden K hesabına geç.


## 23. Deney 1 — ZMCT206-1500 75 Ω burden sonrası ilk RMS runtime doğrulaması (2026-12-12)

- **Sensör düzeltmesi:** Fiziksel deney sensörünün ZMCT116A değil, kullanıcının açıklamasına göre ZMCT206-1500 olduğu netleştirildi. Önceki ZMCT116A başlıkları tarihsel yanlış tanımlama olarak korunur; ZMCT116A için test yapıldığı anlamına gelmez.
- **Burden:** Kullanıcı nominal 75 Ω işaretli direnci ölçerek 73,80 Ω bulduğunu bildirdi ve direnci ZMCT206-1500 sekonderinin iki ucu arasına burden olarak bağladı.
- **Firmware:** [ZMCT206-1500 ESP32-C3 test YAML](KOD/ZMCT206-1500-ESP32-C3-TEST-0.1/esp32-c3-1.yaml). Önceden depoya eklenen YAML değiştirilmedi; bu kayıt onun runtime kanıtını ekler.
- **Gerçek runtime kanıtı:** Kullanıcının 2026-12-12 tarihli logunda ESPHome 2026.11.3; ESP32-C3 rev0.4; OTA/API bağlantı ve handshake başarılı; I²C SDA GPIO5/SCL GPIO6, 100 kHz; ADS1115 0x48 bulundu; Wi-Fi bağlantısı başarılı.
- **Ölçüm:** Örnek satırlarda pencere 200–202 ms, N=72–74, efektif SPS=356,4–366,1; ham AC RMS=9,433–9,517 mV; DC ortalama −0,014 ila −0,153 mV; I²C hata=0; timeout=0; ölçüm geçerliliği=1.
- **Akım katsayısı:** K=0,0000 A/V olarak bırakıldı; amper entity'sinin NAN olması beklenen davranış. Henüz PZEM eşleşmiş yük verisi ve K kalibrasyonu yok.
- **Önceki logla karşılaştırma:** Önceki logdaki ham RMS 3,633–4,330 mV iken yeni logda yaklaşık 9,4–9,5 mV gözlendi. Yük durumu ve aynı koşulda referans ölçüm bulunmadığından fark yalnızca daha yüksek AC bileşen gözlemi olarak kaydedilir; kalibrasyon veya doğruluk kanıtı değildir.
- **Önemli sınırlama:** 860 SPS konfigürasyonuna rağmen gerçek efektif hız yaklaşık 360 SPS'tir. 50 Hz'de yaklaşık 7,2 örnek/çevrim eder. Performans optimizasyonu ve doğruluk kabulü açık kalır.
- **Güvenlik sınırı:** I²C/RMS runtime başarısı burden, bias, koruma ve ADS1115 ortak-mod/giriş sınırlarının fiziksel olarak güvenli olduğunu tek başına kanıtlamaz. Analog ön uç güvenlik kontrolü ayrı kabul kapısıdır.
- **Ayrıntılı gerçek log ve yorum:** [ZMCT206-1500 75 Ω burden sonrası ilk runtime raporu](RAPOR/2026-12-12-ZMCT206-1500-ILK-RUNTIME-75R-BURDEN.md).
- **Sonraki adım:** Önce yük kapalı baseline, sonra tek sabit yükte eşzamanlı PZEM akımı + ham RMS, tekrar ölçümü ve ardından ampul+ütü noktası. Birden fazla geçerli nokta olmadan K FINAL yapılmaz.
- **Durum:** Ham RMS runtime doğrulandı; sabit yük testi, PZEM karşılaştırması, kalibrasyon ve nihai K tamamlanmadı.


## 24. ZMCT206-1500 — PZEM ile ilk yük noktası eşleştirmesi (2026-12-12)

- **Kaynak:** Kullanıcının Home Assistant history CSV dışa aktarımı `history - 2026-12-12T221650.728.csv`; zaman aralığı 19:15:00–19:16:50 UTC (Türkiye saati 22:15–22:16:50).
- **PZEM:** Gerilim 229,2–231,0 V; güç 43,4–43,8 W; kaydedilen akım güncellemeleri 0,189–0,190 A; frekans 49,9–50,0 Hz.
- **ZMCT:** Ham RMS 99 sayısal kayıt üzerinden 9,3516–9,5583 mV; ortalama 9,4520 mV; standart sapma 0,0495 mV. Efektif örnekleme ortalaması 362,8 SPS; ölçüm penceresi ortalaması 201,3 ms.
- **Eşleştirme:** ±2 saniye zaman toleransında iki akım/RMS noktası: 0,189 A / 9,40 mV → 20,107 A/V; 0,190 A / 9,38 mV → 20,256 A/V. İki noktanın katsayı ortalaması yaklaşık **20,18 A/V**.
- **Sınırlar:** CSV'de yükün fiziksel adı ve sıfır-yük bölümü yoktur. PZEM akımı yalnız üç kez güncellenmiştir; iki nokta eşleştirilebilmiştir. Bu nedenle 20,18 A/V yalnız geçici tek yük seviyeli gözlemdir, FINAL değildir.
- **Yazılım kararı:** YAML içindeki K=0 değiştirilmedi; amper entity'si NAN kalır. Sıfır-yük baseline, birden fazla sabit yük, tekrar ve daha sık zaman eşleşmiş PZEM akım kayıtları beklenir.
- **Ayrıntılı CSV analizi:** [ZMCT206-1500 PZEM ilk yük eşleştirme raporu](RAPOR/2026-12-12-ZMCT206-1500-PZEM-043W-ILK-YUK-ESLESTIRMESI.md).
- **Durum:** İlk PZEM yük noktası incelendi; kalibrasyon tamamlanmadı.


## 25. ZMCT206-1500 — PZEM referanslı ilk katsayının firmware'e uygulanması (2026-12-12)

- **Kaynak CSV:** Kullanıcının `history - 2026-12-12T221650.728.csv` dosyası.
- **Eşleştirme:** PZEM akım entity'sinin üç zaman damgalı güncellemesi (0,190 A → 0,189 A → 0,190 A), bir sonraki güncellemeye kadar geçerli kabul edilerek 99 sayısal ZMCT206-1500 ham RMS kaydına zaman sırasıyla eşleştirildi.
- **Hesap:** (K=\sum(V_i I_i)/\sum(V_i^2)=20,0957461\;A/V). Firmware için 20,10 A/V olarak yuvarlandı.
- **Yük kapsamı:** Tek kararlı yük seviyesi; PZEM yaklaşık 43,4–43,8 W ve 0,189–0,190 A gösteriyor. Bu nedenle katsayı ilk tek-yük PZEM kalibrasyonudur; çok noktalı doğruluk onayı değildir.
- **Firmware değişikliği:** [ZMCT206-1500 test YAML](KOD/ZMCT206-1500-ESP32-C3-TEST-0.1/esp32-c3-1.yaml) içindeki `K_ZMCT206_1500_A_PER_V` sabiti 0.0'dan 20.10 A/V'ye güncellendi. Yalnız bağımsız ZMCT206-1500 deney YAML'ı değiştirildi; mevcut SCT013-030 BERO firmware'i değiştirilmedi.
- **Kalibrasyon raporu:** [PZEM ilk yük eşleştirmesi ve katsayı hesabı](RAPOR/2026-12-12-ZMCT206-1500-PZEM-043W-ILK-YUK-ESLESTIRMESI.md).
- **Doğrulama kapısı:** YAML'ın GitHub'a kaydedilmesi derleme/OTA/runtime doğrulaması değildir. Güncel YAML ESPHome'da derlenmeli ve ESP32-C3'e yüklenmeli; yeni akım entity'si aynı sabit yükte PZEM ile karşılaştırılmalıdır.
- **Sonraki adım:** Derleme + OTA; aynı yükte yeni firmware akımı/PZEM karşılaştırması; ardından ikinci ve üçüncü sabit yük noktalarıyla çok noktalı katsayı değerlendirmesi.
- **Durum:** İlk katsayı hesaplandı ve YAML'a uygulandı; derleme, OTA ve yeni runtime doğrulaması bekliyor.


## 26. ZMCT206-1500 — 62 W civarı yükte PZEM ve ESP32D2 karşılaştırması (2026-12-12)

- Kaynak CSV: `history - 2026-12-12T223126.600.csv` (855 satır; 19:30:00–19:31:26 UTC).
- PZEM akımı, başlangıç 0 A kaydı hariç, 0,269 → 0,268 → 0,267 → 0,266 A olarak güncellendi; PZEM güç 61,0–62,2 W.
- Son bilinen PZEM akımı ileri taşınarak 78 ZMCT206 kaydı eşleştirildi.
- Eşleşmiş ortalamalar: PZEM 0,26709 A; ZMCT206 0,26471 A; ESP32D2 Irms 0,26503 A.
- Mevcut 20,10 A/V katsayısıyla ZMCT206 sapması yaklaşık -%0,89.
- 78 eşleşmede en küçük kareler katsayısı 20,28020 A/V çıktı.
- **Karar:** Firmware katsayısı değiştirilmedi; 20,28 A/V yeni aday olarak kaydedildi. Tek yük aralığı ve PZEM'in seyrek güncellemesi nedeniyle çok noktalı kalibrasyon tamamlanmış sayılmaz.
- Ayrıntı: [62 W civarı yükte üç sistem karşılaştırması](RAPOR/2026-12-12-ZMCT206-1500-PZEM-043W-ILK-YUK-ESLESTIRMESI.md).


## 27. ZMCT206-1500 — Genişletilmiş PZEM verisiyle katsayı güncellemesi (2026-12-12)

- Kaynak: `history - 2026-12-12T224312.815.csv` (7.275 satır; 19:30:00–19:43:12 UTC).
- PZEM son bilinen akım değeri, en fazla 8 saniyelik eşleştirme toleransıyla ZMCT ham RMS kayıtlarına taşındı; sıfır/başlangıç kayıtları çıkarıldı.
- 443 eşleşmiş örnek; PZEM akımı 0,192–10,664 A; ZMCT ham RMS 0,0004875–0,5275708 V.
- Orijinden geçen en küçük kareler sonucu (K=20,1483868\;A/V); firmware katsayısı **20,15 A/V** olarak güncellendi.
- Bağımsız ZMCT206-1500 test YAML'ı değiştirildi; SCT013-030 BERO firmware'ine dokunulmadı.
- Bu veri zaman damgası taşıma varsayımına ve 8 saniye toleransına bağlıdır; nihai laboratuvar kalibrasyonu değildir.
- Ayrıntı: [Genişletilmiş PZEM karşılaştırması ve katsayı güncellemesi](RAPOR/2026-12-12-ZMCT206-1500-PZEM-043W-ILK-YUK-ESLESTIRMESI.md).
- Sonraki adım: Kullanıcı yeni katsayıyla aynı yük noktalarını tekrar test edecek; ESPHome derleme/OTA ve tekrar ölçüm sonucu beklenecek.


## 27. ZMCT206-1500 — 20,15 A/V OTA başlangıç logu (2026-12-12)

- ESPHome 2026.11.3; derleme 22:45:58 +03; OTA/API 192.168.0.83 bağlantısı başarılı.
- ESP32-C3 rev0.4; I2C GPIO5/GPIO6, 100 kHz; ADS1115 0x48 bulundu.
- Logda katsayı `K=20.1500A/V` olarak görüldü.
- İlk örneklerde N=72–73, SPS=356,7–364,7, pencere 0,200–0,202 s; I2C hata ve timeout sıfır.
- Aynı kesitte ham RMS=0,000000 V ve akım=0,000 A. Buna rağmen valid bayrağı 1; bayrak sinyal varlığını kanıtlamıyor.
- **Durum:** OTA ve I2C başlangıcı başarılı; yük altında ölçüm ve 20,15 katsayısı henüz bu log kesitiyle doğrulanmadı. Daha uzun yük-altı logu bekleniyor.
- Ayrıntı: [OTA başlangıç logu ve yorum](RAPOR/2026-12-12-ZMCT206-1500-PZEM-043W-ILK-YUK-ESLESTIRMESI.md).


## 28. ZMCT206-1500 — LED yük testi ve 20,37 A/V katsayısı (2026-12-12)

- Kaynak CSV: `history - 2026-12-12T231941.378.csv` (6.915 satır; 20:07:00–20:19:41 UTC).
- Kullanıcının bildirdiği LED yük testinde PZEM güç seviyeleri yaklaşık 8,4 W, 16,2 W ve 26,7 W basamakları oluşturuyor.
- ZMCT ham RMS 0–8,349 mV; efektif örnekleme 350,4–369,0 SPS; pencere 200–203 ms; I²C hata=0 ve timeout=0.
- SCT–ZMCT ham RMS eşleştirmesinde 300 ms toleransla 638 örnek bulundu. Kararlı yük basamaklarında SCT akımı / ZMCT ham RMS noktasal K medyanları sırasıyla 20,395; 20,257 ve 20,341 A/V.
- **Yorum:** 20,37 A/V bu üç LED yük basamağındaki SCT karşılaştırmasıyla uyumlu geçici katsayıdır. Mutlak doğruluk veya LED dalga biçiminde doğru RMS örnekleme kanıtı değildir.
- Kullanıcı gözlemi: LED yükte ölçüm genliği değişiyor/artıyor; bozulmuş akım dalga şeklinin ADS1115 tarafından farklı noktalardan örneklenmesi olası hata kaynağıdır.
- Etkin örnekleme yaklaşık 360 SPS (~7,2 örnek/50 Hz çevrimi). Dar LED akım darbeleri için örnekleme kaynaklı RMS hatası olasılığı açık kalır. CSV ham ADC örnek dizisi içermediğinden harmonik/tepe faktörü hesaplanmadı.
- Bağımsız ZMCT206-1500 test YAML katsayısı **20,37 A/V** olarak güncellendi. Örnekleme hızı/algoritma değiştirilmedi. Mevcut SCT013-030 final firmware'i değiştirilmedi.
- Ayrıntı: [ZMCT206-1500 LED yük testi raporu](RAPOR/2026-12-12-ZMCT206-1500-LED-YUK-TESTI.md).
- **Durum:** CSV analizi ve YAML katsayı güncellemesi tamamlandı; ESPHome derleme/OTA ve farklı yük testleri bekliyor.


## 29. ZMCT206-1500 — burden açıklaması ve deney YAML sürüm kaydı (2026-12-12)

- Kullanıcının ölçtüğü nominal 75 Ω burden direncinin gerçek değeri **73,80 Ω** olarak firmware ve donanım sayfasında açıkça kaydedildi.
- 73,80 Ω burden'ın CT sekonderinin iki ucu arasına bağlandığı kullanıcı bildirimi olarak korunur. Direnç toleransı/güç sınıfı ve analog ön uç güvenliği ayrıca doğrulanmış kabul edilmez.
- Firmware açıklamalarında eski 20,10 A/V metinleri temizlendi; **20,37 A/V** deneysel katsayısı, LED yük basamaklarında SCT karşılaştırmasıyla tutarlı geçici değer olarak belgelendi.
- YAML'da ölçüm penceresi, ADS1115 register ayarı, gerçek efektif örnekleme sınırı, RMS yöntemi, bağlantılar, burden hesabı ve geçerlilik bayrağının kapsamı açıklandı. Örnekleme algoritması değiştirilmedi.
- Teorik hesap: 1500:1 oran ve 73,80 Ω için 10 A primerde yaklaşık 6,667 mA sekonder, 0,492 V RMS burden gerilimi ve 3,28 mW burden gücü. Bu hesap analog ön uç güvenliğini kanıtlamaz.
- Güncel YAML: [ZMCT206-1500 ESP32-C3 test YAML](KOD/ZMCT206-1500-ESP32-C3-TEST-0.1/esp32-c3-1.yaml).
- Donanım kaydı: [ZMCT206-1500 donanım sayfası](../../../../DONANIM/ZMCT206-1500/README.md).
- **Durum:** GitHub dosyaları güncellendiğinde kayıt tamamlanmış sayılır; bu commit derleme, OTA veya yeni runtime doğrulaması değildir. K=20,37 A/V deneysel kalır; nominal 10 A üzeri çalışma doğrulanmış değildir.


## 30. ZMCT116A — 98,60 Ω burden ve derleme düzeltmesi (2026-12-13)

- Kullanıcı, nominal 100 Ω burden direncini multimetreyle **98,60 Ω** ölçtüğünü bildirdi.
- ZMCT116A sekonder bağlantısı üretici pinout'una göre pin 1–2 arasındadır; pin 3–4 boş bırakılır.
- ZMCT116A firmware'inde katsayı **K=0.0 A/V** kalır. ZMCT206-1500 için kullanılan 20,37 A/V değeri ZMCT116A'ya taşınmaz.
- Her iki deney YAML'ında da ESPHome template sensor ID'leri pointer döndürdüğü için C++ çağrıları `.publish_state()` yerine `->publish_state()` biçimine düzeltildi. Ölçüm algoritması, ADS1115 register ayarı, örnekleme penceresi ve RMS hesabı değiştirilmedi.
- ZMCT116A donanım sayfasına gerçek burden ölçümü, pin bağlantısı ve teorik 2500:1 hesapları eklendi.
- **Doğrulama sınırı:** GitHub içerik güncellemesi yapıldı; ESPHome derlemesi, OTA yüklemesi ve yeni sensörün fiziksel RMS ölçümü henüz doğrulanmadı.


## 31. ZMCT206-1500 derleme teyidi ve ZMCT116A katsayı öncesi hazırlık (2026-12-13)

### ZMCT206-1500 — kullanıcı derleme teyidi
- Kullanıcı, önceki ZMCT206-1500 ESP32-C3 test YAML sürümünün derlendiğini açıkça teyit etti.
- İlgili dosya: [ZMCT206-1500 test YAML](KOD/ZMCT206-1500-ESP32-C3-TEST-0.1/esp32-c3-1.yaml).
- Donanım kaydı: [ZMCT206-1500](../../../../DONANIM/ZMCT206-1500/README.md).
- Ham derleme logu henüz arşivlenmedi; bu nedenle yalnız kullanıcı teyidi kaydedilmiştir. Derleme başarısı OTA, runtime veya ölçüm doğruluğu anlamına gelmez.

### ZMCT116A — açıklamalar sensöre uyarlandı
- Bağımsız [ZMCT116A test YAML](KOD/ZMCT116A-ESP32-C3-TEST-0.1/esp32-c3-1.yaml) başlık ve inline açıklamaları ZMCT116A'ya göre düzenlendi.
- Donanım tanımı: 2500:1; sekonder pin 1-2; pin 3-4 boş; nominal 100 Ω burden, kullanıcı ölçümü 98,60 Ω.
- ADS1115 ve RMS ölçüm algoritması değiştirilmedi; değişiklik açıklama/metin katmanıyla sınırlıdır.
- **K_ZMCT116A = 0.0 A/V** olarak kalır. ZMCT206-1500 için kullanılan 20,37 A/V aktarılmaz.
- Sonraki adım: ZMCT116A YAML'ını ayrıca derlemek, kontrollü yüklerde ham RMS ve örnekleme tanılarını kaydetmek; aynı anda PZEM/SCT referans akımını almak; çok noktalı eşleştirmeden ZMCT116A katsayısını hesaplamak.
- **Durum:** ZMCT206-1500 derlemesi kullanıcı tarafından teyit edildi. ZMCT116A için derleme, OTA, runtime ve katsayı kalibrasyonu henüz doğrulanmadı.


## 32. ZMCT116A — ilk derleme/OTA ve sıfır ham RMS runtime incelemesi (2026-12-13)

- Kullanıcı, ZMCT116A YAML'ın derlendiğini bildirdi ve aynı oturuma gerçek OTA/runtime logunu ekledi. Logda ESPHome 2026.11.3 firmware derleme zamanı 2026-12-13 00:45:34 +0300 görünür.
- ESP32-C3 rev0.4; cihaz 192.168.0.83 adresinde çözümlendi, API bağlantısı ve handshake başarılı.
- I²C SDA=GPIO5, SCL=GPIO6, 100 kHz; bus recovery başarılı; ADS1115 0x48 bulundu.
- Ölçüm döngüsü yaklaşık 200–203 ms; örnek sayısı 70–74; efektif hız yaklaşık 347–366 sample/s; I²C hata=0 ve timeout=0.
- **Kritik sonuç:** Görünen ölçüm satırlarında raw_min=0.000000 V, raw_max=0.000000 V, DC=0.000000 V ve AC_RMS=0.000000 V. Yazılım pencere kontrolleri geçtiği için VALID/ölçüm geçerliliği=1 yayınlıyor. Bu bayrak analog sinyal varlığını veya ölçüm doğruluğunu kanıtlamıyor.
- ZMCT116A Akım entity'sinin NAN olması K=0.0 A/V nedeniyle beklenen davranıştır. K kalibre edilmedi ve ZMCT206-1500 katsayısı aktarılmayacak.
- 0x48 I²C keşfi ADC analog girişlerinin doğru bağlandığını veya dönüşüm değerinin değiştiğini kanıtlamaz. Sensör arızası sonucu çıkarılmadı; yük/primer akımı ve A0/A1 analog bağlantı koşulları henüz logdan anlaşılamıyor.
- Sonraki adımlar: test anındaki yük/primer akımını doğrula; pin 1–2, 98,60 Ω burden ve boş pin 3–4 bağlantısını enerjisiz kontrol et; A0/A1 ile bias/koruma/ortak-mod koşullarını şema üzerinden doğrula; güvenli ölçümle diferansiyel sinyali kontrol et; gerekirse ADS1115 ham signed count değerlerini logla. Sıfırdan farklı ve tekrarlanabilir RMS görülmeden katsayı hesaplama.
- Rapor: [ZMCT116A ilk OTA/RMS logu ve yorumu](RAPOR/2026-12-13-ZMCT116A-ILK-OTA-RMS-LOGU.md).
- **Durum:** Derleme ve OTA/API runtime bağlantısı başarılı; I²C/ADS1115 adres keşfi başarılı; analog RMS ölçümü doğrulanmadı; kalibrasyon yapılmadı.


## 33. ZMCT206-1500 karşılaştırmalı sensör deneyinin tamamlanması ve kabulü (2026-12-13)

- **Kullanıcı kararı:** ZMCT206-1500 sensör deneyi tamamlandı; kullanıcı bu sensörü mevcut deney düzeneğinde **OK** olarak kabul etti.
- **Son kaynak CSV:** `history - 2026-12-13T011736.929.csv`; 2.650 satır; Türkiye yerel zamanı 01:13:00–01:17:35.
- **Ölçüm zinciri:** ZMCT206-1500 + 73,80 Ω ölçülmüş burden + ESP32-C3 rev0.4 + ADS1115 0x48; SDA GPIO5, SCL GPIO6; A0-A1 diferansiyel.
- **Referanslar:** PZEM akımı ve mevcut SCT013-030 ölçüm zincirinin SCT akımı.
- **Veri:** CSV'de 272 ZMCT ham RMS, 272 ZMCT akım, 27 PZEM akım güncellemesi ve 244 SCT akım kaydı bulunmaktadır.
- **Eşleştirme:** ZMCT RMS zamanına en fazla 600 ms uzaklıktaki SCT örneği; son PZEM akım/güç değeri en fazla 7 saniye ileri taşındı. Geçişler çıkarılarak düşük/orta/yüksek üç kararlı aralıkta 70 eşleşmiş üçlü kullanıldı.
- **Kararlı aralıklar:** yaklaşık 8,4–9,0 W (22 eşleşme), 46,6–47,2 W (27 eşleşme) ve 1.586–1.591 W (21 eşleşme). Kısa 3,86 A geçiş aralığı SCT saçılması yüksek olduğu için kalibrasyon setine alınmadı.
- **Bağımsız katsayı hesabı:** PZEM regresyonu 25,39846 A/V; SCT regresyonu 25,47747 A/V; iki referansın eşit ağırlıklı birleşik regresyonu **25,43797 A/V** (yaklaşık 25,44 A/V).
- **Çalışan firmware doğrulaması:** 271 zaman eşleşmiş ZMCT akım/ham RMS çiftinin oranı medyan olarak **25,469999 A/V** çıktı. Bu değer 25,47 A/V firmware katsayısını doğrular.
- **Kabul edilen katsayı:** **K_ZMCT206_1500_A_PER_V = 25.47f**. Bağımsız birleşik regresyonla fark yaklaşık %0,13 olduğu için 25,47 A/V korundu.
- **Kod:** [Deney klasöründeki ZMCT206-1500 YAML](KOD/ZMCT206-1500-ESP32-C3-TEST-0.1/esp32-c3-1.yaml); aynı içerik [donanım arşivinde](../../../../DONANIM/ZMCT206-1500/KOD/esp32-c3-1.yaml) saklandı.
- **Donanım kaydı:** [ZMCT206-1500 donanım sayfası](../../../../DONANIM/ZMCT206-1500/README.md).
- **Kalibrasyon / test raporu:** [PZEM-SCT son doğrulama ve deney kapanış raporu](RAPOR/2026-12-13-ZMCT206-1500-PZEM-SCT-SON-DOGRULAMA.md).
- **Yazılım kapsamı:** Yalnız K katsayısı ve açıklamalar güncellendi. ADS1115 okuma, 200 ms pencere, DC çıkarma ve AC RMS hesaplama algoritması korunmuştur.
- **Kabul sınırı:** Bu kabul ZMCT206-1500, 73,80 Ω burden ve mevcut analog ön uç/ADS1115 düzeni ile test edilen yük noktaları içindir. Test edilen fiziksel parçanın envanter kimliği -01 veya -02 olarak atanmadı.
- **Güncel MOD2-GRV003 açık deney listesi — yalnızca:**
  1. SCT013 100 A / 1 V sensörünün iki mevcut direnci sökülerek tek 390 Ω dirençle 5–6 A / 1 V hedefi için modifikasyonu ve fiziksel doğrulaması.
  2. İkinci SCT013 100 A / 1 V sensörünün iki mevcut direnci sökülerek tek 120 Ω dirençle 15 A / 1 V hedefi için modifikasyonu ve fiziksel doğrulaması.
- **Durum:** ZMCT206-1500 sensör deneyi TAMAMLANDI / OK. MOD2-GRV003 ana görevi yalnız yukarıdaki iki SCT013 fiziksel testi nedeniyle AÇIK.


## 2026-12-15 — SCT-05/06 adayı fiziksel direnç modifikasyonu bildirimi

- **Kullanıcı bildirimi:** Bir SCT013 100 A / 1 V sensör kartında mevcut 220 Ω (işaret: 2200) ve 22 Ω (işaret: 22R0) SMD dirençlerin söküldüğü ve yerlerine tek 390 Ω direnç takıldığı bildirildi.
- **Hedef konfigürasyon:** SCT-05/06, 5–6 A / 1 V.
- **Önceki fotoğraf:** 2026-12-15 tarihinde sohbette paylaşılan yakın plan fotoğrafta 2200 ve 22R0 işaretli iki eski direnç hâlâ kart üzerinde görünür. Bu nedenle fotoğraf modifikasyon öncesi görüntü olarak sınıflandırıldı; montaj sonrası kanıt değildir.
- **Kanıt durumu:** Fiziksel değişiklik kullanıcı beyanına dayalıdır. İşlem sonrası kart fotoğrafı, direnç ölçümü, lehim/pad kontrolü ve elektriksel çıkış ölçümü henüz arşivlenmedi.
- **Güvenlik ve test kapısı:** Primer akım uygulanmadan önce sekonder/burden yolunun sürekliliği ve bağlantı güvenliği enerjisiz durumda doğrulanmalı; CT sekonderi primer akım varken açık devre bırakılmamalıdır. Sonra uygun izolasyonlu ve kontrollü test düzeneğinde bilinen primer akımlarda sekonder Vrms ölçülmelidir.
- **Kabul durumu:** 5–6 A / 1 V hedefi henüz doğrulanmadı. Bu kayıt yalnızca fiziksel modifikasyonun kullanıcı tarafından bildirildiğini kaydeder; sensörün hedef aralıkta çalıştığı veya BERO ölçüm zincirine kabul edildiği anlamına gelmez.
- **Sonraki adım:** Modifikasyon sonrası kart fotoğrafını, enerjisiz direnç/continuity kontrolünü ve kontrollü akım basamaklarındaki primer referans akımı + sekonder Vrms sonuçlarını ekle.


## 2026-12-15 — SCT013 5A/1V düşük akım algılama deneyi KAPATILDI

- Kullanıcı, 390 Ω modifiye sensörle yaklaşık 0,030 A seviyesinde ölçüm alınmasını deneyin başarı ölçütü olarak belirledi; doğruluk/kalibrasyon aramadığını açıkça bildirdi.
- Home Assistant CSV'sinde BERO 5A/1V Irms entity'si 181 sayısal kayıt üretti; ortalama 0,027526 A, aralık 0,022342–0,032617 A, son kayıt 0,030662 A.
- Kullanıcının ayrıca bildirdiği pens ampermetre gözlemi yaklaşık 0,023 A'dır. CSV'de PZEM akımı yalnız bir kez güncellendiğinden referans kalibrasyonu yapılmadı.
- ESPHome 2026.11.3 logunda ESP32 rev3.1, API bağlantısı ve ölçüm döngüsü görüldü. İlk log kesitinde 5 VA no-load eşiği nedeniyle Irms=0,0000 A yayınlandı; daha sonraki HA CSV'si tekrarlı sıfırdan farklı akım kayıtları gösterdi.
- **Teknik karar:** Kullanıcı tanımlı düşük akım algılama kriteri sağlandı; 5A/1V prototip deneyi BAŞARILI/KAPALI. Katsayı değiştirilmedi; kalibrasyon ve doğruluk iddiası yoktur. 5–6 A / 1 V tam ölçek hedefi ayrıca doğrulanmış değildir.
- **Arşiv:** YAML, ham CSV, seçilmiş gerçek ESPHome log satırları ve yorumlu kapanış raporu MOD2-GRV003 KOD/LOG/RAPOR klasörlerine kaydedildi.
- **Kalan SCT işi:** 120 Ω ile 15 A / 1 V hedefli ikinci sensör deneyi.


## 2C. Yeni alt deney — SCT013 120 Ω / 15–16 A hedefli prototip (2026-12-16)

- **Durum:** AÇIK — yarın yapılacak fiziksel deney için plan oluşturuldu; henüz modifikasyon veya test yapılmadı.
- **Başlangıç sensörü:** SCT013 100 A / 1 V. Mevcut 220 Ω + 22 Ω dirençler sökülerek tek 120 Ω, 1206, ¼ W direnç takılması planlanıyor.
- **Hedef:** Yaklaşık 15–16 A kullanım aralığı adayı. Direnç oranından çıkan 16,25–19,5 A teorik kestirim, 390 Ω prototipin 5–6 A varsayımına dayanır; doğrulanmış sensör aralığı değildir.
- **Test yükü:** Ütü (rezistif yük); PZEM ve ZMCT206-1500 ile karşılaştırma.
- **Kontroller:** Düşükten yükseğe kademeli test; ADS1115 clipping/doyum, geçerlilik, örnek sayısı/SPS, I²C/timeout, burden/kart ısınması ve veri sürekliliği.
- **Güvenlik:** CT sekonderi primer akımı varken açık bırakılmayacak; tek yalıtılmış iletken kelepçelenecek; ADS1115 giriş sınırları aşılmayacak; şebeke tarafında uygun izolasyon/koruma kullanılacak.
- **YAML/kalibrasyon:** Deney öncesi mevcut çalışan YAML ve V1.6 katsayıları değiştirilmeyecek. Pin/bağlantı eşlemesi fiziksel olarak doğrulanmadan varsayılmayacak.
- **Ayrıntılı açılış planı:** [120 Ω SCT013 deney raporu](RAPOR/2026-12-16-SCT013-120R-15A-HEDEFLI-DENEY-ACILIS.md).


## 2C. Yeni deney planı — SCT akım aralıkları ve çok kanallı ADS1115 etkisi (2026-12-16)

- **Amaç:** 5A/1V, 15A/1V, 30A/1V ve 100A/1V SCT seçeneklerinin düşük yükteki davranışını karşılaştırmak; tek kanal, tek ADS1115 üzerinde iki MUX kanalı ve iki ayrı ADS1115 kullanılan düzenlerin etkisini ayrı ayrı ölçmek.
- **Kullanıcı hipotezi:** 5A hassasiyetinin BERO için zorunlu olmayabileceği; 30A/1V ile de düşük yüklerin okunabildiği düşünülüyor. Kullanıcının iki kanallı okumanın ölçümü bozabileceğine dair tereddüdü var. Bu yalnız test hipotezidir; bozulma henüz kanıtlanmadı.
- **Yük noktaları:** 25 W ve 100 W akkor ampul. 230 V varsayımıyla nominal akımlar sırasıyla yaklaşık 0,109 A ve 0,435 A; gerçek akım her koşuda PZEM ile kaydedilecek.
- **Sensör A/B:** Aynı ESP32 + ADS1115 + yazılım + PGA + SPS + RMS penceresiyle sensörler sırayla denenir; ham RMS, Irms, N, SPS, geçerlilik, clipping ve PZEM kaydedilir.
- **Kanal etkisi A/B/C:** (A) tek ADS1115 tek kanal baz çizgisi; (B) aynı ADS1115 üzerinde iki MUX kanalının dönüşümlü okunması; (C) aynı ESP32 üzerinde iki ayrı ADS1115 ile iki kanal. Bu üç konfigürasyon birbirine karıştırılmaz.
- **İzlenecek etkiler:** Kanal başına SPS ve N düşüşü, MUX settling, pencere aralığı, RMS saçılması, bias, zaman damgası farkı, geçerli pencere oranı, I2C hata/timeout ve clipping.
- **Karar ilkesi:** Korelasyon tek başına yeterli değildir. Bias, saçılma, örnekleme, geçerli pencere oranı ve zaman eşleşmesi birlikte değerlendirilir. Her kanalın kendi ölçüm zinciri ve kalibrasyonu ayrı tutulur.
- **Durum:** Plan depoya eklendi; fiziksel test, YAML, derleme, runtime ve CSV henüz yoktur. İki kanalın ölçümü bozduğu sonucu çıkarılmamıştır.
- **Ayrıntılı plan:** [SCT aralıkları ve çok kanallı ADS1115 karşılaştırma deneyi](RAPOR/2026-12-16-SCT-ARALIK-VE-COK-KANALLI-ADS1115-KARSILASTIRMA-DENEY-PLANI.md).


### 2D. İlk öncelikli A/B — aynı yükte tek ve çift 5A/1V sensör

- Kullanıcı önerisiyle ilk karşılaştırma 5A/1V aynı model iki SCT013 üzerinden yapılacak.
- **A1:** yalnız Sensör A + ADS1115-A; **B1:** yalnız Sensör B + ADS1115-B; **AB:** iki sensör ve iki ADS1115 aynı anda. Her aşamada aynı sabit yük ve PZEM referansı kullanılacak.
- İki CT aynı tek yalıtılmış primer iletkeni çevreleyecek; her sensörün sekonder/burden devresi ve ADC yolu ayrı olacak. Sekonderler birbirine bağlanmayacak.
- Her aşamada en az 120 pencere hedeflenecek. Her sensörün tekil baz çizgisi, çift çalışmadaki kendi kanal verisiyle karşılaştırılacak.
- Bu ilk test iki ayrı ADS1115'in birlikte çalışmasını inceler; tek ADS1115 MUX etkisi ayrı test olarak kalır.
- **Durum:** Deney tasarımına öncelik verildi; henüz fiziksel bağlantı veya ölçüm yok.



## 34. Öncelikli ilk MUX deneyi — tek ADS1115, iki adet 5A/1V SCT

Kullanıcı ilk fiziksel denemeyi tek ADS1115 üzerinde iki adet 5A/1V sensörle yapmayı netleştirdi:
- Sensörler fiziksel olarak SCT-5A-1 ve SCT-5A-2 diye etiketlenecek.
- SCT-5A-1, ADS1115 A0–A1 diferansiyel girişine; SCT-5A-2, A2–A3 diferansiyel girişine bağlanacak.
- Önce yalnız A0–A1, sonra yalnız A2–A3 tekil baz çizgisi alınacak; son aşamada iki kanal MUX üzerinden dönüşümlü okunacak.
- İki CT aynı tek yalıtılmış primer iletkeni ölçecek. Sekonder/burden devreleri birbirinden bağımsız olacak; CT sekonderleri birleştirilmeyecek.
- PZEM referans olacak; sabit yük ve aynı ADC/PGA/data-rate/RMS penceresi korunacak. Her aşama için en az 120 pencere hedeflenecek.
- Kanal başına SPS/N, MUX geçişi sonrası settling, RMS std/MAD, geçerli pencere oranı, clipping, I2C hata/timeout ve PZEM zaman eşleşmesi değerlendirilecek.
- Bu düzen tek ADS1115 / iki MUX kanalıdır; iki ayrı ADS1115 A/B deneyi ayrı sonraki aşama olarak korunur.
- **Durum:** Yalnız plan kaydedildi. Fiziksel bağlantı, YAML, derleme/yükleme, gerçek log ve CSV henüz yok; sonuç/başarı iddiası yok.
- Ayrıntı: [2026-12-16 SCT aralıkları ve çok kanallı ADS1115 deney planı](RAPOR/2026-12-16-SCT-ARALIK-VE-COK-KANALLI-ADS1115-KARSILASTIRMA-DENEY-PLANI.md).



## 35. Eksik deney — 5A/1V SCT ütü yükünde ölçüm vermeme ve ADS1115 sınırı

Kullanıcının önceki gözleminde 5A/1V hedefli SCT013 ütü yükünde BERO'ya geçerli ölçüm vermemiştir. Yeni multimetreyle bu durum araştırılacak:
- PZEM ile gerçek primer akımı kaydedilecek.
- Burden bağlıyken SCT jack AC çıkışı ölçülecek.
- ADS1115 ham diferansiyel min/max/RMS, PGA, besleme, data-rate, N/SPS, clipping ve I2C hata/timeout izlenecek.
- Geçersiz ölçümün ADC doyumu, yazılım geçerlilik kontrolü, örnek sayısı veya bağlantı kaynaklı olup olmadığı ayrıştırılacak.
- PGA aralığının aşılması ile ADS1115 pinlerinin mutlak giriş sınırları ayrı kavramlar olarak ele alınacak.
- **Durum:** Plan aşamasında; gerçek ölçüm, YAML, derleme/yükleme, log ve CSV yok. ADC sınırı aşımı henüz kanıtlanmadı.
- Ayrıntı: [SCT aralıkları ve çok kanallı ADS1115 deney planı](RAPOR/2026-12-16-SCT-ARALIK-VE-COK-KANALLI-ADS1115-KARSILASTIRMA-DENEY-PLANI.md).



### 35A. Ütü testinde UNI-T multimetre ile doğrudan jack ölçümü

Kullanıcı, üçüncü deneyde yeni UNI-T multimetrenin doğrudan kullanılmasını netleştirdi. SCT jack çıkışındaki AC gerilimi, BERO/ADS1115 ham verisiyle aynı ütü yükü koşulunda karşılaştırılacak. Kullanıcının beklentisi, 390 Ω burden ile 5A/1V hedefli prototipin ütü yükünde 1 V AC RMS üzerinde çıkış verebileceği yönündedir; bu bir hipotezdir, ölçüm sonucu değildir. UNI-T'nin AC V kademesi, true-RMS/frekans özellikleri ve uygun CAT sınıfı doğrulanacak. CT burden yolu akım varken açık bırakılmayacak. Henüz fiziksel ölçüm/log/CSV yoktur.


## 34. Deney kapanışı — SCT013 5A/1V ve 15A/1V / ADS1115 aralık karakterizasyonu

- **Kapanış tarihi:** 2026-12-28
- **Karar:** Kullanıcının açık talimatıyla MOD2-GRV003 KAPATILDI.
- **Deneyin asıl amacı:** 5A/1V sensörün yüksek akımda BERO/ADS1115 üzerinden neden geçerli okuma üretmediğini açıklamak ve 15A/1V sensörle karşılaştırmaktı.
- **Sonuç:** Aynı akımda iki sensörün UT61E+ ile ölçülen AC RMS çıkış oranı nominal yaklaşık 3:1 beklentisiyle uyumludur. 13,90 A'da 5A sensör 2,240 V RMS, 15A sensör 0,751 V RMS üretmiştir. Sinüs varsayımıyla 5A sensörün tahmini tepe değeri 3,168 V olup mevcut ±2,048 V diferansiyel PGA aralığını aşar; 15A sensörün tahmini tepe değeri 1,062 V'tur. Bu, 5A sensörün yüksek akımda okunmamasını açıklayan güçlü teknik gerekçedir.
- **Düşük yük sonucu:** Kullanıcı, yaklaşık 10 W civarında her iki sensörün de ADS1115 üzerinden doğru okunduğunu bildirmiştir. Bu bilgi kullanıcı gözlemi olarak korunur; ham ADC CSV/runtime logu ile yeniden doğrulanmış değildir.
- **Kapanış gerekçesi:** Deneyin karar üretme amacı karşılanmıştır. Hobi karakterizasyonu kapsamında ek laboratuvar kanıtı istenmeden çalışma kapatılmıştır.
- **Kapsam dışı / yapılmadı:** Ham ADS1115 count/min-max ile clipping'in doğrudan gösterilmesi, A0/A1 pinlerinin GND'ye göre ayrı dalga biçimi/güvenlik kontrolü ve gerçek runtime log/CSV üretimi yapılmamıştır. Bunlar kapanışı engellemez; ihtiyaç doğarsa yeni görev olarak açılır.
- **Teknik sınır:** Bu kapanış, 5A sensörün nominal sınır üstü sürekli kullanımını onaylamaz; yeni kalibrasyon katsayısı veya firmware/YAML değişikliği de içermez. 15A sensörün ana aday olması tasarım yönelimi olarak korunur, nihai kalibrasyon sertifikası değildir.
- **Ayrıntılı ölçüm raporu:** [2026-12-28 SCT013 5A/15A UT61E+ ve ADS1115 aralık raporu](RAPOR/2026-12-28-SCT013-5A-15A-UT61E-ADS1115-ARALIK-VE-TECRUBE-RAPORU.md).
