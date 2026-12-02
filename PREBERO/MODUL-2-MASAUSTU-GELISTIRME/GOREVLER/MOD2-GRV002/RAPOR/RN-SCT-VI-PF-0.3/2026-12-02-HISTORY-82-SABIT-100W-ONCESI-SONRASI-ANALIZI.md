# MOD2-GRV002 — HISTORY-82 sabit 100 W ampul ile RN-SCT-VI-PF-0.3 öncesi/sonrası analizi

- **Tarih:** 2026-12-02
- **Görev:** MOD2-GRV002 — BERO bağımsız PF ve PF etkili akım ölçümü
- **Deney kolu:** RN130024 gerilim + SCT013 akım; tek ADS1115 üzerinde sıralı V/I okuma
- **Karşılaştırılan yazılım dönemleri:** RN-SCT-VI-PF-0.2 ve RN-SCT-VI-PF-0.3 (sabit 50 Hz sinüs fit)
- **Ham veri:** [history (82).csv — 100 W sabit yük](../../LOG/RN-SCT-VI-PF-0.3/2026-12-02-HISTORY-82-100W-SABIT-YUK.csv)
- **0.3 kaynak:** [esp32d2.yaml](../../KOD/RN-SCT-VI-PF-0.3/esp32d2.yaml)
- **0.3 ön runtime logu:** [ESP32D2 runtime logu](../../LOG/RN-SCT-VI-PF-0.3/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.3-ON-RUNTIME.txt)
- **Ön runtime teknik raporu:** [33 pencerelik ön log analizi](2026-12-02-RN-SCT-VI-PF-0.3-SINUS-FIT-ON-RUNTIME-ANALIZI.md)
- **Durum:** CSV ham verisi analiz edildi ve depoya alındı. BERO gerilim RMS eşleşmesi uzun kayıtta da iyi. 0.3 güç/PF çıktısını yükseltmiş olsa da aktif güç/PF hâlâ ciddi şekilde hatalı/doğrulanmamış.

## 1. Deney koşulu ve segment sınırı

Kullanıcı, **06:00 yerel saatinde yükün deney boyunca sabit 100 W ampul olduğunu** açıkça doğruladı. 0.2 → 0.3 yazılım geçişi sırasında ampulün değiştirilmediği, yük koşulunun sabit kaldığı kabul edilerek önce/sonra karşılaştırması yapılmıştır.

- CSV kapsadığı yerel zaman aralığı: **05:50:00–05:59:16.483**
- İlk 50 Hz fit sensör kaydı: **05:53:03.649**
- Önceki kod bölümü: **05:50:00–05:53:03.648** (yaklaşık 3 dk 4 sn)
- Fit sonrası bölüm: **05:53:03.649–05:59:16.483** (yaklaşık 6 dk 13 sn)
- Kod geçişinde bazı ESP32D2 sensörlerinde `unavailable` durumu görülür. Bu kısa geçiş aralığına ait sayısal olmayan kayıtlar istatistiklerden çıkarılmıştır.

CSV 6.831 veri satırı ve 28 entity içerir. BERO'nun ana ölçüm entity'lerinde sayısal state sayısı karşılaştırma öncesinde 160, sonrasında 374'tür. Bu sayılar CSV'deki state satırlarıdır; her donanım dönüşümünün birebir sayısı olarak yorumlanmamalıdır.

## 2. Codex değerlendirmesi — ana bulgular

İletilen Codex yorumunun ana noktaları:
1. Geçiş sırasında PZEM gerilim ve güç değerleri çok az değişmiştir. Sabit 100 W ampul yükü bilgisiyle birlikte bu, yük değişiminin önce/sonra farkını açıklamadığını destekler.
2. BERO gerilim medyanı hem önce hem sonra PZEM'e yakındır; gerilim tarafı ana hata kaynağı görünmemektedir.
3. Ham RN RMS ve 50 Hz fit RMS neredeyse aynıdır. Sinüs-fit, gerilim genliğinde anlamlı bir değişiklik oluşturmamıştır.
4. BERO akımı yaklaşık 0.511–0.512 A düzeyinde kararlıdır; PZEM akımından yaklaşık %8 yüksektir.
5. 0.3 sonrası BERO aktif güç ve PF yükselmiştir; buna rağmen aktif güç PZEM'in yalnızca yaklaşık beşte biri seviyesindedir.
6. Yaklaşık 267 V-I çift/s örnekleme düzenli görünmektedir; fakat düzenli örnekleme tek başına doğru PF hesabını kanıtlamaz.

Bu bulgular aşağıdaki ham CSV istatistikleriyle yeniden kontrol edilmiştir.

## 3. Ham CSV'den yeniden hesaplanan önce/sonra medyanları

| Ölçüm | 0.2 öncesi medyan | 0.3 sonrası medyan | Fark |
|---|---:|---:|---:|
| BERO gerilim | 234.0089 V | 233.8685 V | −0.1404 V |
| PZEM gerilim | 233.8500 V | 233.7000 V | −0.1500 V |
| BERO akım | 0.512136 A | 0.511373 A | −0.000763 A |
| PZEM akım | 0.4740 A | 0.4735 A | −0.0005 A |
| BERO aktif güç | 18.7819 W | 21.3024 W | +2.5205 W |
| PZEM aktif güç | 110.8000 W | 110.7000 W | −0.1000 W |
| BERO görünür güç | 119.8254 VA | 119.6338 VA | −0.1916 VA |
| BERO PF | 0.157145 | 0.178060 | +0.020915 |

### Değişim yüzdeleri

- BERO Vrms: yaklaşık **−%0.060**
- PZEM Vrms: yaklaşık **−%0.064**
- BERO Irms: yaklaşık **−%0.149**
- PZEM akım medyanı: yaklaşık **−%0.105**
- BERO görünür güç: yaklaşık **−%0.160**
- PZEM aktif güç: yaklaşık **−%0.090**
- BERO aktif güç: yaklaşık **+%13.42**
- BERO PF: yaklaşık **+%13.31** (göreli artış; mutlak artış 0.0209)

BERO gerilimi ile PZEM gerilimi arasındaki medyan farkı önce **+0.1589 V**, sonra **+0.1685 V** olmuştur. Bu fark iki bölümde de küçük ve birbirine yakındır.

## 4. Sabit yük koşulunun veriyle kontrolü

100 W ampulün sabit kaldığı bilgisi kullanıcı tarafından verilmiştir. CSV de PZEM tarafında yük gücünün geçişten önce/sonra çok az değiştiğini gösterir:

- PZEM aktif güç medyanı: 110.80 W → 110.70 W (**−0.10 W / yaklaşık −%0.09**).
- PZEM gerilim medyanı: 233.85 V → 233.70 V (**−0.15 V / yaklaşık −%0.06**).
- PZEM akım medyanı: 0.4740 A → 0.4735 A (**−0.0005 A / yaklaşık −%0.11**).
- PZEM frekans medyanı: 50.00 Hz → 49.95 Hz.

Bu değişimler, ölçülen yükün ve şebeke koşullarının önce/sonra karşılaştırmasında büyük ölçüde sabit kaldığını desteklemektedir. Dolayısıyla BERO aktif güçte görülen +2.52 W farkı, ampulün değiştirilmesi veya belirgin yük değişimiyle açıklanamaz; yazılım sürümü/ölçüm algoritması ve onun zamanlama davranışıyla birlikte değerlendirilmelidir.

**PZEM veri yoğunluğu notu:** CSV'de PZEM gerilim için 30/59, aktif güç için 28/51, akım için 5/4 ve frekans için 25/26 sayısal state satırı vardır (önce/sonra). Home Assistant `last_changed` satırları değişmeyen aynı değerlerin her yayınını ayrı göstermeyebilir; bu adetler PZEM'in gerçek iç örnekleme sayısı değildir. PZEM PF entity'sinde CSV boyunca yalnızca 05:50:00'da bir adet 1.00 state kaydı bulunur. Bu nedenle PZEM PF'nin altı dakika boyunca tekrar tekrar ölçüldüğü/yenilendiği iddia edilmemelidir. PZEM gerilim ve aktif güç kararlılığı, PF trendinden daha güçlü veri desteğine sahiptir.

## 5. Gerilim fit kalitesi

Fit sonrası bölümde 374 sayısal kayıt üzerinden:

| Tanı | Medyan | Ortalama | P95 / maksimum |
|---|---:|---:|---:|
| RN ham örnek RMS (Vraw) | 0.1646473 V | 0.1646414 V | — |
| 50 Hz fit RMS (Vfit) | 0.1646498 V | 0.1646236 V | — |
| Fit artık RMS (FIT_ERR) | 0.0024285 V | 0.0026903 V | P95 0.0041273 V; maksimum 0.0097696 V |

Vfit ile Vraw medyan farkı yalnızca **0.00000249 V**, göreli fark yaklaşık **%0.0015**'tir. Fit eğrisi ham gerilim örneklerini yakından izlemektedir; ancak bu yöntem gerilim genliğini ham RMS'e göre anlamlı ölçüde düzeltmemiştir. Fit artık RMS'i tek başına THD ölçümü değildir. Model yalnızca DC ofset ve sabit 50 Hz temel bileşeni içerir; harmonikleri ve gerçek frekans sapmalarını ayrı ayrı modellemez.

## 6. Akım kararlılığı ve ölçek farkı

BERO akımının örnek standart sapması:
- Önce: **0.00372 A**
- Sonra: **0.00381 A**

Bu, altı dakikayı aşan 0.3 bölümünde akım çıktısının kararlı kaldığını destekler. Buna karşılık medyan akım farkı:
- Önce: BERO/PZEM yaklaşık **+%8.05**
- Sonra: BERO/PZEM yaklaşık **+%8.00**

SCT/BERO akım yolu PZEM'den istikrarlı biçimde yüksek görünmektedir. Ancak PZEM akımının CSV'de yalnızca 5 önce ve 4 sonra state satırı vardır; bu farkın bağımsız kalibrasyon hatası olarak kabulü için daha sık ve mümkünse bağımsız DMM referansı gerekir.

Bu yaklaşık %8 akım farkı önemlidir; ancak aktif güç sapmasının tamamını açıklamaz. BERO görünür gücü yaklaşık 119.63 VA iken BERO aktif güç yalnızca 21.30 W'tır. BERO gerilim ve akım RMS büyüklükleri PZEM aktif gücüne yakın bir görünür güç seviyesini işaret ederken, aktif güç çarpımı çok düşüktür. Akım ölçek hatası tek başına yaklaşık beşte bire düşen aktif güç sonucunu açıklayamaz.

## 7. Aktif güç ve PF — ana başarısızlık

0.3 sonrasında:
- BERO aktif güç medyanı: **21.302 W**
- PZEM aktif güç medyanı: **110.700 W**
- BERO/PZEM aktif güç oranı: **%19.24**
- BERO'nun PZEM'e göre aktif güç açığı: **89.40 W** (PZEM'in yaklaşık **%80.76'sı** kadar düşük)
- BERO görünür güç medyanı: **119.634 VA**
- BERO PF medyanı: **0.17806**

PZEM'in medyan gerilimi ve akımı çarpıldığında:
`233.70 V × 0.4735 A ≈ 110.66 VA`
Bu değer PZEM aktif güç medyanı 110.70 W'a çok yakındır. PZEM'in V/I/P büyüklükleri kendi içinde yaklaşık birim PF ile tutarlıdır. Bununla birlikte PZEM PF entity'sindeki tek state kaydı nedeniyle uzun dönem PF ölçüm tekrarı ayrıca kanıtlanmış değildir.

BERO için:
`233.8685 V × 0.511373 A ≈ 119.59 VA`
Bu değer BERO görünür güç medyanı 119.63 VA ile tutarlıdır. Ancak BERO aktif güç 21.30 W ve PF 0.178'dir. Yani RMS büyüklükleri makul bir görünür güç verirken V-I anlık çarpımının ortalaması çok küçük kalmaktadır.

**Yorum:** Sabit yük ve kararlı RMS büyüklükleri altında aktif güçteki büyük eksik, öncelikle V-I faz/zaman eşleşmesi veya akım sinyalinin analog faz davranışına işaret eder. 0.3 sinüs-fit algoritması aktif güç sonucunu 0.2'ye göre artırmıştır; fakat bu artış doğruluk kazanımı değildir. Sonuç hâlâ referansın çok uzağındadır.

Yalnızca sinüzoidal temel bileşen varsayılırsa PF=0.178 yaklaşık `acos(0.178) ≈ 79.7°` eşdeğer faz açısına karşılık gelir. Bu, **ölçülmüş bir faz açısı değildir**. Distorsiyonlu akımda gerçek PF, yalnızca `cos(φ)` ile açıklanamaz; harmonik/distorsiyon bileşeni de etkiler. Bu sayı yalnızca sorunun büyüklüğünü sezgisel olarak ifade eder.

## 8. Örnekleme ve zaman damgası

0.3 sonrası bölümde:
- V-I eşleşmiş örnek hızı medyanı: **267.095 çift/s**
- Pencere süresi medyanı: **202.153 ms**
- 50 Hz'de örnek başına yaklaşık **5.34 çift/çevrim**
- Medyan örnek zaman aralığı yaklaşık **3.74 ms**
- Bu örnekleme hızının Nyquist sınırı yaklaşık **133.5 Hz**'dir.

Bu hız 50 Hz temel bileşeni izlemek için yeterli sayıda nokta sağlayabilir; fakat 150 Hz üçüncü harmonik bileşen Nyquist sınırının üzerindedir. Dolayısıyla harmonikli akımın gerçek dalga biçimi, RMS'i ve aktif güç ortalaması doğru temsil edilemeyebilir.

Ayrıca kodda `sample_time_us`, ADS1115 conversion register okuması tamamlandıktan sonra alınır. Bu zaman damgası ADC'nin gerçek örnekleme penceresinin merkezi/aperture anı değildir. A0-A1 ve A2-GND kanalları aynı ADS1115 MUX'u üzerinden sırayla okunur; eşzamanlı değillerdir. 50 Hz fit, gerilimi akım örneğinin yazılım zaman damgasında hesaplar; fakat zaman damgasının gerçek ADC örnekleme anını temsil ettiği kanıtlanmadıkça bu eşlemenin faz doğruluğu garanti edilemez.

Düzenli SPS ve 202 ms civarındaki sabit pencere süresi, yazılım edinim döngüsünün tekrarlanabilir olduğunu gösterir; gerçek V-I senkronizasyonunu veya PF doğruluğunu göstermez.

## 9. Birleştirilmiş teknik karar

### Codex yorumuyla ortaklaşan sonuçlar
- Yük sabit 100 W ampuldür; PZEM gücü önce/sonra yaklaşık sabit kalmıştır.
- BERO gerilim RMS değeri PZEM'e yakındır ve uzun kayıtta kararlıdır.
- 50 Hz fit, ham RMS'i anlamlı değiştirmemektedir.
- BERO akımı kararlıdır ancak PZEM'den yaklaşık %8 yüksektir.
- PF/güç sonucu hâlâ kabul edilebilir değildir.

### Ek teknik değerlendirmem
- BERO Vrms, Irms ve görünür güç medyanları 0.2→0.3 geçişinde yaklaşık sabit kalırken P yaklaşık %13.4 artmıştır. Bu artışın kaynağı yük değişimi değil, 0.3'te değişen fitted-gerilim/V-I çarpım yoludur.
- BERO PZEM aktif gücünün yalnızca %19.24'üne ulaşmaktadır. Akımdaki +%8 genlik farkı, bu büyüklükteki güç açığını açıklamaya yetmez.
- Bu nedenle bir sonraki hata ayıklama adımı yeni PF çarpanı veya SCT kalibrasyonu uydurmak değil; gerçek V-I faz ilişkisini, dönüşüm zamanını, MUX yerleşmesini ve SCT analog faz cevabını ayırmaktır.
- PZEM PF state'i tek kayıtlı olduğundan PZEM PF sürekliliği hakkında aşırı iddiada bulunulmayacaktır. PZEM aktif güç/gerilim serileri ise yükün sabit kalması için yeterli destek sunmaktadır.

## 10. Karar ve sonraki deney sırası

1. **0.3 YAML, ön runtime logu ve history (82) ham CSV'si değişmeden arşivlenir.** Bu analiz firmware kabul raporu değildir.
2. `K_RN=1420.4` ve MOD2-GRV001 V1.6 `K(x)` akım modeli değiştirilmez. +%8 akım farkı ayrı kalibrasyon deneyiyle incelenir.
3. PF trim, faz düzeltme katsayısı veya ampirik güç çarpanı bu veriden türetilmez.
4. SCT A0 ve A1 pinlerinin her birinin gerçek devrede ADS1115 GND–VDD ortak-mod aralığında kaldığı doğrulanır. Diferansiyel PGA ayarı bu mutlak pin sınırlarını kaldırmaz.
5. İzole düşük gerilim test düzeneğinde RN gerilim ve SCT akım analog sinyallerinin aynı anda osiloskopla gözlenmesi; akım kanalındaki gecikme/faz davranışının bulunması gerekir. Osiloskop ground bağlantısı şebeke fazı/nötrüne bağlanmaz.
6. Yazılım tarafında dönüşüm başlangıcı ve bitişi ayrı kaydedilmeli; gerçek ADC aperture/etkin örnekleme anı veri sayfası zamanlamasıyla modellenmelidir. MUX değişimi sonrası analog yerleşme de ölçülmelidir.
7. Aktif güç testi, aynı sabit 100 W ampul yükünde, ham ve zaman damgalı V/I örnek çiftleri kaydedilerek tekrarlanmalıdır. Yalnız türetilmiş RMS/P/PF değerleri, faz hatasının kaynağını bulmak için yeterli değildir.
8. 150 Hz ve üst harmonikler incelenecekse 267 çift/s örnekleme yeterli değildir; daha yüksek örnekleme hızlı ve tercihen eşzamanlı iki kanal çözümü değerlendirilmelidir.
9. PZEM gerilim/akım/güç state zamanı ayrı kaydedilmeli; PZEM yayın sıklığı, state değişim kayıt sayısı ve kendi ölçüm ortalama penceresi birbirine karıştırılmamalıdır.

**Nihai sınıflandırma**
- Sabit 100 W ampul yük koşulu: **kullanıcı tarafından doğrulandı**
- Öncesi/sonrası yük kararlılığı: **PZEM gerilim/güç/frekans verileriyle desteklendi**
- RN Vrms karşılaştırması: **uzun kayıtta iyi**
- 50 Hz fit: **çalışıyor, fakat ham RMS'e anlamlı genlik farkı getirmiyor**
- SCT akım: **kararlı; PZEM'e göre yaklaşık +%8 fark var**
- Aktif güç: **başarısız / referansa göre yaklaşık %80.8 düşük**
- PF: **başarısız / doğrulanmadı**
- V-I gerçek örnekleme fazı ve SCT analog faz cevabı: **açık araştırma konusu**
- Donanım ortak-mod güvenliği: **fiziksel doğrulama bekliyor**


## Kullanıcı teyidi — yükün akkor ampul olması ve PF beklentisi

Kullanıcı, deney yükünün **100 W akkor ampul** olduğunu ve bu yük için PF'nin zaten yaklaşık **1** olduğunu açıkça teyit etti. Bu bilgi, sabit yük kaydıyla birlikte yorumlanmalıdır. Akkor flamanlı ampul dirençsel yüktür; normal kararlı çalışma koşulunda akım ve gerilim yaklaşık aynı fazdadır ve PF'nin 1'e yakın olması beklenir. Gerçek şebeke gerilimi, ampulün flaman sıcaklığı ve ölçüm toleransları nedeniyle mutlak 1.000 zorunlu değildir; ancak 0.178 değeri fiziksel beklentiyle açıkça uyuşmaz.

- Deney yükü: sabit 100 W akkor ampul.
- PZEM medyanları (0.3 sonrası): 233.70 V, 0.4735 A, 110.70 W. V×I yaklaşık 110.66 VA; PZEM'in büyüklükleri yaklaşık birim PF ile tutarlıdır.
- BERO medyanları: 233.8685 V, 0.511373 A, 21.3024 W, 119.6338 VA, PF 0.17806.
- **Yorum:** Bu yük koşulunda BERO PF=0.178 geçerli kabul edilemez. Düşük PF, ampulün karakteristiğiyle açıklanamaz. PZEM PF entity'sinin CSV'de tek state kaydı olması, PZEM'in uzun dönem PF trendini kanıtlamaz; ancak akkor ampulün dirençsel niteliği, beklenen PF≈1 için bağımsız fiziksel gerekçedir.

### Hata ayıklama önceliği
1. SCT013 akım sinyalinin analog faz gecikmesi ve polaritesi.
2. ADS1115 MUX geçişleri, dönüşüm süresi ve gerçek örnekleme/aperture zamanı.
3. Gerilim-akım örneklerinin zaman eşleştirme/interpolasyon yöntemi.
4. Akım genlik kalibrasyonu (BERO akımının PZEM'den yaklaşık %8 yüksek olması ayrı konudur).

PF düzeltme katsayısı, faz trim'i veya ampirik güç çarpanı bu veriye bakılarak eklenmeyecektir. Önce ham V-I zaman damgalı örneklerle gerçek faz/zaman ilişkisi ölçülmelidir. Güvenli, izole düşük gerilim test düzeneği kullanılmalı; şebeke gerilimi osiloskop/ADC girişlerine doğrudan taşınmamalıdır.
