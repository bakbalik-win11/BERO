# AMS1117-3.3V — lineer voltaj regülatörü donanım kaydı

## Kimlik ve envanter

- **Bileşen:** AMS1117-3.3V sabit çıkışlı lineer regülatör, SOT-223 paket.
- **Adet:** 5 adet.
- **Stok durumu:** Mevcut / elde; kullanıcı bildirimi (2026-12-12).
- **Envanter kimliği:** AMS1117-3V3-01 … AMS1117-3V3-05.
- **Kullanım amacı:** BERO prototiplerinde uygun giriş kaynağından regüle 3,3 V besleme üretmek.
- **Üretici / satıcı / parça orijinalliği:** Henüz doğrulanmadı. AMS1117 adıyla satılan muadil ve klon parçalar bulunabileceğinden üzerindeki işaret ve tedarik kaynağı ayrıca kaydedilmelidir.
- **Paket:** SOT-223; kart/modül değil, bileşen olarak envantere alınmıştır.

> Beş adet bilgisi kullanıcı bildirimiyle kaydedilmiştir. Her parçanın üreticisi, lotu ve gerçek elektriksel performansı fiziksel inceleme/test ile doğrulanmadı.

## İşlev ve temel özellikler

AMS1117-3.3, pozitif sabit çıkışlı lineer regülatör ailesinin 3,3 V sürümüdür. Giriş gerilimini 3,3 V seviyesine düşürür; aradaki gerilim farkı ısı olarak harcanır. Regülatörün 1 A sınıfı olarak anılması, her koşulda 1 A sağlayabileceği anlamına gelmez.

| Özellik | Kayıt / tasarım notu |
|---|---|
| Nominal çıkış | 3,3 V sabit |
| Paket | SOT-223 |
| Regülatör tipi | Lineer (LDO ailesi) |
| Akım sınıfı | Parça ailesi için 1 A sınıfı; gerçek akım termal koşullara bağlı |
| Isı kaybı | Yaklaşık (VIN − 3,3 V) × IOUT |
| Giriş/çıkış kapasitörleri | Kullanılacak parçanın üretici veri sayfasındaki ESR ve kapasitans koşullarına göre seçilmeli |

**Termal sınır:** Yük akımı ve giriş-çıkış gerilim farkı arttıkça güç kaybı artar. PCB bakır alanı, ortam sıcaklığı ve soğutma koşulları değerlendirilmeden 1 A sürekli çalışma varsayılmamalıdır. Örneğin 5 V girişte 3,3 V çıkış ve 500 mA yükte ideal regülatör kaybı yaklaşık 0,85 W olur; bu değer SOT-223 için ciddi ısınma yaratabilir.

## BERO bağlantı ve kullanım beklentisi

Bu bileşen için önerilen temel bağlantı:

- **VIN:** Uygun DC giriş kaynağı; seçilen parçanın veri sayfasındaki giriş sınırları ve dropout koşulları doğrulanmalı.
- **GND:** Sistem ortak toprağı.
- **VOUT:** 3,3 V regüle çıkış; ESP32 ve 3,3 V lojik devreleri ancak güç bütçesi ve geçici akım ihtiyacı doğrulandıktan sonra beslenmeli.
- **Kapasitörler:** Giriş ve çıkış bypass/kararlılık kapasitörleri üretici önerisine göre, regülatöre yakın yerleştirilmeli.

SOT-223 pin dizilimi ve tab bağlantısı üretici/parti varyantına göre fiziksel işaret ve veri sayfasından doğrulanmalıdır; yalnızca paket şekline bakarak pin sırası varsayılmamalıdır. Giriş kaynağının 3,3 V'tan yeterli payla yüksek olması gerekir; regülatör dropout bölgesindeyken çıkış regülasyonu korunamaz.

## Kabul ve test kaydı

| Kimlik | İşaret/üretici kontrolü | Yüksüz VOUT | Yük altında VOUT | Termal test | Durum |
|---|---|---|---|---|---|
| AMS1117-3V3-01 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Stokta |
| AMS1117-3V3-02 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Stokta |
| AMS1117-3V3-03 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Stokta |
| AMS1117-3V3-04 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Stokta |
| AMS1117-3V3-05 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Stokta |

Kullanımdan önce parça işareti, pin dizilimi, giriş/çıkış kapasitörleri, yüksüz çıkış, tanımlı yükte çıkış gerilimi ve sıcaklık kontrol edilmelidir. Her modül/parça için test sonucu ayrı kaydedilmelidir.

## Üretici kaynağı ve kayıt sınırı

- AMS1117 ailesi için kesin üretici veri sayfası, parçanın üreticisi ve tam sipariş kodu belirlendikten sonra ilişkilendirilecektir.

Bu kayıt 5 adet stok bilgisini ve kullanım amacını belgeler; parçaların orijinalliğini, 1 A sürekli akım kapasitesini veya BERO'da test edildiğini onaylamaz.