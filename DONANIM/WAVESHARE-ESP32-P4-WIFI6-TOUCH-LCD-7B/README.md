# Waveshare ESP32-P4-WIFI6-Touch-LCD-7B

## BERO donanım kaydı

- **Üretici / ürün:** Waveshare ESP32-P4-WIFI6-Touch-LCD-7B (standart sürüm)
- **Tedarikçi kodu:** 32510
- **Satıcı SKU:** MP03673
- **Waveshare ürün SKU'su:** 32510
- **Envanter miktarı:** 1 adet
- **Envanter kaynağı:** Kullanıcının 2026-12-13 tarihli ürün görseli ve 1 adet envantere ekleme bildirimi
- **Durum:** Kullanıcı tarafından BERO envanterine 1 adet eklenmesi istendi; fiziksel teslim/seri numarası kontrolü ayrıca yapılmadı.
- **Ana işlemci:** ESP32-P4NRW32X, RISC-V çift yüksek performans çekirdeği + düşük güç çekirdeği
- **Kablosuz yardımcı işlemci:** ESP32-C6-MINI-1; SDIO üzerinden Wi-Fi 6 ve Bluetooth LE
- **Bellek:** 32 MB NOR Flash ve 32 MB paket içi PSRAM
- **Ekran:** 7 inç IPS kapasitif dokunmatik
- **Çözünürlük:** 1024 × 600
- **Dokunmatik:** GT911, 5 nokta
- **Arayüzler:** Üretici dokümanında RS485, CAN/TWAI, I²C, UART, USB 2.0 OTG HS ve microSD belirtiliyor.
- **Kamera:** Standart sürüm; kamera ayrıca sunulan varyanttır.

## BERO'daki olası kullanım

- Yüksek çözünürlüklü yerel BERO makro HMI paneli.
- Oda, havalandırma, enerji, güvenlik, su sistemi ve atölye ekranları.
- Dahili RS485 üzerinden BERO kablolu omurgasına bağlanma adayı.
- Daha zengin grafik arayüz, veri görselleştirme ve yerel etkileşim gerektiren işler.

## Mimari notlar

- ESP32-P4 ana işlemcinin kendisinde Wi-Fi/Bluetooth radyo bulunmaz; kablosuz bağlantı ESP32-C6 yardımcı işlemci üzerinden sağlanır.
- BERO'nun normal çalışma tasarımında Wi-Fi veya internet bağımlılığı yoktur. Kablosuz donanım yalnızca ileride kararlaştırılacak servis/güncelleme işlevleri için kullanılabilir.
- Üretici dokümanı kart üzerinde RS485 ve CAN/TWAI arayüzlerini listeler; gerçek pin eşlemesi ve hat bağlantısı kart revizyonuna göre doğrulanmalıdır.
- Bu ürün, envanterdeki ESP32-S3 tabanlı 4.3 inç ve 7 inç ekranlardan ayrı bir P4 platformudur.

## Doğrulama bekleyenler

- Gelen kartın ESP32-P4-WIFI6-Touch-LCD-7B standart sürümü olduğunun fiziksel kontrolü.
- RS485 pinleri, transceiver, yön kontrolü ve hat sonlandırma davranışı.
- CAN/TWAI ve diğer arayüzlerin pin çakışmaları.
- Ekran/touch sürücüleri ve ESP-IDF sürüm uyumluluğu.
- ESP32-C6 kablosuz yardımcı işlemcisinin ayrı firmware/başlatma gereksinimi.
- Gerçek güç tüketimi ve uzun süreli çalışma.
- Henüz BERO yazılımı, RS485 haberleşmesi veya saha testi yapılmadı.

## Kaynaklar

- [Waveshare resmi ürün sayfası](https://www.waveshare.com/product/iot-communication/short-range-wireless/esp32-p4-wifi6-touch-lcd-7b.htm)
- [Waveshare resmi dokümantasyon](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-7B)

## Durum

**Envantere 1 adet eklendi — fiziksel ürün/revizyon ve BERO entegrasyon testleri bekliyor.**
