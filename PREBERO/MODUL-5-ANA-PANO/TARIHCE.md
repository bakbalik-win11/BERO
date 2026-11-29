# Modül 5 – Ana Pano – Tarihçe

Bu dosya modülün görevleri boyunca edinilen tecrübeyi ve gelişim sürecini kronolojik olarak kaydeder.

## Kayıt standardı

Her kayıt aşağıdaki bilgileri içermelidir:

- **Tarih:**
- **Görev kimliği:**
- **Çalışma / deneme:**
- **Gözlenen sonuç:**
- **Edinilen tecrübe:**
- **Teknik karar:**
- **İlgili kayıtlar:** YAML sürümü, LOG ve RAPOR yolları

Başarısız, sonuçsuz veya henüz doğrulanmamış çalışmalar da kaydedilir. Sonuçlar olduğundan başarılı veya doğrulanmış gösterilmez. **Tarihçe, test loglarının veya raporların kopyası değildir.** Log ve raporların ne gösterdiğini, bunlardan ne öğrenildiğini ve hangi teknik sonuca/karara ulaşıldığını özetler. Ham loglar ve ayrıntılı raporlar kendi sürüm klasörlerinde korunur; tarihçe ilgili kayıtlara referans verir.

---

## Kronolojik kayıtlar

Henüz bu PREBERO çalışma düzeninde kayda alınmış modül geçmişi bulunmuyor. Yeni çalışmalar tamamlandıkça kayıtlar buraya eklenecek.


## 2026-11-30 — MOD5-GRV001 açılışı

- **Görev kimliği:** MOD5-GRV001
- **Çalışma / deneme:** Mevcut Codex üretimi ESP32-P4 kodunun incelenmesi ve ilk gerilim kanalı teşhis planı tanımlandı. İlk geliştirme hedefi ekransız ESP32-P4 kartı olarak belirlendi; 7 inç ekranlı P4 kartı sonraki görüntüleme aşamasına bırakıldı.
- **Gözlenen sonuç:** Henüz bu görev kapsamında yeni bir donanım testi veya ölçüm yapılmadı. PZEM-004T'nin değerleri kullanıcı deneyiminde sağlıklı/tutarlı, canlı tepki süresi ise yavaş olarak değerlendirildi. BERO'nun önceki gerilim ölçümündeki saçılma/hata henüz teşhis edilmiş değil.
- **Edinilen tecrübe:** FNIRSI True RMS multimetresi, PZEM-004T ve üç multimetre karşılaştırma araçları olarak kullanılacak. Referans cihazlar katsayı üretmek veya ölçümü bir cihaza uydurmak için kullanılmayacak.
- **Teknik karar:** PREBERO geliştirme aşamasında ekransız P4'ten Wi-Fi ile Home Assistant'a veri aktarılacak. BERO saha sürümünün normal haberleşmesi RS485 olacak; ölçüm/analiz katmanı haberleşme katmanından bağımsız tutulacak. İlk inceleme yalnız gerilim kanalında, ham ADC verisinden başlayacak. Katsayı/PF düzeltmesi yapılmayacak.
- **İlgili kayıtlar:** [MOD5-GRV001 görev tanımı](GOREVLER/MOD5-GRV001/GOREV.md)
- **Durum:** PLANLANDI — test, log ve doğrulama henüz yapılmadı.
