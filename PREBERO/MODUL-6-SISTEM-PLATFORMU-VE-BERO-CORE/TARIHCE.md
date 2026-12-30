# Modül 6 — Tarihçe

## 2026-12-30 — Modül açılışı ve hedef platform kararı

- Kullanıcı kararıyla sistem platformu, HA geçişi, RS485 testleri, BERO Core dönüşümü ve ekran/terminal envanteri için ayrı Modül 6 açıldı.
- 2 GB Raspberry Pi 4 + orijinal ekranlı kasa + UGREEN kutusundaki 256 GB Surface SSD, yeni Home Assistant/test istasyonu adayıdır.
- Argon kasadaki Raspberry Pi 4 8 GB ve Longline SSD (256.060.514.304 byte; model Longline SSD; seri 30110378100031) mevcut HA çalıştığı için geçiş doğrulanana kadar korunacaktır. Sonraki hedef BERO Core'dur.
- Waveshare USB TO RS485 adaptörü 2 GB Pi üzerinde test edilecek. Fotoğraftaki terminal etiketleri GND, A/+, B/- olarak okunuyor; USB-serial çip/sürücü ve gerçek port henüz doğrulanmadı.
- Yedekleme hedefi Google Drive dış lokasyonudur; Restic + Rclone aday araçlardır. Drive kotası daha sonra belirlenecek. Şifreleme, geri yükleme ve zamanlama henüz uygulanmadı.
- Ekran/terminal donanımları envantere kaydedildi. Kullanıcı kararı olmadan hiçbir ekrana oda, konum veya kesin kullanım rolü atanmayacaktır.
- Bu kayıt plan ve kullanıcı bildirimi düzeyindedir; hiçbir kurulum, RS485 haberleşmesi veya BERO Core servisi fiziksel olarak tamamlanmış sayılmaz.

## 2026-12-30 — MOD6-GRV005 tekli sesli asistan prototipi açıldı

- Kullanıcı onayıyla ESP32-S3 SuperMini tabanlı **tek adet** masaüstü sesli asistan prototipi görevi açıldı: [MOD6-GRV005](GOREVLER/MOD6-GRV005/GOREV.md).
- Örnek donanım adayı: ESP32-S3 SuperMini + INMP441 I²S mikrofon + MAX98357A I²S amplifikatör + hoparlör + 5 V besleme.
- İlk entegrasyon hedefi ESPHome Voice Assistant üzerinden Home Assistant Assist'tir. Bu ilk örnek HA bağımlılığını kaldırmaz; BERO Core'a doğrudan ses entegrasyonu ayrı gelecek çalışma olacaktır.
- Kartın tam varyantı, flash/PSRAM kapasitesi, GPIO haritası ve I²S bağlantıları henüz doğrulanmadı. Bu nedenle pin numarası atanmadı ve YAML hazırlanmadı.
- İlk test sırası: kart/bellek/pin doğrulama → mikrofon ve hoparlörü ayrı test etme → HA Assist push-to-talk oturumu → kaynaklar yeterliyse Micro Wake Word denemesi.
- ESPHome'un I²S microphone/speaker ve Voice Assistant bileşenleri ile Micro Wake Word kabiliyetleri üretici dokümantasyonuna göre araştırıldı. Topluluk örnekleri olası uygulama yaklaşımını gösterir; kullanıcının kartında çalıştığına dair kanıt değildir.
- Henüz fiziksel kurulum, derleme, yükleme veya runtime logu yoktur. Görev AÇIK / hazırlık ve donanım teyidi bekliyor durumundadır.

