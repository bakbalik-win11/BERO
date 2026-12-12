# PC817 — DIP-4 fototransistör çıkışlı optokuplör donanım kaydı

## Kimlik ve envanter

- **Bileşen:** PC817 serisi, tek kanallı LED–fototransistör optokuplör.
- **Paket:** DIP-4.
- **Adet:** 5 adet.
- **Stok durumu:** Mevcut / elde; kullanıcı bildirimi (2026-12-12).
- **Envanter kimlikleri:** PC817-01, PC817-02, PC817-03, PC817-04, PC817-05 (takip etiketleri; üretici seri numarası değildir).
- **Kullanım amacı:** BERO geliştirmesinde kontrol ve algılama devreleri arasında galvanik sinyal izolasyonu; uygun giriş LED akımı ve çıkış transistor yük devresiyle dijital durum aktarımı.
- **Üretici / CTR sınıfı / lot / satın alma kaynağı:** Fiziksel işaretleme ve belge bekliyor.

> Adet bilgisi kullanıcı beyanına göre kaydedilmiştir. Beş parçanın üreticisi, CTR sınıfı ve fiziksel durumu henüz doğrulanmadı.

## Çalışma prensibi ve temel özellikler

PC817, giriş tarafındaki kızılötesi LED ile çıkış tarafındaki fototransistörü optik olarak eşler. Giriş ve çıkış arasında doğrudan elektriksel bağlantı yoktur; sinyal ışık yoluyla aktarılır.

| Özellik | Bilgi |
|---|---|
| Kanal | 1 |
| Giriş | LED |
| Çıkış | Fototransistör |
| Paket | DIP-4 |
| Kolektör-emiter gerilimi | Yaygın PC817 veri sayfalarında minimum 80 V; tam üretici varyantı doğrulanmalı |
| CTR | Üretici ve sınıf koduna bağlı; tek bir değer tüm PC817 parçalarına genellenemez |
| İzolasyon gerilimi | Bazı üretici veri sayfalarında 5 kVrms olarak verilir; eldeki parçanın üretici/veri sayfası doğrulanmadan tasarım değeri kabul edilmemeli |

PC817 adı farklı üreticiler tarafından üretilen uyumlu parçalar için kullanılabilir. CTR sınıfı, giriş LED akımı, sıcaklık, çıkış transistor koşulları ve izolasyon değerleri üretici veri sayfasından teyit edilmelidir.

## DIP-4 pin dizilimi

Üst görünüşte pin-1 işareti esas alınır:

| Pin | Uç | İşlev |
|---:|---|---|
| 1 | Anot | Giriş LED anodu |
| 2 | Katot | Giriş LED katodu |
| 3 | Emitter | Çıkış fototransistör emitörü |
| 4 | Collector | Çıkış fototransistör kolektörü |

## BERO için öngörülen bağlantı

Bu bölüm önerilen temel topolojidir; fiziksel bağlantının yapıldığını veya test edildiğini göstermez.

**Giriş tarafı**
- Kontrol GPIO / sinyal kaynağı → akım sınırlama direnci → pin 1 (Anot).
- Pin 2 (Katot) → giriş tarafı GND.
- Direnç değeri, GPIO gerilimi, LED ileri gerilimi ve hedef LED akımı üzerinden hesaplanmalıdır; doğrudan GPIO'ya seri direnç olmadan bağlanmamalıdır.

**Çıkış tarafı**
- Pin 3 (Emitter) → izole çıkış tarafı GND.
- Pin 4 (Collector) → çıkış beslemesine uygun pull-up direnci ve izole edilen lojik giriş.
- Çıkış transistoru açık-kollektör davranışı gösterir; mantık seviyesi pull-up ve yük bağlantısıyla belirlenir.

Galvanik izolasyon korunacaksa giriş ve çıkış taraflarının GND hatları birleştirilmemelidir. PCB üzerinde izolasyon aralığı ve creepage/clearance koşulları da korunmalıdır.

## Elektriksel ve güvenlik notları

- PC817 bir güç anahtarı veya röle sürücüsü olarak varsayılmamalıdır; çıkış transistorunun akım, güç ve doyum sınırları veri sayfasından kontrol edilmelidir.
- CTR, giriş LED akımı ve kolektör koşullarına bağlıdır. Tasarım en düşük garanti edilen CTR değerine göre yapılmalıdır.
- Yüksek gerilim izolasyonu, yalnızca entegreye bakılarak sistem düzeyinde garanti edilemez. PCB mesafeleri, kirlilik derecesi, çalışma gerilimi, kaplama ve bağlantı düzeni birlikte değerlendirilmelidir.
- Pin-1 yönü ve üst baskı doğrulanmadan devreye takılmamalıdır.
- Giriş LED'i ters gerilim ve aşırı akıma karşı korunmalıdır.
- Anahtarlama hızı ve gecikme gereksinimi varsa gerçek devrede ölçülmelidir.

## Kabul ve test durumu

| Kimlik | Üretici / CTR sınıfı | Pin yönü | LED akım testi | İzole çıkış testi | BERO entegrasyonu |
|---|---|---|---|---|---|
| PC817-01 | Bekliyor | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı |
| PC817-02 | Bekliyor | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı |
| PC817-03 | Bekliyor | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı |
| PC817-04 | Bekliyor | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı |
| PC817-05 | Bekliyor | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı |

Test yapılmadan optokuplörlerin çalıştığı, izolasyon performansının doğrulandığı veya BERO'ya entegre edildiği kabul edilmez.

## Üretici kaynakları

- [Sharp — PC817 serisi veri sayfası arama/ürün dokümanları](https://www.sharp-world.com/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B.pdf)
- [PC817 veri sayfası örneği (üretici varyantı; pin dizilimi ve elektriksel değerleri parça işaretlemesiyle eşleştirin)](https://www.makerhero.com/wp-content/uploads/2025/10/PC817-Datasheet.pdf)

**Kayıt sınırı:** Bu kayıt PC817 ailesinin genel çalışma prensibini açıklar. Elde bulunan beş parçanın üreticisi, CTR rank/sınıfı ve izolasyon derecesi fiziksel işaretleme ile eşleşen veri sayfası üzerinden doğrulanacaktır.
