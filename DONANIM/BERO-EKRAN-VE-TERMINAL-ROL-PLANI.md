# BERO — Ekran ve Terminal Donanım Envanteri

- **Kayıt tarihi:** 2026-12-30
- **Durum:** Donanım envanteri; roller, kullanım amaçları ve fiziksel konumlar KARARLAŞTIRILMADI.
- **Amaç:** Kullanıcının elindeki ekranlı kartları ve terminalleri donanım varlığı olarak kaydetmek. Bu dosya herhangi bir cihaza kesin kullanım veya oda ataması yapmaz.

## Envanter

| Donanım | Miktar / durum | Donanım sınıfı | Envanter notu |
|---|---|---|---|
| Waveshare ESP32-S3-Touch-LCD-4.3 | Kullanıcı envanterinde | ESP32-S3 dokunmatik ekranlı geliştirme kartı | Tam varyant, revizyon ve aksesuarlar gerektiğinde teyit edilecek |
| Waveshare ESP32-S3-Touch-LCD-4.3B-BOX | Kullanıcı envanterinde | Kutu içinde ESP32-S3 dokunmatik ekranlı kart | Tam varyant ve kutu içeriği gerektiğinde teyit edilecek |
| Waveshare ESP32-S3-Touch-LCD-7 | Kullanıcı envanterinde | ESP32-S3 dokunmatik ekranlı geliştirme kartı | Tam varyant ve revizyon gerektiğinde teyit edilecek |
| Waveshare ESP32-P4-WIFI6-Touch-LCD-7B | 1 adet satın alındı bildirildi; henüz çalıştırılmadı | ESP32-P4 tabanlı dokunmatik ekranlı geliştirme platformu | Fiziksel açılış ve donanım testi bekliyor |
| M5Stack Dial v1.1 | Kullanıcı envanterinde | Döner enkoderli küçük ekranlı terminal | Mikrofon ve hoparlör bulunmadığı mevcut envanter notudur; harici ses ekleme kararı yok |
| Raspberry Pi 4 2 GB, orijinal ekranlı kasa | Mevcut | Tek kart bilgisayar ve ekranlı kasa | MOD6-GRV001 HA/test platformu; kalıcı BERO HMI rolü atanmadı |

## Rol, konum ve mimari karar ilkesi

- Yukarıdaki cihazların hiçbiri için mutfak, yatak odası, oturma odası, laboratuvar veya taşınabilir kullanım gibi kesin fiziksel konum kararı verilmemiştir.
- Hiçbir cihaza kesin HMI, ana panel, oda paneli, sesli asistan, gateway veya RS485 master rolü atanmış değildir.
- Donanım özellikleri, yazılım kabiliyetleri ve mevcut mimariyle uyumları incelenirken bu envanter referans alınabilir. Ancak olası kullanım fikirleri, kullanıcı onayı olmadan karar veya envanter gerçeği olarak yazılmamalıdır.
- Gelecekte rol/konum kararı verilirse ayrı bir karar kaydı oluşturulmalı; bu donanım envanteri yalnız doğrulanmış donanım bilgilerini tutmalıdır.
- P4 platformunun RS485 rolü mevcut [merkezi RS485 ve dağıtık durum mimarisi](../PREBERO/BERO-MERKEZI-RS485-VE-DAGITIK-DURUM-MIMARISI.md) ile birlikte ele alınmalıdır. Mevcut mimari belgesindeki tek-master kararı, ayrıca karar alınmadan değiştirilmez.
- BERO Core ve Home Assistant arasındaki bağımsızlık ilkesi ekran seçimi/rolüyle karıştırılmamalıdır.

## Açık donanım doğrulamaları

1. Her cihazın tam model/revizyon ve kutu içeriğini gerektiğinde doğrula.
2. Ekran çözünürlüğü, dokunmatik denetleyici, güç gereksinimi, ağ ve ses donanımını üretici dokümanı/gerçek cihaz üzerinden kaydet.
3. P4 7B'nin gerçek donanım ve arayüzlerini ilk açılışta doğrula.
4. M5Stack Dial v1.1 üzerindeki kullanılabilir çevre birimi ve GPIO durumunu pin eşlemesi yapmadan varsayma.

## Kaynak / takip

- [PREBERO Modül 6 — ekran donanım envanteri görevi](../PREBERO/MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV004/GOREV.md)
- [BERO Core hedef mimarisi](../PREBERO/MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/MIMARI/BERO-CORE-HEDEF-MIMARISI.md)
