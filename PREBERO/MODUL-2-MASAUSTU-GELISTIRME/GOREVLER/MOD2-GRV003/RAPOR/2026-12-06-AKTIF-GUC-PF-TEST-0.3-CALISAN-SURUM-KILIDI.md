# 2026-12-06 — AKTIF-GUC-PF-TEST-0.3-CALISAN sürüm kilidi

## Sürüm kararı
- Durum: **ÇALIŞAN KOD SNAPSHOT'I — fan testi öncesi referans**
- Firmware: `KOD/AKTIF-GUC-PF-TEST-0.3-CALISAN/esp32d2.yaml`
- Önceki faz-adayı kopyası: `KOD/AKIM-KATSAYI-TEST-0.3-FAZ-ADAYI/esp32d2.yaml`
- Bağımsız akım/gerilim referansı: `KOD/AKIM-KATSAYI-TEST-0.2/esp32d2.yaml`
- Bu snapshot, 6 Aralık 2026 tarihinde ESP32D2 üzerinde derlenip çalıştırılan 0.3 YAML'nin ölçüm mantığını aynen korur. Kopyadaki tek içerik değişikliği sürüm başlığında ve en üst açıklama satırlarında çalışan snapshot durumunun belirtilmesidir; ölçüm kodu, sabitler, sensörler veya lambda değiştirilmemiştir.
- 0.2 ve 0.3 FAZ-ADAYI arşivleri değiştirilmemiştir.
- Bu, Git commit geçmişinde ayrı dosya/klasörle sabitlenmiş çalışan sürüm adıdır; Git referansı/tag nesnesi değildir.

## Derleme ve cihaz çalışma kanıtı

### ESPHome / ESP32D2 runtime
- ESPHome sürümü: 2026.11.2.
- Cihaz: ESP32 revizyon 3.1.
- Derleme zamanı: 2026-12-06 12:20:40 +0300.
- API bağlantısı başarılı.
- İlk runtime kaydında 15 ardışık geçerli ölçüm penceresi.
- Her pencerede N=55; efektif örnekleme hızı ortalama 272.9 sample/s (271.5–273.9).
- Ölçüm penceresi 0.201–0.203 s.
- İki ADS1115 için I2C hata ve conversion timeout: 0.
- Akım ve gerilim ölçüm geçerliliği: bütün görünen pencerelerde 1.

Ayrıntılı ham log: `RAPOR/KAYIT/2026-12-06-AKIM-KATSAYI-TEST-0.3-RUNTIME-LOG.log`.

### Akkor ampul denemesi
15 pencerenin ortalamaları:
- Vrms: 230.045 V
- Irms: 0.1929 A
- Praw: 7.902 W
- P80: 44.165 W
- VA: 44.373 VA
- PFraw: 0.1781
- PF80: 0.9953

P80, daha önceki PZEM veri setindeki yaklaşık 43.94 W referans seviyesine yakındır. Ancak ilk 12:22 runtime logunda PZEM ile eşzamanlı kayıt bulunmadığından bu test tek başına eşzamanlı PZEM doğrulaması olarak kabul edilmez.

Ayrıntılı rapor: `RAPOR/2026-12-06-AKIM-KATSAYI-TEST-0.3-RUNTIME-DOGRULAMA.md`.

### 3 LED yükü — PZEM olay kayıtlarıyla eşleştirme
Kararlı yük döneminde 106 PZEM aktif güç değişim kaydı, ±1.5 saniye içinde en yakın BERO örneğiyle eşleştirilmiştir. Bu, Home Assistant history kayıtlarıyla yapılan zaman yakınlığı eşleştirmesidir; ADC seviyesinde tam eşzamanlı örnekleme değildir.

| Ölçüm | BERO | PZEM | BERO farkı |
|---|---:|---:|---:|
| Vrms | 228.131 V | 228.175 V | -0.020% |
| Irms | 0.15220 A | 0.15325 A | -0.682% |
| Aktif güç | 26.447 W (P80) | 26.086 W | +1.385% |
| Görünür güç | 34.722 VA | 34.975 VA* | -0.699% |
| PF | 0.76150 (PF80) | 0.74547 | +2.150% |

*PZEM VA, PZEM V ve I ortalamalarının çarpımından türetilmiştir; bağımsız VA sensör kaydı değildir.

Faz düzeltmesiz ortalamalar: Praw 5.250 W, PFraw 0.15163. +80° düzeltmeli ortalamalar: P80 26.447 W, PF80 0.76150.

Ayrıntılı rapor: `RAPOR/2026-12-06-3LED-YUKU-AKTIF-GUC-PF-CAPRAZ-DOGRULAMA.md`.
Eşleştirilmiş veri: `RAPOR/KAYIT/2026-12-06-3LED-PZEM-EVENT-ESLESTIRILMIS-VERI.csv`.

## Çalışan sürümde sabit tutulan değerler
- SCT akım katsayısı: `K = 27.0829 A/V`.
- RN gerilim ölçeği: `1420.4`.
- Faz düzeltme adayı: `+80°`.
- ADS1115 akım adresi: `0x48`, A0-A1 diferansiyel.
- ADS1115 gerilim adresi: `0x49`, A0-GND.
- I2C: SDA GPIO21, SCL GPIO22, 400 kHz.
- Örnekleme penceresi: 200 ms.
- Her iki ADS1115: ±2.048 V, 860 SPS, single-shot.

Bu sürüm PZEM'i firmware içinden okumaz. PZEM yalnızca dış referans/karşılaştırma cihazıdır.

## Bilinen sınırlar ve açık işler
1. +80° düzeltme akkor ampul ve test edilen tek 3 LED konfigürasyonunda iyi sonuç verdi. Bu, tüm LED sürücülerinde, fanlarda, motorlarda veya başka yüklerde aynı faz açısının doğru olduğunu kanıtlamaz.
2. **Fan testi henüz yapılmadı.** Bu sürüm fan testi öncesi referans olarak dondurulmuştur; fan sonuçları ayrı rapor ve gerekirse yeni firmware sürümü olarak kaydedilmelidir.
3. 3 LED karşılaştırmasında BERO aktif güç değerlerinin örnekten örneğe değişimi PZEM olay değerlerinden yüksekti. Ortalama uyum iyi olmakla birlikte filtreleme/kararlılık değerlendirmesi sürüyor.
4. Kod incelemesinde iki mantık konusu not edilmiştir: genel ölçüm geçerliliğinin `pf_valid` koşuluna bağlanması; `pf_valid` için 1.02 üst sınırı kullanılırken daha sonra 1.0 üstünde PF'nin NAN yapılması. Bu sürümde bunlar değiştirilmedi. Mevcut akkor/LED kayıtlarında PF değerleri bu çelişkiyi tetiklemedi.
5. Bu sürüm, yapılan iki yük denemesinin sonuçlarıyla **çalışan deneysel sürüm** olarak etiketlenmiştir; evrensel kalibrasyon veya nihai ticari ölçüm cihazı doğrulaması değildir.

## Sonraki deney
- Bu dosyayı değiştirmeden fan yükünde aynı anda BERO ve PZEM V, I, W, VA, PF kayıtları alınmalı.
- Fanın ilk kalkış anı ve kararlı çalışma dönemi ayrı incelenmeli.
- +80° adayının fan yükündeki güç/PF hatası, kararlı dönem ortalaması üzerinden değerlendirilmelidir.
- Fan sonucu alınmadan +80° veya K katsayısı güncellenmemelidir.

## Korunan referanslar
- 0.2 bağımsız akım/gerilim kodu: `KOD/AKIM-KATSAYI-TEST-0.2/esp32d2.yaml`
- 0.3 faz adayı orijinali: `KOD/AKIM-KATSAYI-TEST-0.3-FAZ-ADAYI/esp32d2.yaml`
- Çalışan snapshot: `KOD/AKTIF-GUC-PF-TEST-0.3-CALISAN/esp32d2.yaml`
