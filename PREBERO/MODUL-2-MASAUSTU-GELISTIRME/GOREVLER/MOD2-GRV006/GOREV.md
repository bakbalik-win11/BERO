# MOD2-GRV006 — SCT013 sensör portföyü karşılaştırma deneyleri

- **Açılış tarihi:** 2026-12-28
- **Durum:** AÇIK — ilk aynı-zincir ham RMS karşılaştırması tamamlandı ve kullanım standardı belirlendi; kapsamlı kalibrasyon/lineerlik doğrulamaları açık.
- **Bağlı görev:** MOD2-GRV005 (5A/1V–15A/1V ve ADS1115 örnekleme mimarisi). GRV005 sonuçları bu görevdeki sensör karşılaştırmalarına başlangıç referansı olabilir; ancak yeni testlerde her koşul yeniden ölçülür.
- **Amaç:** BERO sensör portföyündeki 15A/1V, 30A/1V ve 100A sınıfı sensörleri aynı yük koşullarında karşılaştırmak; düşük/orta akım algılama, lineerlik, tekrarlanabilirlik, ADC headroom ve kullanım aralığı açısından uygun sensör adaylarını belirlemek.
- **Koruma:** MOD2-GRV003 kapalıdır ve yeniden açılmaz. M2-REF-01 ile mevcut çalışan YAML'lar değiştirilmez. Her sensör/deney için ayrı kopya, log, ham veri ve rapor tutulur.

## 0. Tamamlanan ilk karşılaştırma — aynı ESP32 + aynı ADS1115

5A/1V, 15A/1V, 30A/1V ve 100A/1V sensörler aynı ESP32D2 + ADS1115 + BERO ölçüm zincirine sırayla bağlanarak karşılaştırıldı. Karşılaştırma büyüklüğü ham RMS gerilimi; amper katsayısı kullanılmadı. 10 W / yaklaşık 0,045 A sonuçları: 5A 8,127 mV; 15A 2,476 mV; 30A 1,573 mV; 100A yaklaşık 0,580 mV. 100A için 0,120 A ve 0,4725 A ek CSV noktaları da analiz edildi.

Kullanıcı tarafından fiziksel incelenen burden düzenleri: 30A tek 82 Ω; 100A 22 Ω // 2200 Ω = 21,78 Ω. 5A/390 Ω ve 15A/120 Ω değerleri fiziksel doğrulama değil, önceki matematiksel tahmindir.

**İlk BERO kullanım standardı:** ana pano 100A/1V; mutfak fırını/yüksek güçlü özel hatlar 30A/1V; standart ev hatları 15A/1V; eldeki 3 adet 5A/1V özel masaüstü/hassas deneylerde korunur.

Ayrıntılı istatistik, nominal teori kıyası ve sınırlamalar: [2026-12-28 ham RMS portföy raporu](RAPOR/2026-12-28-SCT013-AYNI-ESP32-ADS1115-HAM-RMS-PORTFOY-SONUCLARI.md). Deneyin amacı, yöntemi, teori kıyası, burden değerlendirmesi ve nihai kararı içeren [ayrıntılı deney raporu](RAPOR/2026-12-28-MOD2-GRV006-DENEY-RAPORU-SCT013-DUSUK-AKIM-HAM-RMS.md).

## 1. Deney serisi ve sırası

### GRV006-A — SCT013 30A/1V ↔ 15A/1V
- İki ayrı ESP32 + iki ayrı ADS1115 ile aynı kararlı yükte karşılaştırma.
- Her sensör kendi tek kanallı zincirinde önce tek başına baz çizgisi, ardından iki zincir birlikte çalışırken ölçülür.
- 30A/1V sensörün depo donanım kaydındaki nominal oranı 30 A / 1 V'tur; bu yalnız başlangıç ölçeğidir, kalibrasyon sonucu değildir.
- 15A/1V katsayısı ve ham karakterizasyon verisi, test öncesinde kullanıcı tarafından sağlanan gerçek kayıtla sabitlenir. Veri depoya eklenmeden katsayı doğrulanmış sayılmaz.

### GRV006-B — SCT013 100A sınıfı ↔ 15A/1V
- Önce 100A sensörün tam model kodu, etiket bilgisi, çıkış tipi (1 V veya mA), dahili/harici burden yapısı, pinout ve nominal oranı doğrulanır.
- 100A sensörün nominal çıkış oranı **100A/1V** olarak kullanıcı tarafından bildirildi. Bu bilgi üretici/etiket doğrulaması ve burden/pinout kontrolünün yerine geçmez.
- Elektriksel uyumluluk ve güvenli burden yolu doğrulanmadan ADS1115/ESP32 bağlantısı veya yük testi yapılmaz.
- Uygunluk onayından sonra iki ayrı ESP32 + ADS1115 ile aynı yükte karşılaştırılır.

### GRV006-C — SCT013 100A sınıfı ↔ 30A/1V
- GRV006-B'de 100A sensörün model/çıkış/burden bilgileri doğrulanıp güvenli ölçüm zinciri kurulmadan başlatılmaz.
- Her iki sensör ayrı ADC zincirinde aynı kararlı yükü ölçer; PZEM her koşulda yeniden referans kaydı sağlar.

## 2. Ortak deney yöntemi

1. Sensör kimliği, etiket fotoğrafı, kablo/fiş sürekliliği ve burden yapısı kaydedilir.
2. ADS1115/ESP32 modeli, I2C adresi, pin eşlemesi, PGA, data rate, ölçüm penceresi ve firmware sürümü sabitlenir.
3. Her sensör tek başına baz çizgisi üretir.
4. İki zincir aynı tek yalıtılmış primer iletkeni ölçerken bağımsız sekonder/burden/ADC devreleriyle birlikte çalıştırılır.
5. Aynı yük basamaklarında PZEM akım/güç referansı yeniden kaydedilir; önceki deneydeki PZEM değerleri yeni ölçüm yerine kullanılmaz.
6. Ham ADC count min/max/ortalama, ham RMS voltaj, hesaplanan Irms, örnek sayısı, efektif SPS, pencere, std/MAD, geçerli pencere oranı, clipping, I2C hata/timeout ve zaman damgaları saklanır.
7. Ham gerilim oranı ve sensör lineerliği, katsayıdan bağımsız incelenir. Katsayı deney sırasında değiştirilmez.
8. Sonuçlar sensör bazında bias, MAE/RMSE, yüzde hata, tekrarlanabilirlik ve ölçüm aralığı ile raporlanır.

## 3. Yük basamakları ve güvenlik

- İlk test düşük ve güvenli yükte başlar; yük kontrollü artırılır.
- 5A/1V sensörün nominal sınırını aşan basamaklar GRV005 güvenlik şartlarına tabidir; bu görevdeki 15A/30A/100A karşılaştırmalarına otomatik olarak taşınmaz.
- Sensörlerin gerçek nominal akım/çıkış sınırları doğrulanmadan yüksek akım adımı belirlenmez.
- CT sekonder/burden yolu primer akımı varken açık bırakılmaz. Bağlantı değişimi akım kesilip sistem enerjisizken yapılır.
- Gerilim çıkışlı SCT013 modellerinde dahili burden doğrulanmadan harici burden eklenmez. Akım çıkışlı modelde uygun burden tasarımı olmadan çalıştırılmaz.
- ADS1115 diferansiyel PGA aralığı kadar her analog pinin GND'ye göre mutlak gerilimi ve ortak-mod koşulu kontrol edilir. PGA seçimi mutlak pin sınırlarını genişletmez.
- İki ESP/ADS zincirinin ortak GND/USB bağlantılarında toprak döngüsü riski değerlendirilir. İzolasyon ve koruma koşulları sağlanmıyorsa test durdurulur.

## 4. Kayıt yapısı

- Görev: `GOREVLER/MOD2-GRV006/GOREV.md`
- Her karşılaştırma için ayrı rapor:
  - `RAPOR/GRV006-A-30A-15A-KARSILASTIRMA.md`
  - `RAPOR/GRV006-B-100A-15A-KARSILASTIRMA.md`
  - `RAPOR/GRV006-C-100A-30A-KARSILASTIRMA.md`
- Her sensör/ESP için ayrı deney YAML'ı `KOD/` altında tutulur; referans YAML üzerine yazılmaz.
- Gerçek ESPHome derleme/runtime logları `LOG/`, değişmeden alınmış CSV/ham kayıtlar `VERI/HAM/`, analiz çıktıları `VERI/ANALIZ/` altında saklanır.
- Gerçek log oluşmadan örnek log, ölçüm sonucu veya başarı kaydı üretilmez.

## 5. Açılış durumu ve ilk sonraki adım

- **Yapılan:** Aynı ESP32 + aynı ADS1115 ile dört sensörün sırayla ham RMS karşılaştırması; 100A sensör için 0,045 A, 0,120 A ve 0,4725 A CSV analizi; ilk kullanım standardı.
- **Henüz yapılmayan:** Tüm akım aralığında kalibrasyon/lineerlik, faz/harmonik etkisi, yüksüz gürültü tabanının ayrıntılı karakterizasyonu ve güvenlik kontrolleri.
- **İlk sonraki iş:** Aynı zincirle farklı akım/yük noktalarında 15A ve 30A sensörleri karşılaştırmak; 100A sensörün 10 W alt sınır davranışını yüksüz taban ve tekrarlarla izlemek. Ayrı ESP32/ADS mimari deneyi istenirse GRV005 altında ayrıca yürütülür.
- **Kabul:** Her iki sensör için aynı yük koşullarında tekrarlanabilir ham RMS ve Irms kayıtları, PZEM referansı, gerçek log/CSV ve sınırlamaları açıklayan rapor bulunmadan deney kapatılmaz.


## 6. Kullanıcı tarafından kararlaştırılan BERO sensör yerleşimi

- Ana pano: 100A/1V.
- Mutfak fırını ve benzeri yüksek güçlü özel hatlar: 30A/1V.
- Diğer standart ev hatları: 15A/1V.
- Özel masaüstü/hassas deneyler: mevcut 3 adet 5A/1V.

Bu yerleşim ilk kullanım standardıdır; sensör seçimi her hattın gerçek maksimum akımına ve güvenli montajına göre ayrıca kontrol edilir. 5A sensörün özel kullanımda avantaj sağlamadığı durumda 15A/1V ile değiştirilmesi değerlendirilebilir.
