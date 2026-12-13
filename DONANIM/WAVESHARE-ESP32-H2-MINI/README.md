# Waveshare ESP32-H2 Mini Development Board

## BERO donanım kaydı

- **Üretici / ürün:** Waveshare ESP32-H2 Mini Development Board
- **Tedarikçi kodu:** 32260
- **SKU:** MP03907
- **BERO envanter miktarı:** 5 adet
- **Envanter kaynağı:** Kullanıcının 2026-12-13 tarihli bildirimi
- **Durum:** Kullanıcı tarafından envantere 5 adet eklenmesi istendi; fiziksel teslim/seri numarası kontrolü ayrıca yapılmadı.
- **Planlanan kullanım:** Zigbee/Thread tabanlı kablosuz uç birimleri veya uygun görevlerde düşük güç tüketimli yerel mikro kontrolcü.
- **Kablosuz yetenek:** IEEE 802.15.4 (Zigbee/Thread) ve Bluetooth LE.
- **Wi-Fi:** ESP32-H2'de Wi-Fi bulunmaz.
- **USB:** Görselde USB-C bağlantısı bulunan geliştirme kartı.

## BERO mimarisindeki yeri

- Kablosuz sensör ağı için Zigbee uç cihazı/uygun rol adayı.
- BERO'nun RS485 ana omurgasının yerine geçmez.
- ESP32-H2 Mini tek başına RS485 bağlantısı sağlamaz. RS485 haberleşmesi gereken tasarımlarda harici UART-RS485 transceiver gerekir.
- Zigbee ağı SONOFF Zigbee/Thread PoE Dongle Max gibi uygun koordinatör altyapısıyla birlikte değerlendirilebilir.
- Yerel karar verme ve sensör okuma kapasitesi kullanılacak uygulama yazılımına ve çevre birimlerine bağlıdır.

## Doğrulama bekleyenler

- Kartın pin eşlemesi ve besleme sınırları.
- Kullanılacak ESP-IDF/Arduino core ve Zigbee/Thread yazılım yığını.
- Koordinatörle eşleştirme ve uç cihaz rolü testi.
- Uyku/uyanma davranışı ve gerçek güç tüketimi.
- RS485 gerekiyorsa harici transceiver bağlantısı ve saha testi.
- Henüz BERO firmware'i, Zigbee eşleştirmesi veya fiziksel saha testi yapılmadı.

## Durum

**Envantere 5 adet eklendi — uygulama ve haberleşme testleri bekliyor.**
