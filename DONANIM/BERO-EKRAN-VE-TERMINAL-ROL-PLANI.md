# BERO — Ekran ve Terminal Envanteri / Rol Planı

- **Kayıt tarihi:** 2026-12-30
- **Durum:** Kullanıcı bildirimi + hedef rol planı; fiziksel konum/montaj ve entegrasyon testleri bekliyor.
- **Amaç:** Ekranların yalnız modelini değil, BERO mimarisindeki rolünü, planlanan fiziksel konumunu ve kullanım amacını da donanım kayıtlarında birlikte izlemek.

## Envanter ve rol eşlemesi

| Donanım | Miktar / durum | Planlanan konum | Amaç | Mimari rol |
|---|---|---|---|---|
| Waveshare ESP32-S3-Touch-LCD-4.3 | Kullanıcı envanterinde | Mutfak | Mutfak kontrol ve durum ekranı | Bölgesel HMI |
| Waveshare ESP32-S3-Touch-LCD-4.3B-BOX | Kullanıcı envanterinde | Yatak başı | Saat, oda durumu, hızlı kontrol | Bölgesel HMI |
| Waveshare ESP32-S3-Touch-LCD-7 | Kullanıcı envanterinde | Oturma odası | Ana oda kontrol/görselleştirme paneli | Bölgesel HMI |
| Waveshare ESP32-P4-WIFI6-Touch-LCD-7B | 1 adet satın alındı bildirildi; çalıştırılmadı | İlk aşamada laboratuvar/geliştirme masası | P4 yazılım, haberleşme ve büyük panel denemeleri | P4 platformu; master/gateway rolü test ve mimari uyum incelemesine bağlı |
| M5Stack Dial v1.1 | Kullanıcı envanterinde | Taşınabilir, kullanıcının yanında | Hızlı kontrol, rotary encoder, durum bildirimi | Kişisel taşınabilir HMI; sesli asistan değil |
| Raspberry Pi 4 2 GB, orijinal ekranlı kasa | Mevcut donanım | Laboratuvar/kurulum masası | HA kurulumu ve RS485 test istasyonu | Linux test hostu; oda HMI'si olarak atanmadı |

## Mimari ayrım

- Bölgesel S3 ekranlar oda bağlamına göre arayüz ve yerel kullanıcı etkileşimi sağlar.
- P4 7B, S3 ekranlarla aynı sınıfta değildir. Mevcut [merkezi RS485 ve dağıtık durum mimarisi](../PREBERO/BERO-MERKEZI-RS485-VE-DAGITIK-DURUM-MIMARISI.md) P4'ü tek RS485 master/koordinatör olarak tanımlar. P4'ün fiili rolü bu mimariyle çelişmeyecek şekilde korunacak; BERO Core ile görev paylaşımı ayrıca netleştirilecek.
- M5Stack Dial'da dahili mikrofon/hoparlör bulunmadığı kullanıcı tarafından bildirilen teknik envanter notudur; sesli kullanım ayrı harici donanım gerektirir.
- HA bir ekran/veri kaynağı olabilir ancak BERO Core ve temel saha kontrolü HA'ya bağımlı tasarlanmayacaktır.

## Yerleşim kesinliği

Konumlar hedef yerleşimdir; fiziksel montaj noktaları, güç beslemesi, kablo güzergâhı, ağ ve ses koşulları sahada teyit edilmeden kesin kurulum olarak işaretlenmez.

## Kaynak / takip

- [PREBERO Modül 6 — ekran ve terminal rol görevi](../PREBERO/MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV004/GOREV.md)
- [BERO Core hedef mimarisi](../PREBERO/MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/MIMARI/BERO-CORE-HEDEF-MIMARISI.md)
