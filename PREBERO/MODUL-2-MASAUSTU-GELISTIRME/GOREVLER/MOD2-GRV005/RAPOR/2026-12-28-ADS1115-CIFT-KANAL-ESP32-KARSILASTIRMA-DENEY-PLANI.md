# MOD2-GRV005 — ADS1115 çift kanal / iki ESP32 karşılaştırma deney planı

- **Tarih:** 2026-12-28
- **Durum:** AÇIK DENEY PLANI — henüz fiziksel test, firmware veya ölçüm sonucu yok.
- **Amaç:** 5A/1V ve 15A/1V SCT013 sensörlerinin aynı yüklerde A0-A1 ve A2-A3 üzerinden tek ADS1115/tek ESP32 ile okunmasının, tek kanal referansına ve iki ayrı ESP32+ADS1115 düzenine göre etkisini belirlemek.

## Hipotez
Önceki gözlemlerdeki değer bozulması sensörlerden ziyade ADS1115 MUX/kanal geçişi, dönüşüm sırası, örnekleme hızı veya aynı ESP32 üzerindeki zamanlamayla ilişkili olabilir. Bu henüz kanıtlanmamıştır.

## A/B/C test matrisi
- **A:** Tek ESP32 + tek ADS1115; 5A sensör A0-A1, 15A sensör A2-A3; kanallar ardışık taranır.
- **B:** Tek ESP32 + tek ADS1115; önce yalnız 5A, sonra yalnız 15A sensör tek kanalda ölçülür.
- **C:** İki ESP32 + iki ADS1115; iki sensör aynı kararlı yükte bağımsız zincirlerle aynı anda ölçülür.

ADS1115 tek ADC çekirdeği ve MUX içerir. A0-A1 ve A2-A3 gerçek eşzamanlı örneklenmez. C düzeninde iki ayrı ADC/ESP zinciri kullanılır; cihaz saatleri otomatik olarak eşzamanlı kabul edilmez.

## Önceki yük basamakları
| Önceki yük etiketi | Önceki PZEM akımı |
|---|---:|
| 27,40 W | 0,111 A |
| 44,50 W | 0,195 A |
| 100 W | 0,473 A |
| 1520 W | 6,827 A |
| Yüksek basamak | 13,90 A |

Her basamakta PZEM akımı yeniden ölçülür. Eski akım değerleri yeni test sonucu değildir. 5A sensörün nominal sınırının üzerindeki yükler zorunlu değildir; güvenli test koşulları sağlanmadan uygulanmayacaktır.

## Log gereksinimleri
Her kanal için signed raw count min/max/ortalama, diferansiyel V min/max/RMS, Irms, SPS, örnek sayısı, pencere, PGA/data rate/MUX, kanal sırası, dönüşüm zamanları, I2C hata, timeout, clipping ve geçerli pencere oranı kaydedilir. C düzeninde iki cihazın yerel zamanları ve yük kararlılığı ayrıca not edilir.

## Güvenlik
CT sekonder/burden yolu primer akımı varken açık bırakılmaz. Dahili burden doğrulanmadan harici burden eklenmez. ADS1115 pinlerinin GND'ye göre gerilim ve ortak-mod sınırları kontrol edilmeden bağlantı yapılmaz. İki ESP/ADS sisteminin ortak GND ve USB bağlantıları toprak döngüsü açısından değerlendirilir.

## Şu anki sonuç
Henüz ölçüm sonucu yoktur. Bu dosya yalnızca deney planıdır; kanal çoklama etkisi veya sensör hatası kanıtlanmış değildir. İlk sonraki iş, gerçek ADS adresleri ve bağlantıları doğrulamak, ardından ayrı deney YAML'ını oluşturmaktır.
