# Modül 5 — Ana Pano

Modül 5, evin ana elektrik girişini ve ana hat yük davranışlarını gözlemleyerek evdeki günlük faaliyetlerin elektriksel izini çıkarmayı hedefler. Bu modül altında bağımsız **BERO Enerji Ölçer** geliştirilir.

## Modül kayıtları

- [Hedefler ve kapsam](HEDEFLER.md)
- [Görevler](GOREVLER/)
  - [MOD5-GRV001 — BERO Enerji Ölçer](GOREVLER/MOD5-GRV001/GOREV.md)
  - [MOD5-GRV001 — Mimari V1.0](GOREVLER/MOD5-GRV001/MIMARI-V1.0.md)
  - [FNIRSI iki kanallı osiloskop deney planı](GOREVLER/MOD5-GRV001/DENEY-PLANI-OSILOSKOP-V1.0.md)
- [İmalat ve bağlantı kaydı](IMALAT/IMALAT.md)
- [Modül tarihçesi](TARIHCE.md)

## Modül sınırı

MOD5 bağımsız enerji ölçer ürün koludur. MOD2 masaüstü deneyleri burada kopyalanmaz; sensör/ölçüm tecrübeleri gerektiğinde kaynak görevlerine bağlantı verilerek kullanılır. MOD2-GRV002 ZMPT101B deneyi kendi açık kapsamı ve geçmişiyle korunur.

## Başlangıç durumu

MOD5-GRV001 mimarisi V1.0 olarak kaydedilmiştir. Fiziksel etiket doğrulaması EL-KOM RN130024 / 2 VA / 0–12 VAC modelini esas alır. İlk prototip denemesi ESP32D2 + ADS1115 üzerinde RN A2-GND ve SCT A0-A1 kanallarını kullanan DS-0.2 runtime aşamasına ulaşmıştır; sonraki adım DS-0.3A RN-only örnekleme/gerilim kararlılığı testidir. Akım kalibrasyonu, aktif güç ve PF henüz doğrulanmamıştır. Nihai ürün hedefi ESP32-P4; PREBERO geliştirmesinde Wi-Fi/Home Assistant, saha mimarisinde RS485 olarak korunur.

Yeni görevlerde ortak [görev şablonu](../SABLONLAR/GOREV-SABLONU.md), [deney raporu şablonu](../SABLONLAR/DENEY-RAPOR-SABLONU.md) ve [kod başlık şablonu](../SABLONLAR/KOD-BASLIK-SABLONU.md) kullanılır.
