# ZMCT206-1500 — akım trafosu donanım kaydı

## Kimlik ve envanter

- **Bileşen:** ZEMING ZMCT206-1500 akım trafosu.
- **Adet:** 4 adet (önceki envanter 2 + yeni sipariş 2).
- **Stok durumu:** Önceki 2 adet mevcut/elde olarak bildirilmişti; yeni 2 adet sipariş satırı ayrıca bildirildi. Yeni siparişin teslimi doğrulanmadı.
- **Envanter kimlikleri:** ZMCT206-1500-01 ve ZMCT206-1500-02.
- **Montaj:** PCB montaj, THT; iki sekonder bağlantı pini.
- **Kullanım amacı:** BERO akım ölçüm zincirinde alternatif akım trafosu olarak ham sekonder sinyal karakterizasyonu ve SCT/ZMCT116A sensörleriyle karşılaştırma.
- **Üretici:** ZEMING / Qingxian Zeming Langxi Electronic Devices Co., Ltd.

> İki adet bilgisi kullanıcı bildirimiyle kaydedilmiştir. Fiziksel teslim, üst işaretleme, gövde revizyonu ve pin yönü ayrıca doğrulanmalıdır.

## Tedarikçi kaydı — Direnc.net

Kullanıcının paylaştığı ürün bağlantısı, envanterdeki ZMCT206-1500 model adıyla eşleşmektedir:

- **Tedarikçi:** Direnc.net
- **Tedarikçi stok kodu / barkod:** DSTK6008
- **Marka / menşei alanı:** Zeming
- **Ürün sayfasında belirtilen primer nominal akım:** 10 A
- **Ürün sayfasında belirtilen izolasyon gerilimi:** 4000 V
- **Montaj:** THT
- **Çalışma sıcaklığı:** −40 °C … +85 °C
- **Tedarikçi ürün sayfası:** https://www.direnc.net/zmct206-1500-akim-trafosu
- **Sayfaya bağlı veri sayfası:** https://pdf.direnc.net/upload/zmct206-1500-akim-trafosu-datasheet.pdf

Direnc.net bağlantısındaki veri sayfası, ZMCT206-1500 için 10 A primer akımda 75 Ω yük üzerinde 500 mV ±1 çıkış gerilimi belirtir. Aynı çizimde sekonder uçlar 1 ve 3 olarak gösterilir. Bu tedarikçi kaydı, envanterdeki iki fiziksel parçanın aynı parti/revizyon olduğunun tek başına kanıtı değildir; üst baskı, gövde ve pin yönü fiziksel olarak eşleştirilmelidir.

## Üretici dokümanlarından teknik bilgiler

ZMCT206-1500 için bulunan üretici dokümanlarında 1500:1 dönüşüm oranı, 50/60 Hz çalışma ve 4 kV primer-sekonder izolasyon bilgileri yer almaktadır. Aynı model ailesi için yayımlanan doküman revizyonlarında yük direnci ve nominal çalışma noktası sunumu farklılaşabildiğinden, gerçek parça ve kullanılacak veri sayfası eşleştirilmeden tek bir burden değeri kesin kabul edilmemelidir.

| Özellik | Üretici dokümanlarında görülen bilgi |
|---|---|
| Dönüşüm oranı | 1500:1 |
| Frekans | 50/60 Hz |
| Primer akım | 10 A nominal / bazı dokümanlarda 0,05–10 A aralığı |
| Sekonder örnek | 10 A primerde 500 mV, 75 Ω yük (bir veri sayfası revizyonu) |
| Alternatif doküman | 6 A primerde 4 mA sekonder; 50 Ω örnekleme direnciyle belirtilen varyant |
| Faz hatası | Doküman revizyonuna göre ≤0,5° veya 6 A / 50 Ω koşulunda ≤35 yay dakikası |
| Genlik hatası / doğrusallık | Doküman revizyonuna göre ≤0,2% veya belirtilen test aralığında %0,5 |
| İzolasyon | 4000 VAC, 50 Hz, 60 s |
| Çalışma sıcaklığı | −40 °C … +85 °C |
| Yapı | Epoksi gövde, PCB montaj, iki terminal |

**Varyant kontrolü:** Üretici dokümanları arasında elektriksel parametre farkları bulunduğu için ZMCT206-1500 ve ZMCT206-1500A dokümanları birbirinin yerine otomatik kullanılmamalıdır. Envanterdeki parçanın tam işaretlemesi ve tedarik edilen partiye ait veri sayfası esas alınacaktır.

## Pin, polarite ve primer bağlantısı

- Üretici mekanik çiziminde sekonder terminaller 1 ve 3 olarak işaretlenmiştir.
- Primer, ölçülecek tek iletkenin transformatörün merkez deliğinden geçirilmesiyle oluşturulur.
- Üretici çiziminde L/K yön işareti bulunur; primer akım yönü ve sekonder uç polaritesi faz ölçümü öncesinde fiziksel çizimle eşleştirilmelidir.
- Pin numarası ve gövde yönü, parçanın gerçek görünüşü ile veri sayfasındaki ön/alt görünüş karşılaştırılarak doğrulanmalıdır.

## Burden ve BERO bağlantı sınırları

Akım trafosunun sekonderi uygun burden (örnekleme) direnciyle yüklenmelidir. Sekonder akımı, burden üzerinde ölçülebilir gerilime dönüşür. Üretici dokümanındaki 10 A / 500 mV / 75 Ω örneği yalnızca ilgili doküman revizyonu ve test koşulu için referanstır; bu değer, envanterdeki parçanın gerçek kart/devre koşulunu kanıtlamaz.

**Güvenlik:** Primerden akım geçerken sekonderi açık devre bırakma. Burden direnci, güç/gerilim sınırı, ADC giriş aralığı, bias ve koruma devresi hesaplanmadan sekonderi ADS1115'e doğrudan bağlama. ADS1115 ortak-mod ve mutlak giriş sınırları ayrıca kontrol edilmelidir.

## BERO deney bağlantısı

ZMCT206-1500, MOD2-GRV003 karşılaştırmalı sensör deneyi kapsamına daha önce alınmıştır. Amaç, mevcut BERO kodu ve ADS1115 ölçüm zincirinde güvenli analog ön koşullandırma sonrasında ham çıkış davranışını incelemek ve SCT/ZMCT116A ile karşılaştırılabilir veri toplamaktır. Görev kaydında yer alması, fiziksel bağlantı veya testin tamamlandığı anlamına gelmez.

İlgili görev: [MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md)

## Kabul ve karakterizasyon kaydı

| Kimlik | Fiziksel işaret/pinout | Veri sayfası revizyonu | Burden doğrulaması | Ham sinyal testi | ADS1115 uyumluluğu |
|---|---|---|---|---|---|
| ZMCT206-1500-01 | Bekliyor | Bekliyor | Bekliyor | Yapılmadı | Bekliyor |
| ZMCT206-1500-02 | Bekliyor | Bekliyor | Bekliyor | Yapılmadı | Bekliyor |

Her sensör ayrı kimlikle test edilmelidir. Kayıtlarda primer referans akımı, burden değeri ve toleransı, sekonder RMS gerilimi/akımı, frekans, faz ilişkisi, ölçüm cihazı, analog ön koşullandırma ve gerçek ESPHome logları saklanmalıdır. Tek nokta katsayısı nihai kalibrasyon kabul edilmemelidir.

## Üretici ve teknik kaynaklar

- [Direnc.net — ZMCT206-1500 ürün sayfası, stok kodu DSTK6008](https://www.direnc.net/zmct206-1500-akim-trafosu)
- [Direnc.net — ZMCT206-1500 veri sayfası (10 A / 75 Ω / 500 mV)](https://pdf.direnc.net/upload/zmct206-1500-akim-trafosu-datasheet.pdf)

- [ZEMING — ZMCT206-1500A üretici veri sayfası](https://www.megasan.com/Product/DownloadFile?downloadId=465446)
- [ZEMING — ZMCT206-1500 veri sayfası (Özdisan)](https://cdn.ozdisan.com/ETicaret_Dosya/473372_8973998.pdf)
- [LCSC — ZMCT206-1500 ürün kaydı ve parça bilgisi](https://www.lcsc.com/product-detail/Current-Transformers_Qingxian-Zeming-Langxi-Elec_C3034717.html)

**Kayıt sınırı:** İki adet stok bilgisi kullanıcı bildirimidir. Teknik parametreler üretici dokümanlarından derlenmiştir; doküman revizyonları arasındaki farklılıklar özellikle korunmuştur. Fiziksel pin doğrulaması, burden devresi, ADS1115 uyumluluğu ve BERO ölçüm performansı henüz test edilmemiştir.

## MOD2-GRV003 — ESP32-C3 / ADS1115 deney düzeneği ve burden kaydı (2026-12-12)

### Fiziksel burden ve hesaplama

- Kullanıcı, nominal 75 Ω burden direncini multimetreyle **73,80 Ω** ölçtüğünü ve ZMCT206-1500 sekonderinin iki ucu arasına bağladığını bildirdi.
- Bu değer, deney firmware'inin açıklamalarında kullanılan gerçek burden değeridir. Direncin toleransı, güç sınıfı, sıcaklık katsayısı ve bağlantı güvenliği ayrıca doğrulanmış değildir.
- 1500:1 dönüşüm oranı varsayımıyla teorik 10 A primer akımında sekonder akımı yaklaşık 6,667 mA; 73,80 Ω üzerinde burden gerilimi yaklaşık 0,492 V RMS; direnç gücü yaklaşık 3,28 mW olur. Bu yalnız teorik hesaplamadır, analog ön uç güvenlik onayı değildir.
- CT sekonderi primer akım varken açık devre bırakılmaz. ADS1115 girişine bağlantıdan önce burden, bias, koruma, diferansiyel/ortak-mod sınırları ve ADC mutlak giriş sınırları doğrulanmalıdır.

### Deneysel ölçüm düzeneği

- Deney kartı: ESP32-C3 QFN32 rev v0.4; cihaz adı `esp32-c3-1`.
- I²C: SDA GPIO5, SCL GPIO6, 100 kHz; ADS1115 adresi 0x48.
- ADC kanalı A0-A1 diferansiyel; PGA ±2,048 V; single-shot register ayarı 860 SPS.
- Ölçüm yazılımı: 200 ms pencere, DC ortalama çıkarma ve AC RMS hesabı.
- Gerçek runtime kayıtlarında etkin örnekleme yaklaşık 350–369 sample/s aralığında gözlendi; register'daki 860 SPS ayarı gerçek örnekleme hızının 860 SPS olduğunu göstermez.

### Deneysel katsayı ve yazılım

- **Kabul edilen deney katsayısı:** **K = 25,47 A/V**.
- **Kalibrasyon düzeni:** ZMCT206-1500 + kullanıcı tarafından ölçülen 73,80 Ω burden + mevcut analog ön uç + ESP32-C3/ADS1115 (0x48).
- **Referanslar:** PZEM akımı ve mevcut SCT013-030 ölçüm zincirinin SCT akımı.
- **Son doğrulama CSV'si:** `history - 2026-12-13T011736.929.csv`; 2.650 satır.
- Üç kararlı yük aralığında 70 eşleşmiş ZMCT RMS / PZEM / SCT noktası analiz edildi. PZEM'e göre OLS K=25,39846 A/V; SCT'ye göre OLS K=25,47747 A/V; iki referansın eşit ağırlıklı birleşik OLS sonucu **25,43797 A/V** oldu.
- Birleşik sonuç 25,44 A/V'ye yuvarlandığında, kabul edilen 25,47 A/V firmware katsayısından yaklaşık %0,13 farklıdır.
- CSV'de ZMCT akım ve ham RMS serilerinin 271 zaman eşleşmiş çiftinde akım/RMS oranının medyanı **25,469999 A/V** olarak bulundu. Bu, çalışan firmware'in 25,47 katsayısını uyguladığını doğrular; bağımsız kalibrasyon hesabı ise PZEM/SCT regresyonudur.
- Kararlı aralıklar: yaklaşık 8,4–9,0 W (22 eşleşme), 46,6–47,2 W (27 eşleşme) ve 1.586–1.591 W (21 eşleşme). Kısa 3,86 A geçiş bölümü SCT saçılması yüksek olduğu için kararlı kalibrasyon setine alınmadı.
- **Yazılım:** 200 ms pencere, ADS1115 single-shot okuma, DC ortalama çıkarma ve AC RMS algoritması korundu. Bu kapanışta yalnız katsayı ve açıklamalar güncellendi.
- Deney kodu: [MOD2-GRV003 deney YAML](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/KOD/ZMCT206-1500-ESP32-C3-TEST-0.1/esp32-c3-1.yaml).
- Donanım klasöründeki kod kopyası: [ZMCT206-1500 ESP32-C3 YAML](KOD/esp32-c3-1.yaml).
- Son doğrulama raporu: [PZEM/SCT son doğrulaması ve deney kapanışı](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-13-ZMCT206-1500-PZEM-SCT-SON-DOGRULAMA.md).

### Doğrulama durumu ve sınırlar

- Kullanıcının paylaştığı ESPHome OTA/runtime loglarında ESP32-C3 bağlantısı, I²C iletişimi ve ADS1115 0x48 adresinin bulunması doğrulanmıştır.
- 2026-12-13 son CSV'si ZMCT ham RMS, ZMCT akım, PZEM akımı ve SCT akım serilerini birlikte içerir. 271 ZMCT akım/RMS eşleşmesinde aktif firmware katsayısı 25,47 A/V olarak doğrulanmıştır.
- PZEM ve SCT referanslarıyla düşük, orta ve yüksek kararlı yük aralıklarında yapılan karşılaştırma 25,44 A/V birleşik katsayı sonucu vermiştir. 25,47 A/V kabul edilen firmware değeri olarak korunmuştur.
- Kullanıcı, ZMCT206-1500 deneyini tamamlanmış ve sensörü bu düzenekte **OK** olarak kabul ettiğini bildirmiştir.
- Gerçek efektif örnekleme CSV/runtime kayıtlarında yaklaşık 350–369 sample/s aralığındadır. Test sonucu bu ölçüm zinciri ve kaydedilen yük noktaları için geçerlidir; tüm dalga şekilleri, tüm akım aralığı veya laboratuvar sertifikasyonu anlamına gelmez.
- Test edilen fiziksel parçanın envanterdeki ZMCT206-1500-01 veya -02 kimliğiyle eşleştirilmesi ayrıca yapılmadı; parça numarası ataması yapılmamıştır.
- **Donanım kabul durumu:** ZMCT206-1500 sensör modeli deney düzeneğinde OK; MOD2-GRV003 içindeki açık kalan işler yalnız SCT013 5–6 A / 1 V ve 15 A / 1 V direnç modifikasyonlarının fiziksel testleridir.
