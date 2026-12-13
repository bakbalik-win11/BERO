# ZMCT116A — akım trafosu donanım kaydı

## Kimlik ve envanter

- **Bileşen:** ZEMING ZMCT116A PCB montajlı akım trafosu.
- **Adet:** 4 adet (önceki envanter 2 + yeni sipariş 2).
- **Stok durumu:** Önceki 2 adet mevcut/elde olarak bildirilmişti; yeni 2 adet sipariş satırı ayrıca bildirildi. Yeni siparişin teslimi doğrulanmadı.
- **Envanter kimlikleri:** ZMCT116A-01 ve ZMCT116A-02.
- **Montaj:** THT, 4 pinli PCB montaj.
- **Kullanım amacı:** BERO akım ölçüm zincirinde alternatif akım trafosu olarak ham sekonder sinyal karakterizasyonu ve mevcut SCT tabanlı ölçüm zinciriyle karşılaştırma.
- **Üretici:** Qingxian Zeming Langxi Electronic Devices Co., Ltd. (ZEMING).

> Adet bilgisi kullanıcı bildirimiyle kaydedilmiştir. İki parçanın fiziksel teslimi, üst işaretlemesi ve pin yönü fotoğraf/ölçümle ayrıca doğrulanmalıdır.

## Tedarikçi kaydı — Direnc.net

Kullanıcının paylaştığı bağlantı ZMCT116A ürün sayfasıdır:

- **Tedarikçi:** Direnc.net
- **Tedarikçi stok kodu / barkod:** DSTK6007
- **Marka / menşei alanı:** Zeming
- **Primer nominal akım:** 5 A
- **Sekonder nominal akım:** 2 mA
- **Dönüşüm oranı:** 2500:1
- **Doğrusal aralık:** 100 Ω örnekleme direnciyle 0–70 A
- **İzolasyon gerilimi:** 4500 V
- **Montaj:** THT
- **Ürün sayfası:** https://www.direnc.net/zmct116a-akim-trafosu

**Sıcaklık verisi notu:** Direnc.net ürün sayfası −40 °C … +70 °C aralığını listelerken ZEMING üretici veri sayfası −40 °C … +85 °C belirtmektedir. Bu fark çözülmüş kabul edilmemiştir. Fiziksel parçayla eşleşen üretici revizyonu veya tedarikçi teyidi bulunana kadar tasarım sınırı olarak daha geniş sıcaklık aralığı varsayılmamalıdır.

## Üretici veri sayfasından teknik bilgiler

| Özellik | Veri sayfası bilgisi |
|---|---|
| Dönüşüm oranı | 2500:1 |
| Nominal sekonder akımı | 5 A primer akımda 2 mA |
| Doğrusal ölçüm aralığı | 100 Ω örnekleme direnciyle 0–70 A olarak belirtilmiş |
| Faz hata değeri | 1 A giriş ve 100 Ω örnekleme direnci koşulunda ≤20 yay dakikası |
| Doğrusallık | Veri sayfasında %0,1 (5%dot–120%dot koşuluyla) |
| İzolasyon gerilimi | 4500 V |
| Çalışma sıcaklığı | −40 °C … +85 °C |
| Mekanik | Epoksi gövde, PCB montaj, 4 pin |

Veri sayfası ZMCT116A sekonder çıkışını 1 ve 2 numaralı pinlerde tanımlar. 3 ve 4 numaralı pinler boş bırakılmıştır; boş pinler GND'ye bağlanmamalıdır. Primer ölçülecek iletkenin gövde deliğinden geçirilmesiyle oluşur.

## Pin ve polarite bilgisi

- Sekonder uçlar: pin 1 ve pin 2.
- Boş pinler: pin 3 ve pin 4; veri sayfası bu pinlerin boş bırakılmasını ve toprağa bağlanmamasını belirtir.
- Veri sayfası alt görünüş çiziminde 1* ve 4 aynı polarite işareti taşır. Pin numarası ve gövde yönü, gerçek parçanın çizimle eşleştirilmesiyle doğrulanmalıdır.
- Primer: ölçülecek iletken gövde deliğinden geçirilir; primer akım yönü ve sekonder polaritesi faz işaretinin yorumlanması için kaydedilmelidir.

## Örnekleme direnci ve BERO bağlantı sınırları

Üretici tipik kullanım devresinde sekonder için harici örnekleme (burden) direnci gösterir. Veri sayfasındaki bağıntı: U = (I / 2500) × R. 100 Ω örnekleme direnci, 5 A primer akımda yaklaşık 0,2 V sekonder gerilim üretir (ideal oran hesabı). Bu hesap devre toleranslarını ve gerçek dalga biçimini kapsamaz.

**Önemli:** Üretici dokümanı sekonder için örnekleme direnci kullanan devre gösterir; bu envanter kaydı breakout üzerinde dahili burden direnci bulunduğunu varsaymaz. Sekonder bağlantısı ADS1115'e doğrudan yapılmamalıdır. Önce sekonder yükleme/burden gereksinimi, giriş gerilim aralığı, bias/koruma devresi ve ADC ortak-mod koşulları belirlenmelidir. Primerden akım geçerken sekonderi açık devre bırakma.

BERO deneyinden önce üretici pinout'u gerçek parçayla eşleştirilmeli, uygun ve güvenli örnekleme devresi kurulmalı, akım sınırlı/izole test düzeneğinde ham sekonder dalga biçimi ölçülmelidir. ADS1115 bağlantı uyumluluğu ayrıca doğrulanacaktır.

## Deney önceliği — MOD2-GRV003 Deney 1

ZMCT116A, MOD2-GRV003 kapsamındaki ZMCT sensörleri arasında **ilk fiziksel deney** olarak planlanmıştır. İlk örnek olarak ZMCT116A-01 kullanılacaktır; ZMCT116A-02 yedek/karşılaştırma örneği olarak korunacaktır. Bu öncelik bir plan kararıdır; fiziksel testin yapıldığını veya sensörün çalıştığının doğrulandığını göstermez.

İlk deney kaydı ve adımlar: [MOD2-GRV003 — Deney 1: ZMCT116A](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md).

## BERO deney bağlantısı

Bu sensör MOD2-GRV003 karşılaştırmalı sensör deneyi kapsamına daha önce alınmıştır. Deney amacı, ZMCT116A ham çıkış davranışını mevcut BERO kodu ve ADS1115 ölçüm zincirinde güvenli analog ön koşullandırma sonrasında incelemek ve SCT tabanlı ölçümle karşılaştırmaktır. Deneyin açılmış olması fiziksel bağlantı veya testin tamamlandığı anlamına gelmez.

İlgili görev: [MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md)

## Kabul ve karakterizasyon kaydı

| Kimlik | Fiziksel pinout kontrolü | Sekonder burden doğrulaması | Ham sinyal testi | ADS1115 uyumluluğu | BERO karşılaştırması |
|---|---|---|---|---|---|
| ZMCT116A-01 | Bekliyor | Bekliyor | Yapılmadı | Bekliyor | Yapılmadı |
| ZMCT116A-02 | Bekliyor | Bekliyor | Yapılmadı | Bekliyor | Yapılmadı |

Her sensör ayrı kimlikle test edilmelidir. Kayıtlarda primer referans akımı, burden değeri/toleransı, sekonder RMS gerilimi/akımı, frekans, faz ilişkisi, ölçüm cihazı, örnekleme devresi ve gerçek ESPHome logları saklanmalıdır. Katsayı veya nihai YAML, tekrarlı ölçüm ve doğrulama olmadan FINAL olarak işaretlenmemelidir.

## Üretici ve tedarikçi kaynakları

- [Direnc.net — ZMCT116A ürün sayfası, stok kodu DSTK6007](https://www.direnc.net/zmct116a-akim-trafosu)

- [ZEMING — ZMCT116A ürün sayfası ve üretici veri sayfası](https://www.micro-transformer.com/pcb-mounting-current-transformer-zmct116a.html)
- [ZMCT116A veri sayfası PDF](https://cdn.ozdisan.com/ETicaret_Dosya/473374_743918.pdf)

**Kayıt sınırı:** Teknik değerler üretici dokümanından alınmıştır. İki adet stok bilgisi kullanıcı bildirimidir. Fiziksel pin doğrulaması, burden devresi, ADS1115 uyumluluğu ve BERO ölçüm performansı henüz test edilmemiştir.

## MOD2-GRV003 — ZMCT116A deney bağlantısı ve burden ölçümü (2026-12-13)

### Deneyde kullanılacak fiziksel bağlantı

- Sensör: ZMCT116A.
- Sekonder uçlar: üretici veri sayfasına göre pin 1 ve pin 2.
- Pin 3 ve pin 4: boş bırakılır; GND'ye bağlanmaz.
- Burden: karttaki nominal 100 Ω direnç; kullanıcı multimetreyle gerçek değerini **98,60 Ω** ölçtüğünü bildirdi.
- Burden, sekonder pin 1 ve pin 2 arasına bağlanacaktır.
- Bu kayıt, burden'ın ölçülen direnç değerini belgelendirir; ADS1115 girişine doğrudan bağlantının güvenli olduğunu tek başına onaylamaz. Bias, koruma, ortak-mod ve mutlak giriş sınırları devre üzerinden ayrıca doğrulanmalıdır.
- Primer akım varken sekonder açık devre bırakılmaz.

### Teorik referans hesabı

Üretici dönüşüm oranı 2500:1 ve ölçülen burden 98,60 Ω kabul edilirse:

- 1 A primer akım → 0,4 mA sekonder → yaklaşık 39,44 mV RMS burden gerilimi.
- 5 A primer akım → 2 mA sekonder → yaklaşık 197,2 mV RMS burden gerilimi.

Bunlar ideal oran hesabıdır; gerçek dalga biçimi, tolerans, faz/doğrusallık ve analog ön uç etkilerini içermez.

### Firmware ve kalibrasyon sınırı

- ZMCT116A için bağımsız YAML: [ZMCT116A ESP32-C3 test YAML](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/KOD/ZMCT116A-ESP32-C3-TEST-0.1/esp32-c3-1.yaml).
- İlk deneyde mevcut 200 ms RMS örnekleme algoritması ve ADS1115 ayarları korunur.
- ZMCT116A katsayısı **K=0.0 A/V** bırakılır; ham RMS gözlemi yapılır ve akım entity'si NAN yayınlar.
- ZMCT206-1500 için kullanılan 20,37 A/V katsayısı ZMCT116A'ya aktarılmaz.
- SCT referansıyla aynı primer akım seviyelerinde eşleştirilmiş ölçümler alındıktan sonra ZMCT116A katsayısı hesaplanacaktır.
- Derleme, OTA ve fiziksel ölçüm bu dokümantasyon kaydıyla doğrulanmış sayılmaz.


## MOD2-GRV003 — ZMCT116A katsayı öncesi firmware açıklama sürümü (2026-12-13)

- ZMCT116A için bağımsız ESP32-C3 test YAML'ının açıklamaları; sensör modeli, 2500:1 oran, pin 1-2 sekonder bağlantısı, pin 3-4 boş pinleri ve ölçülmüş 98,60 Ω burden değerine göre düzenlendi.
- ADS1115 A0-A1 diferansiyel okuma, ±2,048 V PGA, 200 ms pencere, DC ortalama çıkarma ve AC RMS algoritması korunur.
- Katsayı **K=0.0 A/V** bırakılmıştır. ZMCT206-1500 için kullanılan 20,37 A/V bu sensöre taşınmaz.
- Sonraki aşamada aynı yük noktalarında referans akım (PZEM/SCT) ve ZMCT116A ham RMS zaman eşleştirmesi yapılarak K hesaplanacaktır. Tek nokta katsayısı nihai kabul için yeterli sayılmayacaktır.
- ZMCT206-1500 YAML derlemesinin kullanıcı tarafından başarılı olduğu bildirilmiştir; bu teyit ZMCT116A YAML derlemesi anlamına gelmez.
- **Durum:** Açıklamalar güncellendi; ZMCT116A katsayısı, derleme, OTA ve fiziksel ölçüm doğrulaması bekliyor.


## MOD2-GRV003 — ilk ZMCT116A derleme/OTA ve sıfır RMS logu (2026-12-13)

- Kullanıcının paylaştığı ESPHome 2026.11.3 logunda firmware derleme zamanı 2026-12-13 00:45:34 +0300 olarak görülür; cihaz 192.168.0.83 adresinde API bağlantısı ve handshake kurmuştur.
- ESP32-C3 rev0.4 çalışır; I²C SDA=GPIO5/SCL=GPIO6, 100 kHz; bus recovery başarılı ve ADS1115 0x48 adresinde bulunmuştur.
- Ölçüm döngüsü yaklaşık 200–203 ms pencerede N=70–74 örnek ve yaklaşık 347–366 sample/s efektif hızla çalışmıştır; I²C hata ve dönüşüm timeout sayıları sıfırdır.
- **Kritik bulgu:** Log kesitinde raw_min, raw_max, DC ve AC_RMS değerleri sürekli 0.000000 V'tur. Yazılım buna rağmen pencere kontrollerini geçirdiği için ölçüm geçerliliği=1 yayınlar. Bu bayrak sinyal varlığını veya akım doğruluğunu kanıtlamaz.
- K_ZMCT116A=0.0 A/V olduğundan akım entity'sinin NAN yayınlaması beklenen davranıştır. Kalibrasyona geçilmez.
- I²C taramasında 0x48 bulunması yalnız adres yanıtını doğrular; analog sinyalin ADC'ye ulaştığını kanıtlamaz. Sensör arızası sonucu çıkarmak için veri yetersizdir.
- Teşhis sırası: test anında primer akım/yük durumunu kaydet; pin 1–2 ve 98,60 Ω burden bağlantısını enerjisiz doğrula; A0/A1, bias/koruma ve ortak-mod sınırlarını şema üzerinden kontrol et; güvenli ölçümle diferansiyel sinyali doğrula; gerekirse ADC ham signed count değerlerini logla.
- Ayrıntılı log özeti ve temsilî gerçek satırlar: [ZMCT116A ilk OTA/RMS raporu](../RAPOR/2026-12-13-ZMCT116A-ILK-OTA-RMS-LOGU.md).
- **Durum:** Derleme/firmware ve OTA/API bağlantısı başarılı; I²C ADS1115 adres keşfi başarılı; analog sinyal/ham RMS doğrulanmadı; katsayı kalibrasyonu yapılmadı.
