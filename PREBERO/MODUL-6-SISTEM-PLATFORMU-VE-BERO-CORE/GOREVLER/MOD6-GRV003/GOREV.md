# MOD6-GRV003 — Argon Pi 4 8 GB üzerinde BERO Core dönüşümü

- **Durum:** BEKLEMEDE — MOD6-GRV001 HA geçiş doğrulamasına bağlı
- **Platform:** Argon kasa, Raspberry Pi 4 8 GB, Longline SSD 256 GB
- **Mevcut SSD tespiti:** Linux `/dev/sda`; model Longline SSD; seri `30110378100031`; kapasite 256.060.514.304 byte; revizyon H230424a. HA data bölümü /dev/sda8 olarak raporlandı.
- **Mevcut kullanım:** Çalışan HA. Dönüşüm öncesi gerekli yedekler ve HA-2 doğrulaması zorunlu.

## Amaç

Argon'u HA'dan bağımsız BERO Core Linux sunucusuna dönüştürmek.

## Geçiş kapıları

1. MOD6-GRV001 kabul ölçütleri karşılanmalı.
2. HA yapılandırması/yedekleri alınmalı ve geri yükleme planı doğrulanmalı.
3. Argon üzerindeki HA'nın artık ana HA olmadığı kullanıcıyla teyit edilmeli.
4. Raspberry Pi OS Lite 64-bit kurulumundan önce doğru SSD kimliği yeniden doğrulanmalı.
5. İşletim sistemi ve her BERO servisi ayrı ayrı kurularak test edilmeli.

## İlk servis adayları

- Docker Engine + Compose
- Mosquitto (bağımsız MQTT broker)
- PostgreSQL
- FastAPI / BERO API
- Cihaz kataloğu ve haberleşme servisi
- Log/izleme ve yedekleme

TimescaleDB, Grafana, Nginx gibi ek servisler ihtiyaç kanıtlanmadan ilk kurulum kapsamına alınmayacaktır.

## Yedekleme

Restic + Rclone üzerinden şifreli Google Drive dış lokasyon yedeği adaydır. Drive kotası ve retention daha sonra belirlenecek. İlk kurulumda harici diske mecburiyet yoktur; ancak geri yükleme testi zorunludur.

## Kabul ölçütleri

- BERO Core HA kapalıyken temel telemetri, MQTT, DB ve yerel API işlevlerini sürdürür.
- Core yeniden başlatıldığında servisler otomatik açılır.
- Veritabanı yedeği alınır ve temiz bir test ortamına geri yüklenir.
- Google Drive bağlantısı kesildiğinde Core çalışmaya devam eder ve yedekleme hatasını kaydeder.
- Test logları ve yorumlu rapor saklanır.
