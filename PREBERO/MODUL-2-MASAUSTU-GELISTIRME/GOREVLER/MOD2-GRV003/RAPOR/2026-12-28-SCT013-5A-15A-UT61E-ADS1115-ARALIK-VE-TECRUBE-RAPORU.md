# MOD2-GRV003 — SCT013 5A/1V ve 15A/1V karşılaştırması: UT61E+ ölçümleri ve ADS1115 aralık değerlendirmesi

- **Tarih:** 2026-12-28
- **Durum:** KAPANIŞ RAPORU — Kullanıcının 2026-12-28 tarihli kararıyla deney kapatılmıştır. Kullanıcı tarafından bildirilen fiziksel ölçümler ve ADS1115 düşük yük gözlemi kaydedilmiştir. Ham ADS1115 sayım dökümü, osiloskop dalga kaydı ve bu oturuma ait ESPHome runtime logu paylaşılmamıştır.
- **Amaç:** 5A/1V ve 15A/1V SCT013 sensörlerin aynı primer akımındaki çıkışlarını karşılaştırmak; düşük yükte iki sensörün de BERO/ADS1115 zincirinde okunabildiği kullanıcı gözlemini kaydetmek; 5A sensörde yüksek akımda ADS1115 diferansiyel PGA aralığına takılma olasılığını değerlendirmek.
- **Önemli ölçüm ayrımı:** UT61E+ ile verilen AC gerilim ölçümleri, SCT çıkışındaki fiziksel AC RMS gerilim ölçümleridir. Bu ölçümler alınırken ESP32 ve ADS1115 ölçüm zinciri kullanılmadı. ADS1115 ile yaklaşık 10 W civarında iki sensörün de doğru okunduğu bilgisi ayrı bir kullanıcı runtime gözlemidir; bu oturumda ham ADC logu/CSV ile bağımsız yeniden analiz edilmedi.

## 1. Deney koşulları ve donanım

- Sensörler: SCT013 5A/1V ve SCT013 15A/1V olarak tanımlanan iki prototip.
- Kullanıcının açıklaması: Sensörlerin kendi burden yapısı bulunuyor. Bu raporda harici burden eklenmiş gibi varsayım yapılmamıştır.
- Primer akım referansı: PZEM.
- Sekonder AC RMS ölçümü: UNI-T UT61E+.
- ADS1115 değerlendirmesi: Mevcut yapılandırma için ±2.048 V diferansiyel PGA aralığı esas alınarak teorik sınır kontrolü yapılmıştır. Bu, pinlerin GND'ye göre güvenliğini tek başına doğrulamaz.

## 2. Ölçüm verileri

Aşağıdaki akım ve gerilim değerleri kullanıcı tarafından bu oturumda bildirilmiştir. Gerilimler UT61E+ AC RMS ölçümleridir.

| Yük tanımı | PZEM akımı (A) | SCT013 5A (V RMS) | SCT013 15A (V RMS) |
|---|---:|---:|---:|
| 27,40 W | 0,111 | 0,01917 | 0,00634 |
| 44,50 W | 0,195 | 0,03302 | 0,01109 |
| 100 W | 0,473 | 0,08106 | 0,02682 |
| 1520 W | 6,827 | 1,1826 | 0,3913 |
| Aynı yüksek yük | 13,90 | 2,2400 | 0,7510 |

### 13,90 A aynı-yük karşılaştırması

- 5A sensör: 2,240 V RMS.
- 15A sensör: 0,751 V RMS.
- Ölçülen gerilim oranı: 2,240 / 0,751 ≈ 2,984.
- Bu sonuç, aynı akımda 5A/1V prototipin çıkışının 15A/1V prototipin yaklaşık 3 katı olduğu nominal oran beklentisiyle uyumludur.

## 3. Nominal teorik karakteristik ve ölçüm noktaları

Nominal 1 V çıkış tanımlarından türetilen doğrusal referanslar:

- 5A/1V: V_RMS = I / 5 = 0,2 × I.
- 15A/1V: V_RMS = I / 15 ≈ 0,066667 × I.

Bu doğrular nominal ideal karakteristiklerdir; üretici toleransı, prototip burden değişikliği, dalga şekli, DMM doğruluğu ve gerçek fiziksel konfigürasyon nedeniyle ölçülen noktaların birebir üstünden geçmesi beklenmez.

| Akım (A) | 5A teorik (V RMS) | 5A ölçülen (V RMS) | 15A teorik (V RMS) | 15A ölçülen (V RMS) |
|---:|---:|---:|---:|---:|
| 0,111 | 0,0222 | 0,01917 | 0,00740 | 0,00634 |
| 0,195 | 0,0390 | 0,03302 | 0,01300 | 0,01109 |
| 0,473 | 0,0946 | 0,08106 | 0,03153 | 0,02682 |
| 6,827 | 1,3654 | 1,1826 | 0,45513 | 0,3913 |
| 13,90 | 2,7800 | 2,2400 | 0,92667 | 0,7510 |

Düşük akım üç noktasında ve yüksek akım noktalarında ölçülen değerler teorik doğruların altında olmakla birlikte iki sensörün göreli çıkış oranı nominal 3:1 oranına yakındır. Bu rapor yeni nihai kalibrasyon katsayısı belirlemez; UT61E+ ölçümlerinden türetilen geçici oranlar firmware katsayısı yerine kullanılmamalıdır.

## 4. ADS1115 diferansiyel aralık değerlendirmesi

Mevcut PGA ayarı ±2.048 V diferansiyel tam ölçek kabul edilirse, ADC'nin ölçtüğü A0−A1 farkının anlık değeri bu aralıkta kalmalıdır.

Sinüzoidal dalga varsayımıyla yaklaşık tepe gerilimi V_peak = V_RMS × √2:

| Akım (A) | Sensör | DMM RMS (V) | Tahmini tepe (V) | ±2,048 V diferansiyel FSR yorumu |
|---:|---|---:|---:|---|
| 6,827 | 5A | 1,1826 | 1,672 | Teorik olarak aralık içinde; tepe payı sınırlı |
| 6,827 | 15A | 0,3913 | 0,553 | Aralık içinde |
| 13,90 | 5A | 2,2400 | 3,168 | Sinüs varsayımıyla aralık dışı |
| 13,90 | 15A | 0,7510 | 1,062 | Sinüs varsayımıyla aralık içinde |

- 5A sensörde 13,90 A noktasındaki DMM RMS değeri, sinüzoidal varsayımda ±2.048 V diferansiyel aralığın aşılabileceğini kuvvetle düşündürür.
- 15A sensörde aynı akımda tahmini tepe yaklaşık 1,062 V'tur; yalnız diferansiyel FSR açısından ±2.048 V içinde görünür.
- Yaklaşık 7 A civarında 5A sensörün nominal doğrusal ekstrapolasyonu yaklaşık 1,4 V RMS / 1,98 V tepe verir; bu sınırın yakınıdır. Dalga biçiminin crest factor'ü ve geçici tepeler nedeniyle nominal hesap güvenlik garantisi değildir.
- Yaklaşık 10 A'da 5A/1V nominal doğrunun ekstrapolasyonu 2 V RMS / 2,83 V tepe verir; sinüs varsayımında ±2.048 V diferansiyel aralığı aşar. Bu, ölçülmüş 10 A noktası değil, nominal karakteristikten türetilmiş tahmindir.
- DMM RMS ölçümü tek başına ADS1115'in gerçek anlık giriş dalga biçimini, clipping oluştuğunu veya firmware'in neden hata verdiğini kanıtlamaz.

### Kritik ayrım: diferansiyel FSR ve analog pin güvenliği

A0–A1 diferansiyel okumada PGA aralığı yalnız iki giriş arasındaki farkın ölçüm aralığıdır. A0 ve A1 pinlerinin her biri GND'ye göre ADS1115 besleme rayları ve veri sayfasındaki mutlak maksimum sınırları içinde kalmalıdır. Diferansiyel ölçüm, ortak-mod veya pin gerilim sınırlarını ortadan kaldırmaz. Bu deneyde A0 ve A1'in GND'ye göre anlık gerilimleri osiloskopla ayrı ayrı kaydedilmedi; pin güvenliği doğrulanmış değildir.

## 5. ADS1115 düşük yük gözlemi

- Kullanıcı, yaklaşık 10 W civarında yükte hem 5A/1V hem 15A/1V sensörün ADS1115 üzerinden doğru okunduğunu bildirdi.
- Bu gözlem, iki sensörün de düşük yükte BERO ölçüm zincirinde kullanılabilir sinyal üretebildiğine dair kullanıcı deneyimidir.
- Bu oturumda ilgili Home Assistant geçmiş CSV'si, ESPHome runtime logu, ham ADS1115 count/min/max veya PZEM ile zaman eşleştirilmiş veri sunulmadı. Bu nedenle 10 W gözlemi rapora kullanıcı bildirimi olarak yazılmıştır; istatistiksel doğrulama veya bağımsız log doğrulaması değildir.
- 27,40 W / 0,111 A ve daha yüksek DMM noktaları ile yaklaşık 10 W ADS1115 gözlemi birbirine karıştırılmamalıdır: DMM tablosu ADS1115 ölçümü değildir.

## 6. Grafik/karakterizasyon tecrübesi

Düşük akım noktalarını okunabilir göstermek için 0–2 A yatay eksen aralığında iki nominal teorik doğru ve ölçüm noktaları birlikte çizilmiştir:

- 5A/1V teorik doğru: y = x / 5.
- 15A/1V teorik doğru: y = x / 15.
- Gösterilen ölçüm noktaları: 0,111 A, 0,195 A ve 0,473 A.
- 6,827 A ve 13,90 A noktaları düşük akım grafiğinden çıkarılmış; ölçüm tablosunda ve yüksek akım aralık analizinde korunmuştur.

## 7. Edinilen tecrübeler ve teknik değerlendirme

1. 5A/1V ve 15A/1V prototiplerin aynı primer akımdaki gerilim oranı yaklaşık 3:1 çıktı; 13,90 A noktasındaki ölçüm oranı 2,984:1'dir.
2. Her iki sensör de kullanıcının bildirimine göre yaklaşık 10 W civarında ADS1115 ile okunabiliyor. Bu, 5A sensörün düşük yük hassasiyetinin zorunlu olmadığını ve 15A sensörün de düşük yükte işe yaradığını düşündürüyor.
3. 15A/1V sensör aynı akımda daha düşük sekonder gerilimi ürettiğinden ADS1115 diferansiyel aralığı bakımından daha fazla headroom sağlar.
4. 5A/1V sensörün 6,827 A noktasında ölçülen RMS gerilimi sinüs varsayımıyla ±2,048 V tepe aralığının altında; 13,90 A noktasında ise belirgin biçimde üstündedir. Bu nedenle 5A sensörde yüksek akımda PGA aralığı aşımı, ölçüm hatasının güçlü bir olası açıklamasıdır.
5. “10 A civarında 5A sensörün okuyamaması” nominal eğriden türetilen ADC aralık hesabıyla tutarlıdır; ancak gerçek kök neden henüz ham ADC clipping verisiyle doğrulanmamıştır.
6. 5A sensörün nominal akım aralığı üzerindeki 6,827 A ve 13,90 A ölçümleri yalnızca karakterizasyon gözlemidir; sürekli kullanım/termal güvenlik veya sensör çalışma aralığı onayı değildir.
7. Mevcut bulgularla 15A/1V sensör BERO genel akım ölçümü için daha uygun ana adaydır. Bu bir tasarım yönelimi/ara karardır; 15 A tam ölçek doğrulaması, analog pin güvenliği ve yüksek akım headroom testi tamamlanmadan nihai donanım onayı verilmez.
8. Mevcut firmware katsayıları, YAML, ADS1115 PGA ayarı veya BERO ana ölçüm modeli bu rapor nedeniyle değiştirilmemiştir.

## 8. Güvenlik ve açık doğrulamalar

- CT sekonder/burden yolu primer akımı varken açık devre bırakılmamalıdır. Bağlantı değişiklikleri enerjisizken yapılmalıdır.
- 5A prototip, nominal 5 A değerinin üstünde denenmemelidir; önceki yüksek akım okumaları tekrar test etme izni değildir.
- A0 ve A1 pinlerinin GND'ye göre dalga şekilleri, uygun güvenli ve izole düşük gerilim ölçüm düzeninde ayrı ayrı doğrulanmalıdır.
- ADS1115 ham signed count, min/max, RMS, seçili PGA, data rate, örnek sayısı, geçerli pencere oranı, I²C hata/timeout ve clipping göstergesi kaydedilmelidir.
- 15A sensörün yüksek akımda diferansiyel headroom'u ve A0/A1 ortak-mod güvenliği doğrulanmalıdır.
- PZEM karşılaştırma referansıdır; laboratuvar standardı/kalibratör olarak kabul edilmemelidir.

## 9. Kod, log ve veri arşiv durumu

- Bu oturumda yeni YAML/firmware kodu yazılmadı veya değiştirilmedi.
- Bu oturuma ait gerçek ESPHome runtime logu, ham ADS1115 CSV'si veya derleme çıktısı paylaşılmadı; bu nedenle rapora sahte log eklenmedi.
- UT61E+ ve PZEM ölçüm tablosu, kullanıcı tarafından sohbet içinde bildirilen gerçek ölçüm değerlerinin metinsel kaydıdır.
- Yaklaşık 10 W ADS1115 okuma sonucu kullanıcı gözlemi olarak kaydedildi; ham log kanıtı ayrıca eklenecek.
- İleride gerçek log/CSV sağlandığında bu rapora bağlı ayrı kanıt dosyaları eklenmeli; log örneği ile yorum birbirinden ayrılmalıdır.

## 10. Sonuç ve durum

**Ara sonuç:** Düşük yükte her iki sensörün de kullanılabilir olduğu kullanıcı tarafından gözlendi. Aynı akımda 15A sensör yaklaşık üçte bir çıkış gerilimi üreterek ADS1115'e daha fazla diferansiyel headroom bırakıyor. 5A sensörün yüksek akımda ADS1115 ±2.048 V diferansiyel aralığına takılması güçlü bir olasılık; henüz ham ADC verisiyle kesinleştirilmedi.

**Kapanış kararı (2026-12-28):** Kullanıcının açık talimatıyla bu deney ve MOD2-GRV003 görevi KAPATILDI. Deneyin asıl amacı, 5A/1V sensörün yüksek akımda ADS1115 üzerinden neden okuma üretmediğini açıklamaktı; UT61E+ AC RMS ölçümleri ve yaklaşık 10 W seviyesinde iki sensörün de ADS1115 ile okunduğuna ilişkin kullanıcı gözlemi pratik karar için yeterli kabul edildi. Ham ADC clipping logu ve A0/A1 pinlerinin GND'ye göre ayrı güvenlik ölçümü kapanış şartı olmaktan çıkarıldı; bunlar gerekirse ayrı görev olur. 15A/1V sensör daha fazla diferansiyel headroom sağlayan ana aday olarak kalır. Bu kapanış nihai kalibrasyon, sertifikalı güvenlik onayı veya firmware değişikliği değildir.

**İlgili kayıtlar:**
- [MOD2-GRV003 görev kaydı](../GOREV.md)
- [SCT013 5A/15A iki ESP karşılaştırma deney açılış raporu](2026-12-28-SCT013-5A-15A-IKI-ESP-KARSILASTIRMA-DENEY-ACILIS.md)
- [SCT013 15A donanım referansı](../../../../../DONANIM/SCT013-15A/README.md)
- [13A seviyesi 15A katsayı analizi](2026-12-28-SCT013-15A-K17_47-13A-TEST-ANALIZI.md)


## 11. Kapanış notu

Bu çalışma, hobi amaçlı karakterizasyonun hedefi karşılaması nedeniyle ek laboratuvar doğrulaması beklenmeden kapatılmıştır. Ham ADC clipping kanıtının ve A0/A1 pin güvenliği ölçümünün bulunmaması açıkça kayıtlıdır; bunlar deneyin başarısız olduğu anlamına gelmez ve bu kapanış kararını geri almaz. Bu oturumda YAML/firmware değiştirilmemiş, gerçek runtime logu veya ham ADC CSV'si üretilmemiştir.
