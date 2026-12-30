# MOD6-GRV001 — 2 GB Raspberry Pi 4 üzerinde HA kurulumu ve geçiş doğrulaması

- **Durum:** AÇIK / yalnız plan
- **Öncelik:** Yüksek
- **Fiziksel platform:** Raspberry Pi 4 2 GB, orijinal ekranlı kasa
- **Depolama:** UGREEN USB kutusunda Surface SSD 256 GB; mevcut bölüm/disk içeriği korunacaksa önce yedek ve kimlik kontrolü gerekir. HAOS kurulum yöntemi seçilmeden biçimlendirme yapılmayacak.
- **Korunan sistem:** Argon Pi 4 8 GB + Longline SSD üzerinde mevcut HA; bu görev boyunca dokunulmayacak.

## Amaç

Yeni HA sistemini mevcut PREBERO/HA sistemini bozmadan kurmak ve geçişe hazır olduğunu kanıtlamak.

## Kapsam

1. Pi, kasa, güç kaynağı, SD kart ve UGREEN/SSD fiziksel kontrolü.
2. SSD model/kapasite/bağlantı ve silinecek disk kimliğinin iki kez teyidi.
3. HAOS kurulum/boot/data-disk yöntemi kararı.
4. İlk açılış, ağ/IP/hostname çakışması kontrolü.
5. Depolama alanının gerçekten harici SSD üzerinde olduğunu doğrulama.
6. ESPHome Builder erişimi ve seçilen ESP cihazlarının kontrollü taşınması.
7. Sensör değerleri, loglar ve bağlantı kararlılığı kontrolü.

## Kabul ölçütleri

- HA-2 en az 24 saat kararlı çalışır.
- HA-1 ile hostname/IP çakışması yoktur.
- Depolama ekranı ve host disk bilgisi harici SSD'yi doğrular.
- En az bir ESPHome cihazı tek HA'ya bağlı ve telemetri akışı kararlıdır.
- Geri dönüş için HA-1 çalışır durumda tutulur; kullanıcı açık onay vermeden kapatılmaz.
- Kurulum/boot/data disk yöntemi ve gerçek cihaz logları raporlanır.

## Güvenlik ve sınırlar

- Disk silme/formatlama öncesi tam aygıt kimliği ve hedef bölüm doğrulanır.
- Argon SSD kesinlikle hedef disk seçilmez.
- Aynı ESPHome node iki HA'ya eşzamanlı bağlanmaya zorlanmaz.
- Başarısız kurulum halinde HA-1'e geri dönülür; eski sistem değiştirilmez.

## Kayıt alanları

Bu görev altında `LOG/` ve `RAPOR/` klasörleri kullanılacaktır. Gerçek terminal çıktıları ve test sonuçları kullanıcıdan alındığı haliyle saklanır.
