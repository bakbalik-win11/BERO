# Modül 5 – Ana Pano – Tarihçe

Bu dosya modülün görevleri boyunca edinilen tecrübeyi ve gelişim sürecini kronolojik olarak kaydeder.

## Kayıt standardı

Her kayıt aşağıdaki bilgileri içermelidir:

- **Tarih:**
- **Görev kimliği:**
- **Çalışma / deneme:**
- **Gözlenen sonuç:**
- **Edinilen tecrübe:**
- **Teknik karar:**
- **İlgili kayıtlar:** YAML sürümü, LOG ve RAPOR yolları

Başarısız, sonuçsuz veya henüz doğrulanmamış çalışmalar da kaydedilir. Sonuçlar olduğundan başarılı veya doğrulanmış gösterilmez. **Tarihçe, test loglarının veya raporların kopyası değildir.** Log ve raporların ne gösterdiğini, bunlardan ne öğrenildiğini ve hangi teknik sonuca/karara ulaşıldığını özetler. Ham loglar ve ayrıntılı raporlar kendi sürüm klasörlerinde korunur; tarihçe ilgili kayıtlara referans verir.

---

## 2026-11-30 — MOD5-GRV001 açılışı ve mimari V1.0

- **Görev kimliği:** MOD5-GRV001
- **Çalışma / deneme:** BERO Enerji Ölçer için ESP32-P4, RN130424 gerilim trafosu, SCT013 akım sensörü, analog ön uç, ADC, yazılım katmanları ve haberleşme ayrımı tanımlandı.
- **Gözlenen sonuç:** Bu kayıt mimari kararıdır; donanım testi, kod derlemesi veya ölçüm sonucu değildir.
- **Edinilen tecrübe:** Önceki ZMPT101B çalışmasının açık gerilim/genlik sorunları, MOD5'in yeni ürün mimarisine doğrudan deney sonucu olarak taşınmamalıdır. RN trafonun tam VA değeri ve pinleri de fiziksel ürün/datasheet üzerinden doğrulanmalıdır; eldeki notlarda 2 VA ve 20 VA çelişkisi vardır.
- **Teknik karar:** İlk gerilim algılama yolu RN130424 olacaktır. İlk geliştirme ekransız ESP32-P4 üzerinde yürütülür; PREBERO'da Wi-Fi/Home Assistant, BERO saha mimarisinde RS485 kullanılır. İlk aşamada dalga şekli okuma, iki ZMPT101B ile çift kanal karşılaştırması ve PF hesabı yapılmaz. ZMPT101B, MOD2-GRV002 kapsamında korunur; MOD5'te ileride ayrı karar ile değerlendirilebilir.
- **İlgili kayıtlar:** [MOD5-GRV001 görev tanımı](GOREVLER/MOD5-GRV001/GOREV.md), [Mimari V1.0](GOREVLER/MOD5-GRV001/MIMARI-V1.0.md)
- **Durum:** TASARIM KARARI — donanım doğrulaması, firmware ve fiziksel test başlamadı.


## 2026-11-30 — MOD5-GRV001 osiloskop deney kolu ve trafo etiketinin doğrulanması

- **Görev kimliği:** MOD5-GRV001
- **Çalışma / deneme:** Kullanıcı RN trafo etiketinin fotoğrafını paylaştı; ayrıca FNIRSI 2D15P ile gerilim ve SCT013 akım dalgalarını iki kanalda gözlemleme, osiloskop kullanımını öğrenme ve yük davranışını inceleme amacı netleştirildi.
- **Gözlenen sonuç:** Fotoğrafta EL-KOM RN130024, EI30/15.5, 2 VA, primer 230 VAC 50/60 Hz ve sekonder 0–12 VAC okunuyor. Bu, önceki RN130424 / 20 VA ürün sayfası tanımıyla çelişiyor; fiziksel etiket esas alınarak kayıt düzeltildi. Henüz osiloskop ölçümü yapılmadı.
- **Edinilen tecrübe:** 2 VA trafo bu kullanımda yük beslemek için değil, izole düşük gerilimli temsil sinyalini osiloskopta gözlemek içindir. Ölçüm ön ucunun trafoya yükü düşük tutulacaktır. SCT013 sinyalinin daha önce temiz/kararlı görünmemesi sensör arızası kanıtı değildir; trigger, coupling, prob katsayısı, giriş referansı, sinyal seviyesi ve cihaz gürültüsü ayrı ayrı incelenmelidir.
- **Teknik karar:** FNIRSI deneyi üç aşamalı yürütülecek: (A) yalnız trafo CH1 ve trigger/ölçek öğrenimi; (B) yalnız SCT013 CH1/CH2 ve sinyal kararlılığı; (C) güvenlik/toprak referansları doğrulandıktan sonra CH1 gerilim + CH2 akım. Önce dalgaların kararlı ve tekrarlanabilir gözlenmesi hedeflenir. Faz ilişkisi gözlemi gerçek PF sayılmaz; True PF için zaman eşlemeli örneklerden aktif güç ve RMS hesabı gerekir.
- **İlgili kayıtlar:** [MOD5 osiloskop deney planı](GOREVLER/MOD5-GRV001/DENEY-PLANI-OSILOSKOP-V1.0.md), [MOD5 mimari](GOREVLER/MOD5-GRV001/MIMARI-V1.0.md), [MOD5 görev](GOREVLER/MOD5-GRV001/GOREV.md).
- **Güvenlik notu:** Şebeke primeri osiloskopa doğrudan bağlanmaz. FNIRSI'nin bataryalı olması kanal izolasyonunu kanıtlamaz; kanal ground topolojisi, prob ve SCT/trafo referansları doğrulanmadan iki kanal birlikte bağlanmaz.
- **Kanıt durumu:** Fotoğrafla trafo etiketi bilgisi doğrulandı; osiloskop dalga görüntüsü, ölçüm logu, faz sonucu veya PF sonucu henüz yoktur.


## 2026-12-02 — ESP32D2 RN/SCT DS-0.2 runtime ve RN-only karar

- **Görev kimliği:** MOD5-GRV001.
- **Çalışma / deneme:** ESP32D2 + tek ADS1115 0x48 üzerinde RN A2-GND gerilim ve SCT A0-A1 diferansiyel akım kanalları ardışık okundu.
- **Gözlenen sonuç:** 238 pencerenin 237'si geçerli; bir pencerede 3 I2C hatası ve NaN oluştu, sonraki pencerede ölçüm düzeldi. Kanal başına yaklaşık 212–244 SPS, 200 ms pencerede yaklaşık 47 örnek görüldü. Yüksüz bölümde SCT sıfır; sabit yükten sonra iki ayrı sıfır-olmayan RMS/akım seviyesi gözlendi.
- **Ek gerilim değerlendirmesi:** Kullanıcının ilettiği 229 eşleşmeli analizde BERO ortalaması 234.77 V, PZEM ortalaması 234.67 V verilmiştir. BERO 200 ms pencere değerlerinin standart sapması 2.33 V; PZEM'in daha seyrek/ortalama yayınında 0.34 V; eşleşmiş farkın standart sapması yaklaşık 2.31 V olarak raporlanmıştır. Örnekleme pencereleri ve PZEM'in ortalama davranışı farklı olduğundan bu fark doğrudan donanım kararsızlığı diye yorumlanmaz. Kullanıcı, gerilim yolunun kendi çalışma koşulunda kararlı olduğunu ve gözlenen farkın PZEM'in ortalama yayın davranışıyla ilişkili olabileceğini belirtti.
- **Edinilen tecrübe:** İki kanallı MUX taramasında kanal başına yaklaşık 235 SPS, 200 ms'de yaklaşık 47 örnek ve 50 Hz'de yaklaşık 4.7 örnek/periyot görülüyor. Daha fazla örnek almak, RMS kestirimini ve örnekleme fazına duyarlılığı iyileştirmek için makul bir optimizasyondur. Kodda tek callback içinde status/config ve conversion okumaları peş peşe yapılabildiği için I2C işlem bütçesi ayrıca ayrıştırılmalıdır.
- **Teknik karar:** DS-0.3A RN-only deneyi gerilim kararsızlığı varsayımıyla değil, tek kanalın sağlayacağı örnekleme hızını ve I2C zaman maliyetini belirlemek için yapılacak. Ardından çift kanal geri açılarak örnek hızı ve kayıt kalitesi karşılaştırılacak. Akım kalibrasyonu, PZEM ile aynı sabit yükte veri eşleştirmesiyle; P/W/PF ise zaman damgalı V-I örnekleriyle ilerleyecek.
- **İlgili kayıtlar:** [DS-0.2 YAML](GOREVLER/MOD5-GRV001/KOD/DS-0.2/esp32d2.yaml), [runtime log örneği](GOREVLER/MOD5-GRV001/LOG/DS-0.2/2026-12-02-ESP32D2-RN-SCT-RUNTIME-ORNEGI.txt), [yorumlu runtime raporu](GOREVLER/MOD5-GRV001/RAPOR/DS-0.2/2026-12-02-ESP32D2-RN-SCT-ILK-CALISMA-RAPORU.md), [DS-0.3A RN-only ve güç/PF planı](GOREVLER/MOD5-GRV001/RAPOR/2026-12-02-DS-0.3A-RN-ONLY-VE-GUC-PF-PLANI.md).


## 2026-12-02 — MOD5-GRV001 DS-0.3A RN-only örnekleme basamağı

- **Tarih:** 2026-12-02
- **Görev kimliği:** MOD5-GRV001
- **Çalışma / deneme:** DS-0.2 iki-kanal runtime kaydının ardından yalnız RN gerilim kanalını ölçmek üzere DS-0.3A continuous ADS1115 kodu ve aşamalı deney planı depoya eklendi.
- **Neden / amaç:** DS-0.2'de kanal başına yaklaşık 212–244 SPS ve 200 ms pencerede yaklaşık 47 örnek gözlendi. SCT/MUX taraması ayrılarak RN kanalının gerçek register-okuma hızı ile RMS davranışı ölçülecek. Önceki BERO/PZEM saçılma farkı farklı yayın/pencere zamanları nedeniyle tek başına kararsızlık kanıtı sayılmayacak.
- **Gözlenen sonuç:** Bu kayıt yalnız kod ve deney planı ekleme işlemidir. DS-0.3A henüz derlenmedi, cihaza yüklenmedi ve runtime verisi üretmedi.
- **Edinilen tecrübe:** ADS1115'in 860 SPS data-rate ayarı, yazılımın efektif register-okuma SPS değeri değildir. DS-0.3A'da 2 ms nominal scheduler ve tamamlanmış register okumalarının gerçek zaman farkı ayrı raporlanmalıdır. 200 ms ham RMS korunmalı; son 5/25 pencerenin medyan/MAD değerleri ek istatistik olarak ele alınmalıdır.
- **Teknik karar:** Önce compile → boot/I2C kontrolü → RN-only temel kayıt → sabit yük kaydı → DS-0.2/PZEM zaman eşlemeli değerlendirme sırası izlenecek. SCT, akım kalibrasyonu, güç ve PF bu geçiş kapısına alınmayacak.
- **İlgili kayıtlar:** [DS-0.3A YAML](GOREVLER/MOD5-GRV001/KOD/DS-0.3A/esp32d2.yaml); [DS-0.3A deney planı](GOREVLER/MOD5-GRV001/RAPOR/DS-0.3A/2026-12-02-DS-0.3A-RN-ONLY-DENEY-PLANI.md); [MOD5-GRV001 görev kaydı](GOREVLER/MOD5-GRV001/GOREV.md); [DS-0.2 runtime raporu](GOREVLER/MOD5-GRV001/RAPOR/DS-0.2/2026-12-02-ESP32D2-RN-SCT-ILK-CALISMA-RAPORU.md).

## 2026-12-02 — DS-0.3A pencere periyodu ve okuma hızı düzeltmesi

- **Neden:** İlk DS-0.3A kaynak sürümünde 200 ms ölçüm penceresi her 1 saniyede bir başlatılıyordu. Bu düzende son 5/25 pencere yaklaşık 5/25 saniyeyi kapsar; hedeflenen yaklaşık 1/5 saniyelik geçmişi vermez.
- **Düzeltme:** `WINDOW_PERIOD_US` 1.000.000 µs değerinden 200.000 µs değerine alındı. `WINDOW_US` 200.000 µs olarak korundu. Yeni pencere başlangıçları nominal olarak 200 ms aralıklıdır; gerçek aralık yeni `START_DT` log alanı ve `BERO RN Pencere Baslangic Araligi` diagnostic sensörüyle ölçülür. Böylece son 5 pencere yaklaşık 1 saniyeyi, son 25 pencere yaklaşık 5 saniyeyi kapsar.
- **Okuma hızı terminolojisi:** 860 SPS ADS1115'in seçilen iç conversion data-rate ayarıdır. `READ_SPS` ise ESP32'nin conversion register'ını başarılı okuma hızıdır; ADC iç dönüşüm hızı olarak yorumlanmaz. Log alanı `READ_SPS`, HA diagnostic sensörü `BERO RN Efektif Register Okuma Hizi` olarak adlandırıldı.
- **Gözlenen sonuç:** Bu değişiklik kod ve belge düzeltmesidir. Derleme, cihaza yükleme ve runtime doğrulaması henüz yapılmadı.
- **İlgili kayıtlar:** [Güncel DS-0.3A YAML](GOREVLER/MOD5-GRV001/KOD/DS-0.3A/esp32d2.yaml); [güncel deney planı](GOREVLER/MOD5-GRV001/RAPOR/DS-0.3A/2026-12-02-DS-0.3A-RN-ONLY-DENEY-PLANI.md).


## 2026-12-02 — DS-0.3A ilk derleme hatası ve C++ kaynak düzeltmesi

- **Tarih:** 2026-12-02
- **Görev kimliği:** MOD5-GRV001 / DS-0.3A
- **Çalışma / deneme:** Kullanıcının ESPHome 2026.11.1 ve ESP-IDF 5.5.6 ile yaptığı ilk derleme denemesi.
- **Gözlenen sonuç:** C++ derlemesi `main.cpp.obj` aşamasında durdu. Global `isfinite()` sembolü bulunamadı; toolchain `std::isfinite` kullanımını önerdi. Firmware yüklemesi veya cihaz runtime'ı başlamadı.
- **Edinilen tecrübe:** ESPHome lambda C++ kodunda finite kontrolü kullanılan toolchain bağlamında `std::isfinite()` olarak açıkça nitelendirilmelidir.
- **Teknik karar:** DS-0.3A YAML içindeki sekiz finite kontrolü `std::isfinite()` yapıldı. Güncel kaynak GitHub'dan geri okunarak doğrulandı. 200 ms ölçüm / 200 ms nominal başlangıç ritmi ve 5/25 pencere süreleri değişmedi; `READ_SPS` ile `START_DT` açıkça ayrıldı.
- **Kanıt sınırı:** Kaynak düzeltmesi doğrulandı. İkinci derleme, yükleme ve runtime henüz yapılmadı; başarılı sayılmaz.
- **İlgili kayıtlar:** [DS-0.3A YAML](GOREVLER/MOD5-GRV001/KOD/DS-0.3A/esp32d2.yaml); [başarısız derleme logu ve yorum](GOREVLER/MOD5-GRV001/LOG/DS-0.3A/2026-12-02-DS-0.3A-COMPILE-FAIL-ISFINITE.txt); [deney planı](GOREVLER/MOD5-GRV001/RAPOR/DS-0.3A/2026-12-02-DS-0.3A-RN-ONLY-DENEY-PLANI.md).


## 2026-12-02 — MOD5-GRV001 DS-0.3B ilk başarılı RN-only runtime

DS-0.3B `esp32d2.yaml`, ESPHome 2026.11.1 firmware'iyle ESP32D2'de çalıştırıldı. OTA/API bağlantısı ve başarılı handshake loglandı. 58 RN-only ölçüm penceresinin tamamında `VALID=1`, `I2C_ERR=0`; pencere örnek sayısı 68–73 (ortalama 71.07), efektif conversion-register okuma hızı 340.0–361.7 read/s (ortalama 354.58), 200 ms pencere süresi 0.200–0.202 s aralığındadır. Ham AC RMS ortalaması 0.165013 V; ölçeklenmiş şebeke gerilimi ortalaması 234.38 V olarak loglanmıştır.

Bu kayıt yaklaşık 11.7 saniye/58 pencere olduğu için ilk runtime smoke testidir; 120 pencere hedefi, uzun süreli kararlılık ve PZEM/DMM kalibrasyonu tamamlanmış değildir. DS-0.3B log formatında `START_DT` yoktur; gerçek ardışık pencere başlangıç aralığı ayrı telemetry alanıyla doğrulanmamıştır. 860 SPS ADS1115 iç conversion data-rate ayarıdır; logdaki SPS başarılı ESP32 register-okuma hızıdır. SCT/aktif güç/PF bu test kapsamında değildir.

Kaynak: [DS-0.3B YAML](GOREVLER/MOD5-GRV001/KOD/DS-0.3B/esp32d2.yaml); [ham OTA/runtime logu](GOREVLER/MOD5-GRV001/LOG/DS-0.3B/2026-12-02-ESP32D2-DS-0.3B-RN-ONLY-RUNTIME-OTA.txt); [yorumlu runtime raporu](GOREVLER/MOD5-GRV001/RAPOR/DS-0.3B/2026-12-02-DS-0.3B-RN-ONLY-RUNTIME-RAPORU.md).


## 2026-12-02 — history (78).csv ile DS-0.2 / DS-0.3B öncesi-sonrası karşılaştırması

- **Çalışma:** Home Assistant history (78) içindeki BERO 200 ms gerilim kayıtları, bir saniyelik dilimlerde ortalanarak DS-0.2 ve DS-0.3B dönemleri karşılaştırıldı. Geçiş, ilk yeni DS-0.3B BERO örneği olan 05:16:30.041 yerel saat üzerinden ayrıldı.
- **Gözlenen sonuç:** BERO 1 s özetlerinin std sapması 2.097 V → 0.662 V (yaklaşık %68.4 azalma); BERO ortalaması 234.686 V → 234.271 V; PZEM ortalaması 234.613 V → 234.217 V. Efektif register okuma hızı medyanı 238.05 → 354.57 read/s; örnek sayısı medyanı 48 → 71.
- **Rolling veriler:** DS-0.3B'de son 5 pencere medyan serisinin std sapması 0.702 V; son 25 pencere medyan serisinin std sapması 0.328 V. Ortalama değerler 234.280 V ve 234.294 V'tur.
- **Sınırlama:** 47 ms maksimum okuma aralığı görüldü; her register okumasının yeni conversion sonucu olduğu doğrulanmadı. PZEM state update medyan aralığı yaklaşık 5.001 s; bu iç ortalama penceresi değildir. BERO/PZEM ortalama yakınlığı kalibrasyon doğruluğu kanıtı sayılmaz.
- **Teknik karar:** DS-0.3B, örnekleme yoğunluğu ve 1 saniyelik ortalama serisinin saçılması bakımından olumlu sonuç verdi. Ham 200 ms gerilim, son 5 medyan, son 25 medyan ve PZEM ayrı seriler halinde izlenecek. 47 ms okuma aralığı ve I2C/validity alanları sonraki uzun kayıtta izlenecek.
- **Veri gizliliği:** Ham history CSV GitHub'a kopyalanmadı; yalnızca toplu türetilmiş sayısal özet ve yöntem kaydedildi.
- **Ayrıntı:** [history (78) önce/sonra analiz raporu](GOREVLER/MOD5-GRV001/RAPOR/DS-0.3B/2026-12-02-HISTORY-78-1S-ONCESI-SONRASI-ANALIZI.md).
