# BERO Core — Hedef Sistem Mimarisi

- **Kayıt tarihi:** 2026-12-30
- **Durum:** HEDEF MİMARİ / henüz kurulmadı ve test edilmedi.
- **Ana ilke:** BERO Core, Home Assistant olmadan temel BERO servislerini sürdürebilmelidir. HA bir entegrasyon/otomasyon/görselleştirme sistemidir; BERO Core'un üst yöneticisi veya çalışma bağımlılığı değildir.

## Fiziksel yerleşim

| Sistem | Donanım | Planlanan rol | Geçiş şartı |
|---|---|---|---|
| HA-1 | Argon kasa, Raspberry Pi 4 8 GB, Longline SSD 256 GB | Mevcut çalışan HA | Yeni HA doğrulanana kadar korunacak |
| HA-2 / test istasyonu | Raspberry Pi 4 2 GB, orijinal ekranlı kasa, UGREEN USB kutusunda 256 GB Surface SSD | Yeni HA, ESPHome geçiş doğrulaması, USB–RS485 laboratuvarı | Kurulum öncesi disk kimliği tekrar doğrulanacak |
| BERO Core | HA-1'den boşaltılacak Argon Pi 4 8 GB + Longline SSD | Raspberry Pi OS Lite 64-bit, Docker/Compose, MQTT, DB, API, cihaz yönetimi, log/yedekleme | Yalnız HA-2 doğrulanıp eski HA güvenle devredildikten sonra |
| Dış yedek | Google Drive | Şifreli, sürümlü, dış lokasyon yedeği | Restic/Rclone ve geri yükleme testi yapılmalı |

**Koruma kuralı:** HA-2'nin kurulum ve doğrulaması tamamlanmadan Argon üzerindeki mevcut HA veya Longline SSD silinmeyecek, biçimlendirilmeyecek ya da yeniden kurulmayacaktır.

## Servis katmanları

1. Linux işletim sistemi ve donanım izleme.
2. Docker Compose servis yönetimi.
3. Mosquitto MQTT broker (HA eklentisine bağımlı olmayan ayrı servis).
4. PostgreSQL; zaman serisi eklentisi ancak veri hacmi gerektirirse.
5. FastAPI tabanlı BERO API.
6. Cihaz kataloğu, haberleşme/RS485 koordinasyonu ve durum yönetimi.
7. Web arayüzü ve HMI istemcileri.
8. Log, alarm, yedekleme ve geri yükleme.

Servisler ilk kurulumda tek seferde yüklenmeyecek; her katman ayrı kabul testiyle eklenecektir.

## HA bağımsızlık kabul testi

HA kapalıyken:
- BERO Core servisleri çalışmaya devam etmeli.
- ESP32/gateway telemetrisi MQTT'ye ulaşabilmeli.
- Veriler Core üzerindeki veritabanına yazılabilmeli.
- Yerel API/web arayüzü erişilebilir olmalı.
- RS485 koordinasyonu Core/atanmış gateway mimarisine göre sürmeli.
- HA tekrar açıldığında entegrasyon/senkronizasyon geri kurulmalı.

Bu test yapılmadan “HA'dan bağımsız” ifadesi doğrulanmış durum olarak kullanılmayacaktır.

## RS485 geçiş sınırı

Mevcut merkezi RS485 tasarım belgesi P4'ü tek RS485 master olarak tanımlar. Bu karar korunur. 2 GB Pi üzerindeki USB–RS485 adaptör testi yalnız laboratuvar/Modbus istemcisi denemesidir; saha omurgasına ikinci master olarak bağlanmayacaktır. BERO Core'un RS485 hattına doğrudan master olması kararı, P4 tek-master mimarisiyle çelişki çözülmeden alınmayacaktır.

## Yedekleme

- Aday araçlar: Restic + Rclone.
- Hedef: Google Drive, şifreli depo.
- Veritabanı yedeği tutarlı snapshot/dump yöntemiyle alınmalı; canlı DB dosyaları gelişigüzel kopyalanmamalıdır.
- Yedekleme başarısızlığı Core'un ana servislerini durdurmamalı; alarm/log üretmelidir.
- Saklama kotası, günlük/haftalık sıklık ve retention politikası Drive kapasitesi belirlendiğinde kararlaştırılacaktır.
- Geri yükleme testi yapılmadan yedekleme sistemi doğrulanmış sayılmaz.

## Bilinmeyenler / açık kararlar

- HA-2'nin SD boot + external data disk yöntemi ve UGREEN USB-SATA/NVMe köprü uyumluluğu fiziksel kurulumla doğrulanacak.
- Longline SSD SMART/sağlık bilgisi henüz yok.
- USB–RS485 adaptörünün USB-serial yonga modeli ve Linux sürücüsü bilinmiyor.
- Pi 4 2 GB üzerinde HA + test araçları kaynak kullanımı ölçülmedi.
- BERO Core için ilk servis seti ve veritabanı hacmi gerçek ihtiyaçla netleştirilecek.
- Google Drive kapasitesi ve retention henüz belirlenmedi.
