# BERO — İlk Haberleşme Testi: HA → Waveshare → P4 → RS485 → ESP32-S3 (CH1)

- **Kayıt tarihi:** 2026-12-27
- **Durum:** TEST AÇILDI — henüz uygulanmadı.
- **Öncelik:** Bağımsız / uygun donanım hazır olduğunda yapılabilir.
- **Amaç:** Bero haberleşme yolunu tek röle kanalı üzerinden uçtan uca doğrulamak.
- **Kapsam dışı:** Klape motor sürüşü, limit anahtarları, çoklu motor mantığı, kalıcı durum, olay kuyruğu ve genel Bero protokolünün tamamı.

## 1. Test donanımı

- Home Assistant
- Waveshare 2-CH RS485 TO ETH (B)
- ESP32-P4
- Waveshare ESP32-S3-Relay-6CH (SKU 26756)

ESP32-S3-Relay-6CH üzerinde üreticinin hazır firmware'i kullanılmayacaktır. Test için kendi basit Bero uyumlu firmware'imiz yazılacaktır.

## 2. Bağlantı ve görevler

Hedef veri yolu:

```text
Home Assistant
    │ Ethernet
    ▼
Waveshare 2-CH RS485 TO ETH (B)
    │ RS485 — entegrasyon davranışı test edilecek
    ▼
ESP32-P4 — tek RS485 master / koordinatör
    │ RS485
    ▼
ESP32-S3-Relay-6CH — test slave
    │
    └── CH1 röle çıkışı
```

**Mimari kural:** P4 tek RS485 master olarak kalır. Waveshare'in Ethernet tarafından aldığı veriyi P4'ün izni ve koordinasyonu dışında saha RS485 hattına aktarmasına izin verilmez. Bu nedenle Waveshare'in seçilen çalışma modu ve P4 ile veri alışveriş yöntemi testin doğrulanacak ana noktalarındandır.

## 3. Asgari komut/yanıt senaryosu

1. Home Assistant üzerinden **CH1 AÇ** komutu gönderilir.
2. Komut Waveshare/Ethernet yolu üzerinden P4'e ulaşır.
3. P4, CH1 açma komutunu RS485 üzerinden ESP32-S3'e gönderir.
4. ESP32-S3 kendi firmware'iyle CH1 çıkışını aktif eder.
5. ESP32-S3, P4'e **CH1 AÇILDI** yanıtını gönderir.
6. P4 yanıtı Home Assistant'a iletir.
7. Home Assistant arayüzünde **CH1: AÇIK** görülür.

Aynı akış **CH1 KAPAT → CH1 KAPANDI → CH1: KAPALI** için tekrarlanır.

İlk testte mesaj isimleri açıklayıcı metinlerdir; gerçek kablo protokolünün çerçeve biçimi, adres alanı, sıra/istek kimliği ve hata kontrolü uygulama öncesinde belirlenecektir. Test başarılı olursa bu küçük mesajlaşma Bero'nun ortak protokol tanımına taşınır.

## 4. Başarı ölçütleri

- [ ] HA'dan CH1 AÇ komutu verilebiliyor.
- [ ] Komut P4'e ulaşıyor.
- [ ] P4 komutu RS485 üzerinden S3'e iletiyor.
- [ ] S3 CH1 fiziksel çıkışını değiştiriyor.
- [ ] S3'ün yanıtı P4'e ulaşıyor.
- [ ] P4 yanıtı HA'ya iletiyor.
- [ ] HA CH1 durumunu AÇIK gösteriyor.
- [ ] Aynı uçtan uca akış CH1 KAPAT için de çalışıyor ve HA KAPALI gösteriyor.
- [ ] Waveshare, P4'ün tek-master kuralını ihlal edecek şekilde bağımsız RS485 vericisi gibi davranmıyor.

## 5. Log ve kanıt kaydı

Test çalıştırıldığında aşağıdaki aşamaların gerçek logları zaman damgasıyla kaydedilecek:

- HA komutunun gönderilmesi ve P4'te alınması
- P4'ün RS485 TX çerçevesi
- S3'ün aldığı komut ve CH1 çıkış sonucu
- S3'ün RS485 yanıtı
- P4'ün yanıtı eşlemesi ve HA'ya iletmesi
- HA'da görülen son durum
- Timeout, CRC veya bağlantı hataları (oluşursa)

Her logun altına neyi kanıtladığı ve varsa hatanın hangi katmanda olduğu yazılacak. **Henüz gerçek test yapılmadığından bu kayıtta örnek/temsili başarılı log bulunmaz.**

## 6. Test sonucu

- **Sonuç:** BEKLEMEDE — test henüz çalıştırılmadı.
- **Doğrulanan donanım bağlantısı:** Henüz yok.
- **Gerçek log:** Henüz yok.
- **Açık konu:** Waveshare'in Ethernet–P4 veri yolunun, P4'ün RS485 master yetkisini koruyacak biçimde yapılandırılması.

## 7. Sonraki adım

Önce donanımlar fiziksel olarak bağlanır. Ardından S3 için yalnızca CH1 ON/OFF komutlarını alan ve sonucu P4'e bildiren minimal firmware; P4 için de tek isteği alıp RS485'e ileten ve yanıtı HA'ya döndüren minimal yazılım hazırlanır. İlk başarıdan önce diğer kanallar ve motor kontrolü eklenmez.
