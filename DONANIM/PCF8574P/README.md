# PCF8574P — DIP-16 I²C GPIO genişletici donanım kaydı

## Kimlik ve envanter

- **Bileşen:** PCF8574P, 8 bit I²C G/Ç genişletici entegre.
- **Paket:** DIP-16.
- **Adet:** 1 adet.
- **Stok durumu:** Mevcut / elde; kullanıcı bildirimi (2026-12-12).
- **Envanter kimliği:** PCF8574P-01 (takip etiketi; üretici seri numarası değildir).
- **Kullanım amacı:** BERO geliştirmesinde ESP32'nin fiziksel GPIO sayısını I²C üzerinden artırmak; buton, anahtar ve düşük akımlı gösterge/lojik kontrol hatlarını genişletmek.
- **Üretici / lot / satın alma kaynağı:** Fiziksel işaretleme ve belge bekliyor.

> Adet bilgisi kullanıcı beyanına göre kaydedilmiştir. Entegrenin üst işaretlemesi, üreticisi ve fiziksel durumu henüz fotoğrafla doğrulanmadı.

## Entegre özellikleri

PCF8574, I²C üzerinden erişilen 8 bit quasi-bidirectional (yarı çift yönlü) port sağlar. Portlar giriş veya çıkış olarak kullanılabilir; güç verildiğinde portlar giriş durumuna gelir ve zayıf dahili akım kaynağı bulunur. INT çıkışı aktif LOW ve open-drain yapıdadır.

| Özellik | Bilgi |
|---|---|
| G/Ç sayısı | 8 |
| Haberleşme | I²C |
| Standart saat | 100 kHz |
| Besleme | 2,5–6 V |
| Adres seçimi | A0, A1, A2 |
| Tipik 7-bit adres aralığı | 0x20–0x27 (PCF8574; PCF8574A ile karıştırılmamalı) |
| Kesme | INT, aktif LOW, open-drain |
| Paket | DIP-16 |

**Önemli:** PCF8574P ile PCF8574AP aynı adres tabanına sahip değildir. Üst baskı doğrulanmadan adres varsayılmamalıdır. NXP'nin ürün sayfası PCF8574P varyantını üretimi sonlandırılmış ürün olarak işaretlemektedir; eldeki parçanın gerçek üreticisi ayrıca teyit edilmelidir.

## DIP-16 pinleri

| Pin | Sinyal | Açıklama |
|---:|---|---|
| 1 | A0 | I²C adres seçimi |
| 2 | A1 | I²C adres seçimi |
| 3 | A2 | I²C adres seçimi |
| 4–7 | P0–P3 | Quasi-bidirectional G/Ç |
| 8 | VSS | GND |
| 9–12 | P4–P7 | Quasi-bidirectional G/Ç |
| 13 | INT | Aktif LOW open-drain kesme |
| 14 | SCL | I²C saat |
| 15 | SDA | I²C veri |
| 16 | VDD | Besleme |

Pin numaraları DIP-16 üst görünüş ve çentik yönü esas alınarak kontrol edilmelidir.

## BERO için öngörülen bağlantı

Bu bölüm önerilen bağlantıdır; fiziksel bağlantının yapıldığını veya test edildiğini göstermez.

- ESP32 3V3 → PCF8574P VDD (pin 16).
- ESP32 GND → PCF8574P VSS (pin 8).
- ESP32 SDA → SDA (pin 15).
- ESP32 SCL → SCL (pin 14).
- A0/A1/A2 → GND veya 3V3 kombinasyonu ile sabit adres seçimi.
- INT (pin 13) → isteğe bağlı ESP32 GPIO; open-drain olduğu için uygun pull-up gerekir.
- P0–P7 → düşük akımlı dijital giriş/çıkış devreleri.

ESP32 ile kullanımda I²C pull-up gerilimi 3,3 V olmalıdır. 5 V'a çekilmiş SDA/SCL hattı doğrudan ESP32'ye bağlanmamalıdır. 3,3 V besleme, entegre veri sayfasındaki besleme aralığındadır.

## Elektriksel ve kullanım notları

- Portlar klasik push-pull GPIO gibi değerlendirilmemelidir; quasi-bidirectional çalışma ve zayıf HIGH kaynak akımı dikkate alınmalıdır.
- Röle, motor, solenoid veya yüksek akımlı yükler doğrudan port pininden sürülmemelidir; uygun transistor/MOSFET sürücü katı kullanılmalıdır.
- INT open-drain çıkışıdır; pull-up olmadan HIGH seviyesi üretmez.
- I²C hattındaki diğer cihazların adresleriyle çakışma kontrol edilmelidir.
- Modül değil DIP entegre kaydedilmiştir; harici pull-up, bypass kondansatörü ve breadboard bağlantıları tasarım sırasında eklenmelidir.
- İlk enerjilemeden önce DIP yönü, pin-1 işareti, besleme ve GND bağlantısı doğrulanmalıdır.

## Kabul ve test durumu

| Kimlik | Üst baskı / üretici doğrulama | Besleme | I²C tarama | P0–P7 giriş/çıkış testi | INT testi | BERO entegrasyonu |
|---|---|---|---|---|---|---|
| PCF8574P-01 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |

Testler yapılmadan entegre çalışır veya BERO'ya entegre edildi kabul edilmez.

## Üretici kaynakları

- [NXP — PCF8574P ürün sayfası](https://www.nxp.com/products/PCF8574P)
- [NXP — PCF8574/PCF8574A veri sayfası (PDF)](https://www.nxp.com/docs/en/data-sheet/PCF8574_PCF8574A.pdf)

**Kayıt sınırı:** Teknik açıklama PCF8574 ailesi veri sayfasına dayanır. Envanterdeki parçanın üreticisi, tam varyantı ve fiziksel doğruluğu henüz teyit edilmemiştir.
