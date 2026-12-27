# BERO — CH1 Haberleşme ve 10 W Lamba Yükü Testi

- **Kayıt tarihi:** 2026-12-27
- **Durum:** TEST AÇILDI — donanım bağlantısı ve çalıştırma henüz yapılmadı.
- **Bağlantılı test:** [CH1 İlk Haberleşme Testi](./RS485-HA-P4-ESP32S3-CH1-ILK-HABERLESME-TESTI.md)
- **Amaç:** HA'dan verilen CH1 aç/kapat komutunun Bero haberleşme yolu üzerinden ESP32-S3'e ulaşmasını, rölenin 10 W lamba yükünü anahtarlamasını ve sonucun HA'ya geri dönmesini denemek.

## 1. Test donanımı

- Home Assistant
- Waveshare 2-CH RS485 TO ETH (B)
- ESP32-P4
- Waveshare ESP32-S3-Relay-6CH (SKU 26756)
- 10 W lamba ve buna uygun, kapalı/korumalı lamba duyu
- Uygun koruma elemanları ve yalıtılmış test bağlantısı

ESP32-S3 üzerinde üreticinin hazır firmware'i kullanılmayacak; CH1 için kendi test firmware'imiz çalışacak.

## 2. Test bağlantı yolu

```text
Home Assistant
    │ Ethernet
    ▼
Waveshare 2-CH RS485 TO ETH (B)
    │ Ethernet / RS485 geçişi — test edilecek
    ▼
ESP32-P4 — tek RS485 master
    │ RS485
    ▼
ESP32-S3-Relay-6CH — kendi firmware'imiz
    │ CH1 röle kontağı
    ▼
10 W lamba
```

Şebeke beslemesi ve röle kontak bağlantısı, lamba ve röle kartının gerçek bağlantı şeması esas alınarak ayrı, güvenli bir güç devresi olarak kurulacaktır. Bu testte yalnızca CH1 kullanılacaktır.

## 3. Test senaryosu

1. HA arayüzünden **CH1 AÇ** komutu verilir.
2. Komut Waveshare üzerinden P4'e ulaşır.
3. P4, komutu RS485 üzerinden S3'e iletir.
4. S3 CH1 rölesini etkinleştirir; lamba yanar.
5. S3, P4'e **CH1 AÇILDI** yanıtı verir.
6. P4 sonucu HA'ya aktarır; HA **CH1: AÇIK** gösterir.
7. HA'dan **CH1 KAPAT** komutu verilir.
8. S3 CH1 rölesini bırakır; lamba söner.
9. S3 **CH1 KAPANDI** yanıtını P4'e gönderir; HA **CH1: KAPALI** gösterir.

HA'da gösterilen durum, yalnızca komutun gönderildiğini değil, S3'ün röle çıkışına ilişkin onayını temsil etmelidir. Lamba ışığının yanması/sönmesi ayrıca gözle kontrol edilerek kaydedilir.

## 4. Güvenlik ve yük sınırı

- 10 W değeri tek başına güvenli anahtarlama garantisi değildir. Lamba LED ise sürücü kondansatörleri nedeniyle ilk enerjilenme anında nominal akımın üzerinde ani akım (inrush) oluşabilir.
- Röle kontaklarının AC gerilim, yük tipi ve ani akım sınırları üretici dokümanından doğrulanmadan şebeke yükü bağlanmaz.
- Şebeke tarafı bağlantı; uygun sigorta/koruma, kapalı yalıtımlı muhafaza, çekme emniyeti ve dokunmaya karşı koruma ile kurulmalıdır. Açıkta 230 V iletken bırakılmaz.
- Şebeke bağlantısını yetkin kişi yapmalı; bağlantı enerjisizken kurulup kontrol edilmeli ve güvenli muhafaza kapatılmadan enerji verilmemelidir.
- Bu test motor veya klape testi değildir; 10 W lamba yalnızca küçük bir gösterge yüküdür.

## 5. Başarı ölçütleri

- [ ] HA'dan CH1 AÇ komutu P4'e ulaşıyor.
- [ ] P4 komutu RS485 üzerinden S3'e iletiyor.
- [ ] CH1 rölesi etkinleşiyor ve lamba yanıyor.
- [ ] S3'ün CH1 AÇILDI yanıtı P4'e ulaşıyor.
- [ ] HA CH1 durumunu AÇIK gösteriyor.
- [ ] HA'dan CH1 KAPAT komutu aynı yolu izliyor.
- [ ] CH1 rölesi bırakıyor ve lamba sönüyor.
- [ ] S3'ün CH1 KAPANDI yanıtı P4'e ulaşıyor.
- [ ] HA CH1 durumunu KAPALI gösteriyor.
- [ ] Waveshare entegrasyonu P4'ün tek RS485 master kuralını ihlal etmiyor.

## 6. Gerçek log ve gözlem kaydı

Test çalıştırıldığında tarih/saat ile şu veriler eklenecek:

- HA komut gönderim/alım logu
- P4 Ethernet alım ve RS485 TX/RX logu
- S3 komut alımı, CH1 GPIO/röle komutu ve yanıt logu
- HA'da görülen son durum
- Lamba gözlemi: yandı / söndü
- Hata, timeout veya tekrar deneme sayısı

**Şu anda gerçek test logu veya başarılı sonuç yoktur.** Test tamamlandığında gerçek log ve teknik yorumu bu dosyaya eklenecek; temsili log gerçek kanıt olarak kullanılmayacak.

## 7. Sonuç

- **Sonuç:** BEKLEMEDE — test henüz çalıştırılmadı.
- **Yük:** Kullanıcının temin ettiği 10 W lamba; lamba teknolojisi henüz kayıtlı değil.
- **Yazılım:** ESP32-S3 ve P4 için minimal özel test yazılımı hazırlanacak.
- **Açık doğrulamalar:** Röle kontaklarının lamba tipine uygunluğu ve Waveshare–P4 veri yolunun tek-master mimarisini koruması.
