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

## 2026-11-30 — MOD5-GRV001 açılışı ve mimari V1.0

- **Görev kimliği:** MOD5-GRV001
- **Çalışma / deneme:** BERO Enerji Ölçer için ESP32-P4, RN130424 gerilim trafosu, SCT013 akım sensörü, analog ön uç, ADC, yazılım katmanları ve haberleşme ayrımı tanımlandı.
- **Gözlenen sonuç:** Bu kayıt mimari kararıdır; donanım testi, kod derlemesi veya ölçüm sonucu değildir.
- **Edinilen tecrübe:** Önceki ZMPT101B çalışmasının açık gerilim/genlik sorunları, MOD5'in yeni ürün mimarisine doğrudan deney sonucu olarak taşınmamalıdır. RN trafonun tam VA değeri ve pinleri de fiziksel ürün/datasheet üzerinden doğrulanmalıdır; eldeki notlarda 2 VA ve 20 VA çelişkisi vardır.
- **Teknik karar:** İlk gerilim algılama yolu RN130424 olacaktır. İlk geliştirme ekransız ESP32-P4 üzerinde yürütülür; PREBERO'da Wi-Fi/Home Assistant, BERO saha mimarisinde RS485 kullanılır. İlk aşamada dalga şekli okuma, iki ZMPT101B ile çift kanal karşılaştırması ve PF hesabı yapılmaz. ZMPT101B, MOD2-GRV002 kapsamında korunur; MOD5'te ileride ayrı karar ile değerlendirilebilir.
- **İlgili kayıtlar:** [MOD5-GRV001 görev tanımı](GOREVLER/MOD5-GRV001/GOREV.md), [Mimari V1.0](GOREVLER/MOD5-GRV001/MIMARI-V1.0.md)
- **Durum:** TASARIM KARARI — donanım doğrulaması, firmware ve fiziksel test başlamadı.
