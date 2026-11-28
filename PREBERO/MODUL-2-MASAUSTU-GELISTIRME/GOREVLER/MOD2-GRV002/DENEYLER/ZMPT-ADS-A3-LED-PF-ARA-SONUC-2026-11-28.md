# MOD2-GRV002 — ZMPT/ADS1115 ve LED PF ön sonuçları

- **Tarih:** 2026-11-28
- **Kaynak:** Kullanıcının 2026-11-28 tarihli sohbet aktarımındaki ölçüm özetleri ve ESPHome log parçaları.
- **Durum:** ÖN SONUÇ / İKİNCİL KAYNAK. Ham history (43)/(47)/(48)/(49)/(50)/(51).csv dosyaları bu aktarımda bulunmuyor; sayısal özetler bağımsız olarak CSV'den yeniden hesaplanamadı.
- **Görev:** MOD2-GRV002 — BERO bağımsız PF ve PF etkili akım ölçümü.
- **Koruma:** MOD2-GRV001 V1.6 ve K(x) modeli değiştirilmez. PF araştırması MOD2-GRV002 altında yürür.

> Bu rapor, sohbet aktarımında bildirilen sonuçları korur. Ham CSV'ler sağlanana kadar tablo değerleri “kullanıcı tarafından aktarılmış analiz özeti” statüsündedir; ham veri doğrulaması veya bağımsız yeniden analiz olarak sunulmaz.

## 1. Amaç ve deney sırası

ZMPT101B ile şebeke gerilimini PZEM-004T'den bağımsız ölçmek; ardından SCT013 akım ölçümüyle birlikte doğal düşük PF'li yüklerde gözlem yapmak; PZEM PF etiketleriyle akım sapmasını incelemek; daha sonra hobi ölçeğinde basit bir PF kestirimi/düzeltme adayını değerlendirmek.

Bu rapordaki sonuçlar iki ayrı soruyu birbirinden ayırır:

1. **Gerilim kanalı:** ZMPT101B + ADS1115 A3_GND, PZEM'e yakın gerilim RMS değeri üretebiliyor mu?
2. **Akım/PF ilişkisi:** Düşük PF'li LED yüklerinde SCT/PZEM akım oranı nasıl değişiyor ve bu gözlemden nasıl bir düzeltme adayı çıkarılabilir?

Gerilim kanalının başarılı olması, BERO'nun bağımsız PF ölçtüğünü tek başına kanıtlamaz.

## 2. Ara aşama — ESP32 dahili ADC denemesi

### 2.1 Şebeke bağlı değilken ilk log

Kullanıcının aktardığı ilk ESPHome logunda şebeke gerilimi uygulanmamıştı. GPIO34 / ESP32 ADC üzerinden alınan örnekler:

| Log zamanı | HA gerilim yayını | ZMPT ham RMS |
|---|---:|---:|
| 19:24:45 | 5.8 V | 0.020606 V |
| 19:24:46 | 4.7 V | 0.021431 V |
| 19:24:47 | 4.9 V | 0.022614 V |
| 19:24:48 | 5.2 V | 0.030280 V |
| 19:24:49 | 7.0 V | 0.022744 V |
| 19:24:50 | 5.2 V | 0.020553 V |
| 19:24:51 | 4.7 V | 0.027052 V |

Logda ct_clamp satırları yaklaşık 1.149–1.171 kaynak örneği ve 5.730–5.855 SPS bildiriyordu. Aynı başlangıç logunda ADC sensörü için yapılandırılmış update interval 60 saniye görünüyordu.

**Yorum:**
- Şebeke yokken 20–30 mV civarında RMS taban/gürültü görülmüştür.
- BERO Sebeke Gerilimi (ESP ADC) için 230 V/V başlangıç ölçeği kullanıldığından 4.7–7.0 V gibi değerler yayınlanmıştır. Bunlar şebeke gerilimi değildir; şebeke yokken üretilen gürültünün kalibrasyonla büyütülmüş karşılığıdır.
- Bu aşama, GPIO34 üzerinden örnekleme ve HA yayınının çalıştığını gösterir; ZMPT101B'nin 230 V ölçüm başarısını göstermez.
- Önceki 2.4 V DC gözlemi, modülün bias/orta nokta davranışıyla uyumlu olabilir; ancak bu log tek başına DC bias değerini ölçmez.

### 2.2 ESP32 ADC ile şebeke altında ilk kalibrasyon

Sohbet aktarımında history (43).csv için şu özet bildirilmiştir:

| Ölçüm | Sonuç |
|---|---:|
| Şebeke öncesi ham RMS, n=156 | Ortalama 0.026203 V; medyan 0.025265 V; min 0.013336 V; max 0.047652 V; std 0.006082 V |
| Şebeke sonrası kararlı dönem ham RMS, n=115 | Ortalama 0.340688 V; medyan 0.340572 V; min 0.327898 V; max 0.354292 V; std 0.005505 V |
| PZEM gerilimi, n=18 | Ortalama 228.47 V; medyan 228.30 V; min 228.00 V; max 229.30 V; std 0.41 V |
| Hesaplanan ilk ölçek | K ≈ 670.3–670.6 |

Bu sonuç ESP32 dahili ADC ile ZMPT sinyalinin şebeke var/yok durumunu ayırt edebildiğini gösteren ilk saha gözlemidir. Daha sonraki çalışma ADS1115 A3_GND kanalına taşınmıştır; ESP32 dahili ADC ara denemesi tarihsel kayıt olarak kalır.

## 3. ADS1115 A3_GND gerilim kanalının ayarlanması

### 3.1 K=657.5 denemesi ve düzeltme

Sohbet aktarımında history (47).csv için:

| Ölçüm | Sonuç |
|---|---:|
| PZEM gerilimi, n=10 | Ortalama 231.13 V; medyan 231.10 V; std 0.28 V |
| ADS1115 A3_GND, K=657.5, n=60 | Ortalama 236.19 V; medyan 235.53 V; std 3.34 V |
| ZMPT ham RMS, n=60 | Ortalama 0.359069 V; medyan 0.358097 V |
| ADS − PZEM paket farkı | Ortalama +5.10 V; medyan +4.94 V |

Ortalama, medyan ve ham RMS oranlarından hesaplanan ölçek yaklaşık 644.8 civarında birleştiği için K=657.5 yerine **K=644.8** kullanılmıştır. Bu değer, mevcut ZMPT kartı/ADS1115 No.10/bağlantı ve ayar koşuluna ait deney katsayısıdır; başka ADC veya sensöre aktarılmaz.

### 3.2 Yüksüz (yük akımı 0 A, şebeke mevcut) kontrol — history (48)

| Ölçüm | Sonuç |
|---|---:|
| PZEM gerilimi, n=55 | Ortalama 230.47 V; medyan 230.50 V; aralık 229.70–231.10 V; std 0.39 V |
| ADS A3_GND, K=644.8, n=310 | Ortalama 231.03 V; medyan 230.78 V; aralık 222.99–240.34 V; std 2.88 V |
| ADS ~5 s pencere özeti − PZEM, n=55 | Ortalama +0.60 V; medyan +0.36 V; std 1.75 V |
| ZMPT ham RMS, n=310 | Ortalama 0.358340 V; medyan 0.357921 V |
| SCT yüksüz | Akım 0.000 A; SCT ham RMS 0.000500–0.000687 V |

“Yüksüz” burada şebeke gerilimi mevcut, fakat ölçülen hatta yük akımı yok anlamındadır. Bu kayıt, akım yokken gerilim kanalının çalıştığını ve SCT hattının sıfır tabanında kaldığını gösteren kullanıcı aktarımıdır.

### 3.3 PF≈1, dirençli ~109 W yük — history (49)

| Ölçüm | Sonuç |
|---|---:|
| PZEM gerilimi, n=222 | Ortalama 230.66 V; medyan 230.70 V |
| ADS A3_GND gerilimi, K=644.8 | Ortalama 230.92 V; medyan 230.81 V |
| ADS − PZEM | Ortalama +0.33 V; medyan +0.38 V |
| PZEM akımı | Medyan 0.474 A |
| ESP SCT akımı | Medyan 0.464 A |
| Akım farkı / oran | ESP−PZEM ortalama +0.0080 A; medyan −0.0092 A; oran yaklaşık 0.98–1.02 |
| ZMPT ham RMS | Ortalama 0.358121 V |
| SCT ham RMS | Yüklü bölgede yaklaşık 0.0150–0.0160 V |
| PZEM güç/PF | Güç medyanı 108.9 W; PF=1.00 |

**Sonuç:** Kullanıcı aktarımına göre ZMPT101B + ADS1115 A3_GND gerilim kanalı, hem yüksüz akım koşulunda hem de PF≈1 yükte PZEM'e yakın gerilim RMS değeri üretmiştir. Bu, MOD2-GRV002'nin gerilim kanalı için önemli bir kilometre taşıdır; PZEM'siz bağımsız ölçümün uzun dönem kararlılığı ve başka gerilim/yük koşulları ayrıca izlenmelidir.

**Önemli veri uyuşmazlığı:** Sohbetin sonundaki üç noktalı formül özetinde PF=1 için PZEM akımı 0.4395 A ve ESP akımı 0.4475 A olarak verilmiştir. history (49) özetinde ise medyanlar 0.474 A ve 0.464 A'dır. Bunlar aynı istatistik/pencere olarak kabul edilemez; ham CSV ve pencere seçimi olmadan tek bir PF=1 kalibrasyon noktası seçilmemelidir.

## 4. Doğal düşük PF yükü — tek 8.5 W LED (history 50)

Sohbet aktarımındaki özet:

| Metrik | Tek LED |
|---|---:|
| PZEM gücü | Ortalama 8.14 W; medyan 8.10 W |
| PZEM PF | Ortalama 0.662; medyan 0.660; aralık 0.65–0.67 |
| PZEM akımı | Ortalama/medyan 0.0535 A; aralık 0.053–0.054 A |
| ESP SCT akımı | Ortalama 0.1071 A; medyan 0.1072 A; n=414 |
| PZEM / ESP akım oranı | Ortalama yaklaşık 0.496 |
| ESP − PZEM akım farkı | Ortalama +0.0540 A |
| SCT ham RMS | Ortalama 0.003375 V (3.38 mV) |
| PZEM gerilimi | Ortalama 230.27 V |
| ADS A3 gerilimi | Ortalama 233.38 V; medyan 233.02 V |

**Yorum:** Bu çalışma noktasında ESP SCT akımı PZEM akımının yaklaşık iki katı görünmektedir. Ancak aynı anda düşük akım seviyesi, LED sürücüsü dalga biçimi ve PF<1 koşulu vardır. Tek bir LED noktası, sapmanın yalnız PF'den kaynaklandığını kanıtlamaz. K(x) modelinin bu çalışma noktasında PZEM'e göre büyük sapma göstermesi, MOD2-GRV001 V1.6'nın değiştirilmesi için gerekçe değildir; düşük akım/LED koşulu ayrı araştırma alanıdır.

## 5. Tek LED → çift LED geçişi (history 51)

Sohbet aktarımına göre kayıt 20:34:00–20:46:42 aralığında 3.357 satır içerir. Tek LED bölümü 20:34:00–20:42:56, çift LED bölümü yaklaşık 20:43:01–20:46:41 olarak ayrılmıştır.

| Metrik | Tek LED (n=90) | Çift LED (n=38) |
|---|---:|---:|
| PZEM güç ortalaması | 8.11 W | 15.94 W |
| PZEM güç medyanı | 8.10 W | 15.90 W |
| PZEM PF ortalaması | 0.660 | 0.729 |
| PZEM PF medyanı | 0.660 | 0.730 |
| PZEM akım ortalaması | 0.0533 A | 0.0944 A |
| PZEM akım medyanı | 0.0530 A | 0.0940 A |
| ESP SCT akım ortalaması | 0.1074 A | 0.1576 A |
| ESP SCT akım medyanı | 0.1075 A | 0.1573 A |
| SCT ham RMS ortalaması | 0.003388 V | 0.005006 V |
| PZEM / ESP oranı ortalaması | 0.4967 | 0.5993 |
| PZEM / ESP oranı medyanı | 0.4959 | 0.5990 |
| ESP − PZEM farkı ortalaması | +0.0541 A | +0.0632 A |
| ADS A3 − PZEM gerilim farkı | +3.25 V | +2.09 V |
| ADS A3 / PZEM ortalama gerilim | 233.65 / 230.41 V | 233.08 / 230.99 V |

**Ön bulgular:**
- İkinci LED eklendiğinde PZEM PF medyanı 0.660'tan 0.730'a yükselmiş; PZEM/ESP akım oranı da 0.4959'dan 0.5990'a yükselmiştir.
- ESP−PZEM mutlak akım farkı azalmamış, +0.0541 A'dan +0.0632 A'ya çıkmıştır.
- SCT ham RMS artmıştır; ikinci LED basamağı sinyal seviyesini yükseltirken akım oranının da değiştiğini göstermektedir.
- Bu iki çalışma noktası, düzeltme oranının PF etiketiyle birlikte değiştiği hipotezini destekleyen gözlemdir. Fakat akım, güç, PF ve muhtemelen dalga biçimi aynı anda değiştiği için PF'nin tek başına nedensel değişken olduğu kanıtlanmış değildir.
- 1→2 LED testi, önceden belirlenen 1→2→3 LED serisinin ilk iki basamağıdır. Üçüncü LED ve farklı yük aileleri henüz bu raporda yoktur.

## 6. Sohbette önerilen “hobici” düzeltme kodunun teknik değerlendirmesi

Sohbetin son bölümünde MOD2-GRV001 V1.7-ADS-A3-TEST4 adıyla bir YAML önerilmiştir. Bu öneri **yüklenmiş/derlenmiş/test edilmiş bir sürüm değildir** ve bu nedenle çalışan firmware olarak arşivlenmemiştir. PF araştırması MOD2-GRV002 altında yürütülmelidir; MOD2-GRV001 kapalıdır.

Önerilen iki ifade:

- pf_est = clamp(0.50 + (I_raw - 0.030) × (0.50 / 0.220), 0.65, 1.00)
- f_PF = clamp(1.4234 × pf_est - 0.4408, 0.45, 1.05)

### 6.1 Temel metodolojik sorun

Kodda pf_est, ZMPT gerilim örneklerinden veya gerilim-akım güç hesabından türetilmiyor; yalnızca bero_akim_a0_a1_internal sensörünün state değerinden türetiliyor. Bu ct_clamp sensörü, calibrate_linear ve V1.6 K(x) filtreleri uygulanmış akım çıktısıdır; ham ADC gerilimi veya ham SCT RMS değildir. Değişken adı i_raw olsa da kodun bu noktasında okunan değer zaten V1.6 ile işlenmiş akımdır. Dolayısıyla pf_est ölçülmüş PF değildir. Mevcut biçimi, V1.6 akım seviyesine bağlı ampirik bir düzeltme indeksi/lookup yaklaşımıdır. ZMPT gerilim kanalı bu PF kestirimine fiilen girdi olmamaktadır.

Bu yöntem, PF ile akım seviyesi birlikte değişen mevcut iki LED noktasına uydurulabilir; farklı yük tipinde aynı akım farklı PF üretebildiği için genellenebilir PF kestirimi olarak kabul edilemez.

### 6.2 Önerilen formülün kendi iç tutarlılık kontrolü

Sohbetteki kodun pf_est eşlemesi ve son doğrusal düzeltme katsayısı, bildirilen üç veri noktası üzerinde hesaplandığında. Tablodaki akım girdisi ham SCT değil, kodun okuduğu V1.6 filtrelerinden geçmiş akım değeridir:

| Nokta | V1.6 akım çıktısı (A) | PZEM PF | Gözlenen PZEM/ESP oranı | Kodun pf_est | Kodun f(PF) | Kodun düzeltilmiş akımı |
|---|---:|---:|---:|---:|---:|---:|
| Tek LED | 0.1074 | 0.660 | 0.4967 | 0.6759 | 0.5213 | 0.0560 A |
| Çift LED | 0.1576 | 0.729 | 0.5993 | 0.7900 | 0.6837 | 0.1077 A |
| PF≈1 nokta | 0.4475* | 1.000 | 0.9821 | 1.0000 | 0.9826 | 0.4397 A |

* PF≈1 için 0.4475 A, sohbetin son formül özetinde kullanılmıştır; history (49) özetindeki 0.464 A medyanıyla aynı istatistik değildir.

**Sonuç:** Özellikle çift LED noktasında kodun akımdan ürettiği pf_est=0.79, PZEM'in bildirdiği 0.729 PF'den belirgin biçimde farklıdır. Bu nedenle kodun kendi ürettiği pf_est değeriyle hesaplanan düzeltme, gözlenen 0.5993 oranını yeniden üretmez. Formülün doğrudan gerçek PZEM PF değerleriyle hesaplandığında uyumlu görünmesi, ESP'nin PZEM'siz aynı PF değerini üretebildiği anlamına gelmez.

### 6.3 Karar

- V1.7-ADS-A3-TEST4 bu haliyle **uygulanmayacak ve doğrulanmış sürüm olarak kaydedilmeyecek**.
- pf_est değişkeni gerçek PF olarak adlandırılmayacak. İleride basit model denenirse “akım/PF çalışma noktası ampirik düzeltme indeksi” gibi açık bir ad kullanılabilir.
- Hobi kolaylığı hedefi korunur: basit formül denenebilir; ancak önce farklı doğal yüklerden (vantilatör, telefon şarjı ve 3. LED basamağı) yeni kararlı veri toplanmalı, model eğitim noktalarından ayrı bir çalışma noktasında kontrol edilmelidir.
- BERO'nun PZEM'den bağımsız gerçek PF hesaplaması ayrı hedeftir ve ham, zaman eşlemeli v[n]/i[n] örnekleri gerektirir. Mevcut ct_clamp RMS varlıkları bu hesabı sağlamaz.
- PZEM karşılaştırma etiketi olarak kalır; mutlak ground truth değildir.

## 7. Veri ve kanıt eksikleri

1. Ham history (43)/(47)/(48)/(49)/(50)/(51).csv dosyaları bu sohbet aktarımında ekli değildir; bu rapordaki istatistikler yeniden hesaplanamadı.
2. history (51) için bildirilen zaman aralığı ve satır sayısı verilmiş olsa da orijinal CSV ve analiz betiği yoktur.
3. history (49) özetindeki PF≈1 akım medyanları (0.474/0.464 A) ile son formül özetindeki 0.4395/0.4475 A noktaları aynı pencere/istatistik olarak doğrulanmamıştır.
4. LED ampullerin marka/model/nominal güçlerinin aynı olup olmadığı bu aktarımda kesinleştirilmemiştir.
5. Ham gerilim ve akım dalga örnekleri, örnek zaman damgaları, gerçek kanal arası Δt ve BERO'nun bağımsız PF hesabı bu kayıtta yoktur.
6. V1.7-ADS-A3-TEST4 YAML derleme, donanım veya HA testi kanıtı yoktur.

## 8. Sonraki adımlar

1. Mümkünse ham history (51).csv ve history (49).csv dosyalarını ayrı ayrı sağla; pencere seçimini ve üç noktalı oranları yeniden hesaplayalım.
2. Aynı LED ampullerle üçüncü LED basamağını kaydet; yük kimliklerini ve PZEM kararlılık pencerelerini yaz.
3. Sonra vantilatörün sabit hız kademesini ve telefon şarjını ayrı yük ailesi olarak kaydet.
4. Her deneyde ham veriyi sakla; steady/settling/dynamic/invalid ayrımını uygula.
5. Yeni düzeltme adayı yalnızca eğitim verisinden ayrı bir yük noktasında sınandıktan sonra MOD2-GRV002 altında yeni YAML sürümüne alınsın.

## 9. Sonuç

- **Gerilim kanalı:** Kullanıcı tarafından aktarılan history (48) ve history (49) özetleri, ZMPT101B + ADS1115 A3_GND + K=644.8 zincirinin PZEM'e yakın RMS gerilim verdiğini destekliyor. İlk hedef pratik olarak karşılanmış görünüyor; ham CSV ile yeniden doğrulama bekliyor.
- **Akım/PF:** Tek LED ve çift LED verileri PZEM/ESP akım oranının 0.50 civarından 0.60 civarına çıktığını gösteren anlamlı ön gözlem sağlıyor. Bu, PF etkisi hipotezini destekler; tek başına PF nedenselliğini veya gerçek PF kestirimini kanıtlamaz.
- **Kod:** TEST4 önerisi matematiksel olarak kendi pf_est eşlemesiyle üç noktanın tümünü tutarlı karşılamıyor; uygulanması ertelendi.
- **Görev durumu:** MOD2-GRV002 açık kalır. MOD2-GRV001 V1.6 korunur.
