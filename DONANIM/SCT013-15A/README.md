# BERO – SCT013 15A Akım Sensörü

## Kullanım amacı
BERO'da genel hat akımı ölçümü için hedeflenen SCT013 15A sensör ailesinin teknik referans kaydıdır. Fırın gibi yüksek güçlü/özel hatlar bu genel sensör kapsamının dışındadır.

## Katsayı
- Referans katsayı: **17.47 A/V**
- Hesap: akım (A) = SCT ham RMS gerilimi (V) × 17.47
- Kullanım koşulu: aynı SCT sekonder/burden, bias/koruma ve ADS1115 analog giriş düzeni korunmalıdır.
- Katsayı bu deney donanımı için güçlü çoklu-yük doğrulaması almıştır; farklı burden veya analog ön uçta otomatik olarak geçerli kabul edilmez.

## Doğrulama durumu (2026-12-28)
- Düşük akım ve çoklu yük CSV kayıtları önceki raporlarda saklıdır.
- Son CSV'de yaklaşık 6.65 A ve 13.02 A kararlı yük seviyeleri karşılaştırılmıştır.
- Son iki aralığın ham RMS/PZEM ortalamalarından sıfır ofsetli birleşik katsayı yaklaşık **17.4734 A/V** çıkmıştır.
- 17.47 A/V korunmuştur.
- 15 A tam ölçek, ADC headroom/clipping ve bağımsız referans doğrulaması henüz tamamlanmamıştır.
- PZEM karşılaştırma referansıdır; laboratuvar standardı değildir.

## Kod
- [Tam ESPHome referans YAML](KOD/esp32d2-SCT013-15A-K17_47-REFERANS.yaml)
- Kaynak deney YAML: [17.47 A/V deney kopyası](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/KOD/SCT013-5A-1V-KALIBRASYON-TEST-0.1/esp32d2-GECICI-K17_47-A_V.yaml)

## Bağlantı özeti
- ESP32 GPIO21: ADS1115 SDA
- ESP32 GPIO22: ADS1115 SCL
- Akım ADS1115: I2C 0x48, A0-A1 diferansiyel
- Akım trafosu sekonder uçları: A0 ve A1; mevcut bias/koruma/burden düzeni korunmalı
- Gerilim ADS1115: I2C 0x49, A0-GND
- Her iki ADS1115: ortak 3.3 V ve GND

## Güvenlik ve uyarlama
- CT sekonderi primer akımı varken açık devre bırakılmaz.
- ADS1115 girişlerinin her biri GND–VDD sınırlarında kalmalıdır; PGA aralığı pin mutlak sınırlarını değiştirmez.
- Bu YAML cihaz kimliği `esp32d2` ve belirli I2C/pin düzeni için hazırlanmıştır. Başka cihaza yüklemeden önce kimlik, pinler, adresler, analog bağlantı ve ESPHome secrets kontrol edilmelidir.
- Sensörün gerçek model/sekonder-burden konfigürasyonu ile deney YAML'ındaki tarihsel 5A/1V tanımı arasında teyit gerektiren not vardır. Fiziksel kurulum doğrulanmadan farklı SCT varyantlarına kopyalanmamalıdır.

## İlgili deney
- [MOD2-GRV003 Issue #19](https://github.com/bakbalik-win11/BERO/issues/19)
- [13A seviyesine kadar son CSV analizi](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-28-SCT013-15A-K17_47-13A-TEST-ANALIZI.md)
