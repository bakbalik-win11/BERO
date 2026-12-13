# SONOFF Zigbee/Thread PoE Dongle Max

## BERO donanım kaydı

- **Üretici / ürün:** SONOFF Zigbee/Thread PoE Dongle Max
- **BERO envanter durumu:** Kullanıcı tarafından elinde bulunduğu bildirildi.
- **Eldeki miktar:** 1 adet (kullanıcının tekil ifadesine göre)
- **Kayıt tarihi:** 2026-12-13
- **Planlanan kullanım:** BERO'daki Zigbee cihazları için yerel Zigbee koordinatörü/ağ geçidi.
- **Üzerinde belirtilen bağlantılar:** Ethernet, Wi-Fi ve USB; PoE desteği ürün adında belirtiliyor.
- **Kablosuz/protokol:** Zigbee ve Thread desteği ürün adında belirtiliyor.
- **İşlemci bileşenleri:** EFR32MG24 ve EFR32D0 (kullanıcının paylaştığı ürün tanımına göre).

## BERO'daki olası rol

- Aqara ve diğer uyumlu Zigbee sensör/aktüatörlerini yerel ağda toplamak.
- Zigbee ağını BERO'nun RS485 ana omurgasından ayrı bir kablosuz uç ağı olarak kullanmak.
- Home Assistant veya Zigbee2MQTT ile birlikte çalıştırılabilmek; ancak BERO'nun temel otomasyonlarının internet veya Home Assistant'a bağımlı olması hedeflenmiyor.

## Mimari notlar

- BERO'nun ana haberleşme omurgası RS485 olarak planlanıyor.
- Dongle Max, RS485'in yerine geçmez; Zigbee cihazları için yardımcı ağ geçidi/koordinatör rolü adayıdır.
- Ethernet/PoE üzerinden yerel ağa bağlanma seçeneği değerlendirilebilir. İnternet erişimi normal çalışma için zorunlu tasarım girdisi değildir.
- Wi-Fi'nin BERO çalışma mimarisinde sürekli açık tutulması öngörülmüyor.

## Doğrulama bekleyenler

- Cihazın fiziksel donanım revizyonu ve firmware sürümü.
- Zigbee koordinatör/Thread çalışma modları ve kullanılacak firmware.
- Ethernet/PoE, USB ve Wi-Fi modlarının seçilen firmware ile gerçek çalışma biçimi.
- Home Assistant veya Zigbee2MQTT entegrasyonunun yerel ağda kurulumu.
- Aqara sensörleriyle eşleşme ve uzun süreli bağlantı kararlılığı.
- Henüz BERO ağına kurulmadı; eşleştirme, haberleşme veya saha testi sonucu kaydedilmedi.

## Durum

**Kullanıcıda mevcut — BERO kullanımına aday.** Donanım kaydına bir adet olarak eklendi. Kurulum ve teknik doğrulama bekliyor.
