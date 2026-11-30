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

MOD5-GRV001 mimarisi V1.0 olarak kaydedilmiştir. RN130424 gerilim trafosu birincil gerilim algılama adayıdır; SCT013 akım kanalı sonraki aşamada eklenecektir. İlk geliştirme ekransız ESP32-P4 ile başlar; PREBERO ortamında Wi-Fi/Home Assistant, BERO saha mimarisinde RS485 kullanılır. Donanım doğrulaması ve uygulama henüz başlamamıştır.

Yeni görevlerde ortak [görev şablonu](../SABLONLAR/GOREV-SABLONU.md), [deney raporu şablonu](../SABLONLAR/DENEY-RAPOR-SABLONU.md) ve [kod başlık şablonu](../SABLONLAR/KOD-BASLIK-SABLONU.md) kullanılır.
