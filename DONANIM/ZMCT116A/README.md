# ZMCT116A — akım trafosu donanım kaydı

## Kimlik ve envanter

- **Bileşen:** ZEMING ZMCT116A PCB montajlı akım trafosu.
- **Adet:** 2 adet.
- **Stok durumu:** Mevcut / elde; kullanıcı bildirimi (2026-12-12).
- **Envanter kimlikleri:** ZMCT116A-01 ve ZMCT116A-02.
- **Montaj:** THT, 4 pinli PCB montaj.
- **Kullanım amacı:** BERO akım ölçüm zincirinde alternatif akım trafosu olarak ham sekonder sinyal karakterizasyonu ve mevcut SCT tabanlı ölçüm zinciriyle karşılaştırma.
- **Üretici:** Qingxian Zeming Langxi Electronic Devices Co., Ltd. (ZEMING).

> Adet bilgisi kullanıcı bildirimiyle kaydedilmiştir. İki parçanın fiziksel teslimi, üst işaretlemesi ve pin yönü fotoğraf/ölçümle ayrıca doğrulanmalıdır.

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

## BERO deney bağlantısı

Bu sensör MOD2-GRV003 karşılaştırmalı sensör deneyi kapsamına daha önce alınmıştır. Deney amacı, ZMCT116A ham çıkış davranışını mevcut BERO kodu ve ADS1115 ölçüm zincirinde güvenli analog ön koşullandırma sonrasında incelemek ve SCT tabanlı ölçümle karşılaştırmaktır. Deneyin açılmış olması fiziksel bağlantı veya testin tamamlandığı anlamına gelmez.

İlgili görev: [MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md)

## Kabul ve karakterizasyon kaydı

| Kimlik | Fiziksel pinout kontrolü | Sekonder burden doğrulaması | Ham sinyal testi | ADS1115 uyumluluğu | BERO karşılaştırması |
|---|---|---|---|---|---|
| ZMCT116A-01 | Bekliyor | Bekliyor | Yapılmadı | Bekliyor | Yapılmadı |
| ZMCT116A-02 | Bekliyor | Bekliyor | Yapılmadı | Bekliyor | Yapılmadı |

Her sensör ayrı kimlikle test edilmelidir. Kayıtlarda primer referans akımı, burden değeri/toleransı, sekonder RMS gerilimi/akımı, frekans, faz ilişkisi, ölçüm cihazı, örnekleme devresi ve gerçek ESPHome logları saklanmalıdır. Katsayı veya nihai YAML, tekrarlı ölçüm ve doğrulama olmadan FINAL olarak işaretlenmemelidir.

## Üretici kaynakları

- [ZEMING — ZMCT116A ürün sayfası ve üretici veri sayfası](https://www.micro-transformer.com/pcb-mounting-current-transformer-zmct116a.html)
- [ZMCT116A veri sayfası PDF](https://cdn.ozdisan.com/ETicaret_Dosya/473374_743918.pdf)

**Kayıt sınırı:** Teknik değerler üretici dokümanından alınmıştır. İki adet stok bilgisi kullanıcı bildirimidir. Fiziksel pin doğrulaması, burden devresi, ADS1115 uyumluluğu ve BERO ölçüm performansı henüz test edilmemiştir.