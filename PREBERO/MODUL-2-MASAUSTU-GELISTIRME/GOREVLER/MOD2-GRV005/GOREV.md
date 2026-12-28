# MOD2-GRV005 — ADS1115 çift diferansiyel kanal ve ESP32 örnekleme etkileşimi

- **Açılış tarihi:** 2026-12-28
- **Durum:** AÇIK — Yalnız deney planı kaydedildi; fiziksel bağlantı, YAML/firmware, derleme ve ölçüm henüz yapılmadı.
- **Amaç:** SCT013 5A/1V ve 15A/1V sensörlerin aynı yük basamaklarında A0-A1 ve A2-A3 üzerinden tek ADS1115/tek ESP32 ile okunmasının, tek kanal referansına ve iki ayrı ESP32+ADS1115 ile aynı anda okumaya göre değerleri bozup bozmadığını belirlemek.
- **Önceki çalışma:** MOD2-GRV003 kapalıdır. Bu görev yeni bir örnekleme mimarisi deneyidir; eski görevi yeniden açmaz.
- **Referans:** Modül 2 M2-REF-01 ve mevcut BERO ölçüm kodu başlangıç referansıdır. Korunan referans YAML üzerine yazılmayacak; deney YAML'ı ayrı tutulacaktır.

## 1. Deney düzenleri

### A — Tek ESP32 + tek ADS1115, iki diferansiyel kanal
- 5A/1V sensör: A0-A1.
- 15A/1V sensör: A2-A3.
- Aynı ESP32, aynı ADS1115 ve aynı ölçüm penceresinde iki kanal sırayla taranır.
- Kanal dönüşüm başlangıç/bitiş zamanları, tarama sırası ve efektif SPS ayrı kaydedilir.
- ADS1115 tek ADC çekirdeği ve MUX kullanır; iki diferansiyel kanal gerçek anlamda aynı anda örneklenmez.

### B — Tek ESP32 + tek ADS1115, sensörler ayrı ayrı
- Önce yalnız 5A sensör tek diferansiyel kanalda okunur.
- Ardından yalnız 15A sensör aynı kanalda okunur.
- Bu tek-kanal ölçümleri A düzeni için referans oluşturur.

### C — İki ESP32 + iki ADS1115, iki sensör aynı anda
- ESP32-1 + ADS1115: 5A sensör A0-A1.
- ESP32-2 + ADS1115: 15A sensör A0-A1.
- Aynı kararlı yükte iki zincir aynı zaman aralığında ölçüm alır.
- Yerel zaman damgaları ve yük kararlılığı saklanır; cihaz saatlerinin eşzamanlı olduğu varsayılmaz.

## 2. Tekrar edilecek yük basamakları

Önceki karakterizasyondaki yükler hedeflenir; gerçek akım her tekrarda PZEM ile yeniden kaydedilir. Eski değerler yeni deney ölçümü değildir.

| Önceki yük etiketi | Önceki PZEM akımı |
|---|---:|
| 27,40 W | 0,111 A |
| 44,50 W | 0,195 A |
| 100 W | 0,473 A |
| 1520 W | 6,827 A |
| Yüksek basamak | 13,90 A |

6,827 A ve 13,90 A basamakları 5A sensörün nominal akım sınırını aşar. Bunlar otomatik test şartı değildir; uygun ve güvenli test düzeneği teyit edilmeden uygulanmayacaktır. Düşük yük basamakları önceliklidir.

## 3. Her kanal için kaydedilecekler
- ADS1115 signed raw count min/max/ortalama ve örnek sayısı.
- Diferansiyel gerilim min/max/RMS ve hesaplanan Irms.
- PGA, data rate, MUX, I2C adresi, ölçüm modu.
- Kanal başına SPS, pencere süresi, dönüşüm zamanları ve kanal sırası.
- I2C hata, conversion timeout, clipping ve geçersiz pencere sayaçları.
- PZEM akımı/gücü, yük kararlılığı, sensör etiketi ve firmware sürümü.
- C düzeninde her ESP'nin yerel zaman damgası ve örnekleme hızı.

## 4. Analiz
1. B tek-kanal sonuçları sensör bazlı referanstır.
2. A ile B karşılaştırılarak MUX/kanal tarama ve tek ESP zamanlama etkisi ölçülür.
3. C ile B karşılaştırılarak bağımsız ESP+ADS zincirinin etkisi ölçülür.
4. Her yükte sensör bazında yüzde fark, saçılım, efektif SPS, geçerli pencere oranı, clipping ve hata sayaçları raporlanır.
5. Yalnız RMS değerlerinin benzemesi yeterli değildir; ham count ve zamanlama tanıları da karşılaştırılır.

## 5. Güvenlik
- CT sekonder/burden yolu primer akımı varken açık devre bırakılmayacak; bağlantı değişimi enerjisiz ve akım yokken yapılacak.
- Sensörün dahili burden yapısı doğrulanmadan harici burden eklenmeyecek.
- ADS1115 PGA diferansiyel aralığı yanında A0/A1/A2/A3 pinlerinin GND'ye göre gerilim ve ortak-mod koşulları doğrulanacak.
- İki ESP/ADS zincirinin GND ve USB bağlantıları toprak döngüsü açısından kontrol edilecek.
- 5A sensör nominal akım sınırının üzerinde sürekli çalıştırılmayacak. 13,90 A testi zorunlu değildir.

## 6. Durum ve sonraki adım
- **Yapılan:** Deney matrisi ve kayıt gereksinimleri planlandı.
- **Yapılmayan:** Donanım bağlantısı, YAML/firmware, derleme, yükleme, runtime logu ve fiziksel ölçüm.
- **Sonraki adım:** İki ADS1115 modülünün I2C adreslerini, ESP32 kartlarını ve gerçek kablo bağlantılarını doğrula; ardından ayrı deney YAML'ı hazırla. İlk test güvenli düşük yükte yapılır.
- **Kapanış:** A/B/C düzenlerinde gerçek loglar ve yük bazlı karşılaştırma tamamlanıp kullanıcı kararı alındığında.


## 7. Kullanıcının deney sırası kararı — 2026-12-28 (yarın uygulanacak plan)

Kullanıcı, bu gece 15A/1V sensörle birden fazla yükte okuma alıp katsayı belirleme çalışmasının yapıldığını bildirdi. Bu geceki katsayı çalışmasının ham ölçüm tablosu bu görev dosyasına henüz aktarılmadı; yarınki deneyde 15A sensörün bu gece belirlenen katsayısı ve ham verileri referans olarak kullanılacaksa önce kayıt altına alınmalıdır.

### Aşama 1 — İki ayrı ESP32 ile bağımsız ölçüm
- ESP32-1 + ADS1115: SCT013 5A/1V.
- ESP32-2 + ADS1115: SCT013 15A/1V.
- Aynı yük basamakları uygulanır; her basamakta PZEM akımı/gücü kaydedilir.
- İki sistem mümkün olduğunca aynı zaman aralığında ölçüm alır. Yerel zaman damgaları, örnek sayıları ve ölçüm pencereleri loglanır.
- Her ESP için ham ADC count, diferansiyel gerilim RMS, hesaplanan akım RMS, PGA, SPS, clipping, I2C hata/timeout ve geçerli pencere oranı kaydedilir.

### Aşama 2 — Tek ESP32 ile iki sensör
- SCT013 5A/1V: ADS1115 A0-A1.
- SCT013 15A/1V: ADS1115 A2-A3.
- Aynı yük basamakları tekrar uygulanır ve PZEM referansı her basamakta yeniden kaydedilir.
- ADS1115 MUX nedeniyle iki kanalın eşzamanlı değil ardışık örneklendiği dikkate alınır.
- Kanal tarama sırası, dönüşüm süreleri, kanal başına efektif SPS ve ham ADC verileri ayrı loglanır.

### Karşılaştırma yaklaşımı
- Sensör bazında iki ESP düzenindeki sonuç, tek ESP düzenindeki aynı sensör sonucuyla karşılaştırılır.
- PZEM akımı her tekrar için referanstır; önceki turdaki PZEM değeri yeni ölçümün yerine kullanılmaz.
- Katsayılar sabitlenmeden önce ham RMS gerilim ve PZEM akımı karşılaştırılır. Bu gece belirlenen 15A katsayısı test sırasında değiştirilmez; katsayı farklılığı ile okuma mimarisi etkisi birbirine karıştırılmaz.
- Aynı yük noktasındaki yüzde fark, tekrar saçılımı, örnekleme hızı, geçerli pencere oranı ve hata/clipping sayaçları raporlanır.

### Uygulama güvenliği ve test kapsamı
- İlk test güvenli düşük yükte başlatılır; yük basamakları kontrollü artırılır.
- 5A sensör nominal akımının üstündeki yüklerde sürekli çalıştırılmaz. Yüksek akım adımları, uygun test düzeneği ve güvenlik koşulları teyit edilmeden uygulanmaz.
- CT sekonder/burden bağlantısı primer akımı varken açık bırakılmaz; bağlantı değişimi akım kesilip sistem enerjisiz hale getirildikten sonra yapılır.
- PZEM aynı yükte her iki aşamada da ölçüm referansı olarak kullanılacaktır.

**Durum:** Bu bölüm yarın uygulanacak kullanıcı onaylı test sırasını kaydeder. Henüz bu aşamalar çalıştırılmadı; gerçek log veya sonuç yoktur.
