# SCT akım aralığı ve çok kanallı ADS1115 karşılaştırma deneyi

- **Tarih:** 2026-12-16
- **Görev:** MOD2-GRV003
- **Durum:** AÇIK — deney planı; henüz uygulanmadı.
- **Amaç:** SCT013 5A/1V, 15A/1V, 30A/1V ve 100A/1V sınıflarının düşük yükteki ölçüm davranışını karşılaştırmak; ayrıca iki kanallı ölçümün/kanal taramasının ölçüme olası olumsuz etkisini deneyle araştırmak.
- **Kullanıcı gözlemi/hipotezi:** BERO'nun mevcut ölçüm zinciri 30A/1V sensörle de düşük yükleri okuyabilmiş olabilir; 5A hassasiyetinin pratikte gerekli olup olmadığı belirsizdir. Kullanıcı, iki kanallı okumanın ölçümü bozabileceği yönünde sezgisel tereddüt bildirmiştir. Bu bir hipotezdir; henüz bozulma gözlenmiş veya kanıtlanmış değildir.

## 1. Deney soruları

1. 5A, 15A, 30A ve 100A SCT seçenekleri aynı düşük yükte ölçülebilir ve tekrarlanabilir sinyal üretiyor mu?
2. 5A sensörün düşük akımda sağladığı fark, BERO'nun kullanım amacı açısından anlamlı mı?
3. Tek ADS1115 üzerinde kanal/MUX taraması, tek kanal okumasına kıyasla örnekleme hızı, RMS saçılması, geçerli pencere oranı veya ölçüm sürekliliğini etkiliyor mu?
4. İki ayrı ADS1115 kullanıldığında iki kanalın sonuçları tek-ADC ve tek-kanal baz çizgisine göre değişiyor mu?
5. Gözlenen fark sensörden/dirençten mi, ADS1115'ten mi, kanal taramasından/zamanlamadan mı kaynaklanıyor?

## 2. Yük noktaları

Önce 25 W ve 100 W akkor flamanlı ampullerle düşük akım karşılaştırması yapılması önerilir. 230 V varsayımıyla nominal akımlar yaklaşık:
- 25 W: 0,109 A
- 100 W: 0,435 A

Bunlar yalnız nominal tahmindir; gerçek akım her testte PZEM ile kaydedilecektir. Ampul direnci çalışma sıcaklığına bağlı olduğundan watt etiketi tek başına gerçek akımı belirlemez.

## 3. Sensör karşılaştırması — tek ölçüm zinciri

- Sensör adayları: SCT013 5A/1V (390 Ω prototip), 15A/1V hedefli (120 Ω prototip), mevcut 30A/1V ve orijinal 100A/1V.
- ESP32, ADS1115, PGA, SPS/data-rate, RMS penceresi, yazılım ve bağlantı düzeni sabit tutulur.
- Her sensör aynı tek iletken ve aynı yük koşulunda, sırayla denenir. Sensör değişimi yalnız güvenli ve enerjisiz durumda; sekonder burden sürekliliği korunacak şekilde yapılır.
- Her yük noktasında ham RMS/Irms, örnek sayısı, efektif SPS, ölçüm penceresi, geçerlilik, clipping, I2C hata/timeout, PZEM akımı ve gözlem notu kaydedilir.
- Önce 25 W, sonra 100 W; uygun görülürse daha yüksek akkor yük basamakları eklenir.
- Sensörler arası katsayı farkı baştan hata sayılmaz. Amaç düşük akım sinyalinin görünürlüğü, saçılması ve tekrar edilebilirliğini kıyaslamaktır.

## 4. Çok kanallı okuma etkisi — birbirinden ayrılacak üç konfigürasyon

### A. Tek ADC / tek kanal baz çizgisi
- Bir ADS1115 ile yalnız bir ölçüm kanalı etkin.
- Sabit yük ve sabit sensör/analog bağlantı.
- En az 120 ölçüm penceresi; ham okuma aralığı, N, SPS, pencere süresi, RMS, geçerli pencere oranı ve I2C sayaçları kaydedilir.

### B. Tek ADS1115 / iki MUX kanalı
- Aynı ADS1115 üzerinde iki giriş kanalı dönüşümlü okunur.
- Kanal başına gerçek okuma hızı, kanal değiştirme sonrası ilk örneklerin davranışı, yerleşme/settling, pencere başına örnek sayısı ve iki kanalın zaman farkı kaydedilir.
- Tek kanal baz çizgisiyle aynı yük, aynı PGA, data-rate, scheduler ve mümkün olduğunca aynı analog sinyal koşulları korunur.
- İki kanalın aynı anda örneklendiği varsayılmaz; ADS1115 MUX dönüşümlü çalıştığı için gerçek zaman ayrımı ölçülür.

### C. İki ayrı ADS1115 / iki ölçüm kanalı
- Aynı ESP32 üzerinde iki ADS1115, ayrı ve doğrulanmış I2C adresleriyle kullanılır.
- Her ADS1115 kendi sensör/analog giriş yolunu okur. Her CT'nin kendi uygun burden devresi bulunur.
- İki CT aynı tek yalıtılmış primer iletkeni ölçebilir; CT sekonderleri birbirine bağlanmaz.
- Tek ADC baz çizgisi ve tek ADS1115 iki-MUX testiyle karşılaştırılır.
- I2C toplam trafik, kanal başına SPS, okuma gecikmesi, pencere senkronizasyonu ve hata sayaçları izlenir.

## 5. Karşılaştırma yöntemi

- Önce tek kanal baz çizgisi alınır.
- Aynı sensör ve aynı sabit yükle tek ADS1115 iki-MUX testi yapılır.
- Ardından iki ADS1115 testi yapılır.
- Mümkünse iki kanallı düzende iki CT aynı tek iletkeni ölçer; sensörlerin kendi katsayıları/dirençleri farklı olabileceği için mutlak eşitlik beklenmez. Her kanalın kendi tek-kanal baz çizgisiyle farkı ve PZEM'e göre davranışı kıyaslanır.
- Sonuçlar yalnız korelasyonla değil; bias, RMS farkı, saçılma (standart sapma veya MAD), geçerli pencere oranı, N/SPS, clipping ve I2C hatalarıyla birlikte değerlendirilir.
- PZEM daha seyrek güncelleniyorsa yakın zaman eşleştirme penceresi açıkça belirtilir; eşzamanlı olmayan örnekler eşzamanlıymış gibi kullanılmaz.

## 6. Ölçülecek olası iki-kanal olumsuz etkileri

- Kanal başına SPS düşmesi.
- 200 ms gibi sabit pencerede örnek sayısının azalması.
- MUX değişiminden sonraki ilk örnekte settling/önceki kanal etkisi.
- RMS saçılmasının veya yük geçişlerine duyarlılığın artması.
- Pencere başlangıç aralığının uzaması veya düzensizleşmesi.
- I2C timeout/hata artışı ve geçersiz pencere oranı.
- İki kanalın zaman damgaları arasındaki farkın artması.
- Tek kanala göre ölçüm bias'ı veya düşük akımda görünürlük değişimi.

Bunların hiçbiri şimdiden gerçekleşmiş kabul edilmez; ölçümle sınanacak başlıklardır.

## 7. Sabit tutulacaklar ve deney disiplini

- ESP32 modeli/kimliği, firmware sürümü, ADS1115 modeli/adresi, PGA, data-rate, RMS penceresi, scheduler, analog bağlantı ve sensör konumu kaydedilir.
- Yazılım katsayısı ve V1.6 modeli sensör karşılaştırması sırasında değiştirilmez; ham RMS ayrıca saklanır.
- Kalibrasyon yapılacaksa her ölçüm zinciri ayrı kalibre edilir ve bu işlem karşılaştırma deneyinden ayrı işaretlenir.
- Test sırası ve yük değişim zamanları kaydedilir.
- Gerçek ESPHome logu, HA CSV ve yorumlu analiz olmadan başarılı/başarısız hükmü verilmez.

## 8. Güvenlik

- CT yalnız tek bir yalıtılmış iletkeni çevreler; faz ve nötr birlikte geçirilmez.
- Primer akımı varken hiçbir CT sekonder/burden yolu açık devre bırakılmaz.
- Sensör/ADC bağlantısı değiştirilirken uygun güvenli prosedür uygulanır.
- ADS1115 girişleri seçilen besleme ve PGA sınırları içinde tutulur.
- Şebeke ölçümünde izolasyon ve koruma koşulları sağlanmadan bağlantı/ölçüm yapılmaz; osiloskop toprak klipsi şebeke/primer tarafına bağlanmaz.

## 9. Başlangıç durumu ve kanıt sınırı

Bu rapor yalnızca deney planıdır. 25 W/100 W yük karşılaştırması, dört sensörlü ölçüm, tek ADS1115 MUX testi ve çift ADS1115 testi henüz yapılmadı. İki kanallı okumanın ölçümü bozduğu yönünde sonuç yoktur. Kullanıcının tereddüdü deney hipotezi olarak kaydedilmiştir. Henüz yeni YAML, runtime logu, CSV veya kalibrasyon sonucu yoktur.


## 10. Öncelikli ilk karşılaştırma — tek 5A sensör / çift 5A sensör

Kullanıcının önerisiyle ilk fiziksel deney, aynı yükte tek sensör ve iki sensörlü eşzamanlı ölçüm karşılaştırması olarak daraltıldı.

### Düzenek

- Aynı 5A/1V SCT013 modelinden iki sensör kullanılacak.
- İki sensör de aynı tek yalıtılmış primer iletkeni çevreleyecek; faz ve nötr birlikte çevrelenmeyecek.
- Her SCT kendi sekonder/burden devresine ve kendi ADS1115 giriş yoluna bağlanacak. Sekonderler birbirine bağlanmayacak.
- Tercih edilen ilk kurulum: her sensör ayrı ADS1115 üzerinde, aynı ESP32 tarafından okunur; ADS adresleri ve I2C bağlantıları fiziksel olarak doğrulanır.
- PZEM aynı yükü bağımsız referans olarak izleyecek.

### Ölçüm sırası

1. **A1 baz çizgisi:** Yalnız Sensör A + ADS1115-A etkin; sabit yükte en az 120 pencere.
2. **B1 baz çizgisi:** Yalnız Sensör B + ADS1115-B etkin; aynı yükte en az 120 pencere.
3. **AB eşzamanlı:** İki sensör ve iki ADS1115 birlikte etkin; aynı yükte en az 120 pencere.
4. Mümkünse A ve B sensörlerinin tek başına/çift çalıştığı test sırası tekrarlanır; sensörler arası farkın sabit olup olmadığı kontrol edilir.

### Analiz

- Her sensörün kendi tekil baz çizgisi ile çift çalışma sırasındaki değeri karşılaştırılır.
- Ham RMS, hesaplanan Irms, örnek sayısı, SPS, pencere başlangıç aralığı, RMS saçılması (std/MAD), geçerli pencere oranı, clipping, I2C hata/timeout ve PZEM'e zaman eşleştirilmiş fark raporlanır.
- İki sensörün ham sayıları birebir aynı olmak zorunda değildir; sensör toleransı ve analog yol farkı ayrı tutulur. Esas soru, her kanalın kendi baz çizgisine göre çift çalışma sırasında bozulup bozulmadığıdır.
- Çift çalışma farkı görülürse kaynağı doğrudan “iki kanal bozuyor” diye etiketlenmez; I2C yükü, scheduler, ADC conversion hızı, analog bağlantı, sensör farkı ve zaman eşlemesi ayrıştırılır.

### Sınır

Bu ilk A/B deneyi iki ayrı ADS1115 ile iki sensörün eşzamanlı çalışmasını sınar. Tek ADS1115 üzerindeki iki MUX kanalının etkisini tek başına kanıtlamaz; MUX deneyi ayrı aşama olarak kalır. Henüz fiziksel test yapılmadı.



## 11. Kullanıcı tarafından netleştirilen ilk MUX deneyi — iki adet 5A/1V SCT, tek ADS1115

Önceki iki-ADS1115 A/B taslağından ayrı olarak, kullanıcı ilk fiziksel denemede **tek ADS1115 üzerinde iki diferansiyel giriş çiftini** kullanmayı istedi. Bu düzen ilk MUX deneyi olarak kaydedildi.

### Sensör kimlikleri ve bağlantı

- İki sensör fiziksel olarak **SCT-5A-1** ve **SCT-5A-2** şeklinde etiketlenecek.
- **SCT-5A-1:** ADS1115 A0 (+) ve A1 (−) diferansiyel çifti.
- **SCT-5A-2:** ADS1115 A2 (+) ve A3 (−) diferansiyel çifti.
- İki sensör aynı tek yalıtılmış primer iletkeni ölçecek; faz ve nötr birlikte sensörlerden geçirilmez.
- Her SCT'nin sekonder/burden devresi bağımsız kalacak; sekonderler birbirine bağlanmayacak.
- Bu düzen **tek ADS1115 ve iki MUX kanalıdır**; iki ayrı ADS1115 deneyi değildir.

### Ölçüm sırası

1. **SCT-5A-1 tekil baz çizgisi:** yalnız A0–A1 kanalı okunur.
2. **SCT-5A-2 tekil baz çizgisi:** yalnız A2–A3 kanalı okunur.
3. **İki kanal etkin:** A0–A1 ve A2–A3 dönüşümlü taranır.
4. Her aşamada aynı sabit yük, PZEM referansı, aynı PGA/data-rate ve aynı RMS pencere/scheduler mümkün olduğunca korunur. Her aşama için en az 120 ölçüm penceresi hedeflenir.

### Analiz ve kanıt sınırı

- Her sensörün çift kanal çalışmasındaki sonucu kendi tekil baz çizgisiyle karşılaştırılır.
- Kanal başına gerçek SPS ve örnek sayısı, pencere süresi, MUX geçişinden sonraki ilk örnek/settling davranışı, RMS std/MAD, geçerli pencere oranı, clipping, I2C hata/timeout ve PZEM'e zaman eşleştirilmiş fark kaydedilir.
- ADS1115 MUX kanalları eşzamanlı örneklenmez; A0–A1 ve A2–A3 dönüşümlü okunur. Zaman farkı loglanmalıdır.
- Bu test, tek ADS1115 üzerinde iki MUX kanalının etkisini doğrudan araştırır. Önceki iki-ADS1115 A/B planı ayrı bir sonraki deney olarak korunur.
- **Durum:** Bağlantı ve test planı kaydedildi; fiziksel bağlantı, YAML değişikliği, derleme/yükleme, runtime logu ve CSV henüz yapılmadı. Sonuç/başarı iddiası yoktur.

### Güvenlik notu

CT sekonder/burden yolu primer akımı varken açık devre bırakılmaz. Sensör/ADC bağlantıları güvenli ve enerjisiz durumda değiştirilir. ADS1115 giriş gerilimi besleme rayları ve seçilen PGA aralığı içinde tutulur.



## 12. Eksik deney — 5A/1V SCT ütü yükünde ölçüm vermeme / ADS1115 giriş sınırı

Kullanıcının daha önceki gözlemine göre 5A/1V hedefli SCT013, ütü yükünde BERO'ya geçerli ölçüm vermemiştir. Bu durumun nedeni henüz bilinmemektedir. Yeni multimetreyle jack çıkışı ve ADS1115 ham verisi birlikte incelenecektir.

### Deney sorusu

Ütü yükünde 5A/1V SCT'nin çıkış gerilimi ADS1115'in seçilmiş PGA aralığını veya girişin izin verilen elektriksel sınırlarını aşıyor mu; yoksa geçersizlik yazılım/örnekleme/bağlantı kaynaklı mı?

### Ölçülecekler

- PZEM ve uygun ölçüm cihazıyla gerçek primer akımı.
- SCT jack uçlarında, burden devresi bağlıyken AC çıkış gerilimi (multimetrenin AC bant genişliği ve doğruluğu dikkate alınarak).
- ADS1115 ham diferansiyel min/max ve RMS; PGA ayarı, besleme, data-rate, N/SPS, pencere süresi.
- ADC clipping/saturation göstergesi, I2C hata/timeout, geçerli pencere oranı ve BERO Irms yayın durumu.
- Yazılım geçerlilik koşulları ve eşiklerin ham ADC verisine etkisi.

### Yorumlama

- PGA full-scale aralığının aşılması ADC kodunun tavana/tabana dayanmasına yol açabilir; ancak ADS1115 pinlerinin mutlak sınırları PGA ayarından ayrı değerlendirilir.
- Ölçümün yayınlanmaması tek başına ADC doyumunu kanıtlamaz. N yetersizliği, I2C hatası, pencere geçersizliği, clipping koruması veya yazılım eşiği de incelenir.
- Jack AC gerilimi ile ADS1115 ham değeri aynı anda/aynı yük koşulunda karşılaştırılır; multimetrenin true-RMS ve frekans özellikleri not edilir.

### Güvenlik ve sınır

CT sekonder/burden yolu primer akımı varken açık devre bırakılmaz. Multimetre uygun CAT sınıfında ve doğru giriş/kademede kullanılmalıdır. Şebeke ölçüm bağlantıları güvenli ve izole düzenek dışında değiştirilmez. Deney öncesi/sonrası ADS girişleri seçilen besleme raylarının mutlak sınırları içinde tutulmalıdır.

**Durum:** Plan aşamasında. Yeni multimetreyle ölçüm, YAML/diagnostic güncellemesi, derleme, runtime logu ve CSV henüz yoktur. ADS1115 sınırının aşıldığı doğrulanmış değildir.



### 12A. Ütü testinde doğrudan UNI-T ölçümü — kullanıcı tarafından netleştirildi

- Üçüncü deneyde yeni UNI-T multimetre doğrudan SCT jack çıkışına bağlanarak ölçüm alınacak; jack AC gerilimi, BERO/ADS1115 ölçümüyle aynı yük koşulunda karşılaştırılacak.
- Beklenti/hipotez: 100A/1V SCT013'ün 390 Ω burden ile 5A/1V hedefli prototipe dönüştürülmesi, aynı primer akımında sekonder AC gerilimini yükseltmiş olabilir. Ütü yükünde jack çıkışının 1 V AC RMS üzerinde olması olasıdır; bu henüz ölçülmüş değildir.
- UNI-T'nin AC ölçüm kademesi, true-RMS özelliği ve frekans bant genişliği not edilecek. Multimetrenin ölçüm aralığı ve doğruluğu 50 Hz dalga biçimine uygun olmalıdır.
- **Güvenlik:** UNI-T doğru AC V girişinde ve uygun CAT sınıfında kullanılacak; akım giriş soketine takılı kabloyla gerilim ölçülmeyecek. Burden/CT sekonderi primer akımı varken açık devre bırakılmayacak.
- Bu ekleme yalnız test yöntemini ve kullanıcı beklentisini kaydeder; 1 V üstü çıkış veya ADS1115 clipping sonucu henüz doğrulanmış değildir.
