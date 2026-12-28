# MOD2-GRV003 — SCT013 5A / 15A iki ESP karşılaştırmalı katsayı deneyi

- **Açılış tarihi:** 2026-12-28
- **Durum:** AÇIK — deney planı oluşturuldu; donanım bağlantısı, firmware derlemesi/yüklemesi ve ölçüm henüz yapılmadı.
- **Amaç:** Mevcut SCT013 5A/1V prototipinin düşük/orta yükteki davranışını, 120 Ω burden ile 15A hedeflenen SCT013 prototipiyle aynı yük ve aynı referans koşullarında karşılaştırmak; her sensör için ayrı A/V katsayısı belirlemek ve 5A prototipinin ütü/artan yükte neden ölçüm kaybettiğini ayırmak.
- **Çalışma yaklaşımı:** Masaüstü inceleme/karakterizasyon için kullanılan mevcut 5A YAML korunacak. Bu deney için onun kopyası/deney dalı oluşturulacak; mevcut çalışan dosya ve katsayılar deney sırasında üzerine yazılmayacak.

## 1. Önceki kayıtların durumu ve başlangıç noktası

- 5A YAML: `KOD/SCT013-5A-1V-KALIBRASYON-TEST-0.1/esp32d2.yaml`.
- Bu YAML'da `CURRENT_COEFFICIENT_A_PER_V = 5.4236f` geçici katsayı adayıdır. 5A düşük akım algılama deneyi kullanıcı ölçütüne göre kapatılmıştır; bu katsayı bağımsız doğrulanmış nihai tam ölçek kalibrasyonu değildir.
- 15A hedefli 120 Ω prototip için önceki açılış kaydı vardır; direnç oranından yapılan 15–16A kestirimi teoriktir. Gerçek ölçümle doğrulanmış 15A katsayısı henüz bu kayıtta bulunmamaktadır.
- 5A sensörün 5–6A tam ölçek davranışı ve ütü yükündeki ölçüm kaybı ayrı ayrı doğrulanacaktır. Düşük akım algılama başarısı tam ölçek doğrulaması sayılmaz.

## 2. Deney düzeneği — iki bağımsız ESP

- **ESP-A / 5A:** Mevcut 390 Ω modifiyeli SCT013 prototipi ve kendi ADS1115'i. Mevcut `esp32d2` YAML masaüstü referansı olarak korunur; karşılaştırmalı koşu için gerekirse ayrı cihaz kimliğiyle kopya hazırlanır.
- **ESP-B / 15A:** 120 Ω modifiyeli ikinci SCT013 prototipi, kendi ESP32'si ve kendi ADS1115'i. Firmware ayrı cihaz adı ve ayrı entity kimlikleri kullanır.
- İki CT aynı tek yalıtılmış primer iletkeni ölçecek şekilde aynı iletken üzerine yerleştirilir; sensörlerin yönü ve iletken içindeki konumu kaydedilir. CT sekonder/burden/ADC devreleri tamamen bağımsız tutulur; sekonderler birbirine bağlanmaz.
- Her iki ESP'nin zamanları senkronize edilir. PZEM aynı test yükünün referans akımıdır; mümkünse PZEM güncellemeleri zaman damgasıyla CSV'ye dahil edilir.
- Her cihaz kendi ADS1115 adresini/bus bağlantısını kullanır. Analog giriş aralığı, PGA, SPS, örnek sayısı ve RMS penceresi iki tarafta eşitlenir veya farklar açıkça raporlanır.

## 3. Firmware ve ölçüm verileri

- 5A deney firmware'i mevcut YAML'dan türetilir; masaüstü referans YAML değiştirilmez.
- 15A firmware'i aynı RMS/örnekleme/validity algoritmasını kullanır; yalnızca sensöre özgü cihaz kimliği, pin/adres eşlemesi ve kalibrasyon katsayısı ayrı tutulur.
- Katsayı bulunana kadar 15A katsayısı tahminle sabitlenmez. Ham RMS gerilimi mutlaka kaydedilir; hesaplanacak katsayı ham RMS ve PZEM akımından türetilir.
- Her örnek/özet satırında en az: zaman damgası, ESP/sensör etiketi, PZEM referans akımı, SCT ham RMS (V), ADC min/max veya ham count sınırları, örnek sayısı, efektif SPS, pencere süresi, ölçüm geçerliliği, I²C hata/timeout, clipping/doyum göstergesi ve firmware sürümü bulunur.
- Ham HA CSV'si, gerçek ESPHome logu, derleme çıktısı ve analiz betiği/hesap tablosu deney klasörüne eklenir. Sonuç raporunda kullanılan satır filtreleri, eşleştirme toleransı, katsayı hesabı, hata/bias/saçılma ve dışlanan veriler açıklanır.

## 4. Test sırası

1. Enerjisiz donanım kontrolü: her CT'nin burden yolu, direnç değeri, lehim/pad, sekonder sürekliliği, ADC pin bağlantısı ve ortak-mod/giriş sınırları doğrulanır.
2. Boşta/başlangıç kontrolü: iki sistemin ham ADC sayımları, gürültüsü, biası, örnekleme hızı ve geçerlilik davranışı kaydedilir.
3. Düşük yük: kararlı akkor ampul basamaklarıyla iki sensör eşzamanlı çalıştırılır.
4. Orta/yüksek yük: yalnız uygun, kontrollü ve güvenli test düzeneğinde kademeli yük artırılır; ütü yükü kullanılacaksa yükün termostat çevrimleri ve akım kararlılığı ayrıca kaydedilir.
5. Her kararlı yük seviyesinde yeterli süreli tekrarlar alınır; geçişler ve kararsız aralıklar kalibrasyon kümesinden ayrılır.
6. 5A ve 15A sensörlerin PZEM referansına göre katsayıları ayrı hesaplanır. Tek noktadan katsayı kabul edilmez; çok noktalı regresyon, orijinden geçiş varsayımının etkisi, bias, RMSE/MAE, yüzde hata ve tekrar edilebilirlik incelenir.
7. Her iki sensörün kendi aralığında clipping/doyum başlamadan ölçebildiği üst sınır ve düşük akımda sinyal/gürültü davranışı raporlanır.

## 5. Güvenlik ve durdurma koşulları

- Bu deney şebeke gerilimiyle ilişkili olduğundan bağlantı/kurulum yalnız uygun izolasyon, koruma ve yetkin test düzeniyle yapılır.
- CT sekonderi primer akımı varken kesinlikle açık devre bırakılmaz. Bağlantı değişikliği enerjisiz durumda yapılır; burden sürekliliği doğrulanmadan primer akım uygulanmaz.
- ADS1115 giriş pinlerinin her biri GND–VDD mutlak sınırları içinde kalmalıdır; PGA aralığı pin mutlak maksimum sınırlarını genişletmez.
- Herhangi bir analog giriş sınırı, aşırı ısınma, burden/PCB hasarı, sekonder süreksizliği, izolasyon şüphesi veya kontrolsüz akım görülürse test durdurulur.
- Osiloskop/USB-topraklı ekipman primer/şebeke tarafına bağlanmaz; yalnız güvenli izole düşük gerilim tarafında uygun ölçüm yapılır.

## 6. Kabul ölçütleri ve çıktılar

- İki ESP aynı yükte kararlı, zaman bakımından eşleştirilebilir ölçüm üretmelidir.
- Her sensör için katsayı çoklu kararlı yük noktalarından hesaplanmalı; veri kapsamı, hata ve geçerlilik sınırları raporlanmalıdır.
- 5A sensörün 5–6A tam ölçek aralığı ve 15A prototipin hedef aralığı yalnız gerçek test verisi desteklediği ölçüde kabul edilir.
- 5A masaüstü YAML'ı korunur; deney firmware'leri ayrı klasör/sürüm olarak arşivlenir.
- Başarılı kod, derleme/runtime log örnekleri, ham CSV ve yorumlu sonuç raporu GitHub'a eklenmeden deney kapatılmaz.

## 7. Açık işler

- [ ] 120 Ω prototipin fiziksel modifikasyon ve direnç/continuity kanıtını doğrula.
- [ ] İki ESP, iki ADS1115 ve iki sensör için bağlantı şemasını ve cihaz kimliklerini kesinleştir.
- [ ] 5A referans YAML'dan deney kopyası oluştur; mevcut masaüstü YAML'a dokunma.
- [ ] 15A için aynı algoritmalı ayrı ESPHome YAML oluştur.
- [ ] Her iki firmware'i derle ve derleme loglarını kaydet.
- [ ] Güvenli boşta/analog kontrol ve kademeli yük testlerini uygula.
- [ ] PZEM + iki SCT zaman eşleştirmeli CSV topla.
- [ ] İki ayrı katsayıyı hesapla; hata/lineerlik/doyum analizi yap.
- [ ] Kod, CSV, log ve yorumlu kapanış raporunu depoya ekle.

**Bu açılış kaydı yalnızca deney planıdır; fiziksel test, derleme, OTA, runtime veya kalibrasyon sonucu yapıldığı anlamına gelmez.**
