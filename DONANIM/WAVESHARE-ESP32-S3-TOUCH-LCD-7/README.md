# Waveshare ESP32-S3-Touch-LCD-7

## BERO donanım kaydı

- **Üretici / ürün:** Waveshare ESP32-S3-Touch-LCD-7
- **Ürün sayfası:** https://www.waveshare.com/esp32-s3-touch-lcd-7.htm
- **Üretici dokümanındaki SKU:** 27078
- **Envanter miktarı:** 1 adet
- **Envanter kaynağı:** Kullanıcının 2026-12-13 tarihli ürün bağlantısı ve 1 adet envantere ekleme bildirimi
- **Durum:** Kullanıcı tarafından BERO envanterine 1 adet eklenmesi istendi; fiziksel teslim/seri numarası kontrolü ayrıca yapılmadı.
- **Ekran:** 7 inç kapasitif dokunmatik LCD
- **Çözünürlük:** 800 × 480
- **Kontrolcü:** ESP32-S3-WROOM-1-N16R8 (Waveshare dokümanındaki donanım tanımı)
- **Bellek:** 16 MB Flash, 8 MB PSRAM
- **Kablosuz:** 2.4 GHz Wi-Fi ve Bluetooth 5 LE donanım desteği
- **Kablolu arayüzler:** RS485, CAN, I²C, USB; ayrıca TF kart yuvası
- **Besleme:** USB Type-C, 5 V

## BERO'daki olası kullanım

- Yerel makro kontrol ve izleme paneli.
- Oda durumları, CO₂/hava kalitesi, havalandırma, enerji, güvenlik ve su sistemi ekranları.
- Dahili RS485 arayüzü üzerinden BERO'nun kablolu saha omurgasına bağlanabilecek dokunmatik HMI.
- Wi-Fi donanımı mevcut olsa da BERO'nun normal çalışmasında Wi-Fi veya internet bağımlılığı öngörülmüyor.

## Mimari notlar

- Kartın üzerinde RS485 arayüzü bulunur; Waveshare dokümanında otomatik gönderme/alma yön kontrolü belirtilmiştir.
- Dokümandaki RS485 pinleri: GPIO16 (RXD), GPIO15 (TXD).
- RS485 sonlandırma direnci seçimi için kart üzerinde seçim arayüzü bulunduğu belirtilir.
- CAN ve USB işlevleri bazı donanım seçimleri/ortak pinler üzerinden yapılandırılır; aynı anda kullanılabilirlik pin ve jumper dokümanına göre incelenmelidir.
- Wi-Fi, yalnızca BERO'nun belirleyeceği servis/güncelleme ihtiyacında kullanılabilecek bir donanım olanağıdır; sürekli açık tutulması gerekmiyor.

## Doğrulama bekleyenler

- Gelen kartın dokunmatik sürüm olduğunun ve SKU 27078 ile eşleştiğinin fiziksel kontrolü.
- Kart revizyonu, ekran/touch sürücüsü ve üretici pinout'u.
- RS485 terminal bağlantısı, hat sonlandırma seçimi ve gerçek BERO hattıyla haberleşme testi.
- LVGL veya tercih edilecek arayüz yazılımıyla ekran performansı.
- Güç tüketiminin gerçek kullanım koşullarında ölçülmesi.
- Henüz BERO yazılımı, RS485 haberleşmesi veya saha testi yapılmadı.

## Durum

**Envantere 1 adet eklendi — fiziksel ürün/revizyon ve BERO entegrasyon testleri bekliyor.**
