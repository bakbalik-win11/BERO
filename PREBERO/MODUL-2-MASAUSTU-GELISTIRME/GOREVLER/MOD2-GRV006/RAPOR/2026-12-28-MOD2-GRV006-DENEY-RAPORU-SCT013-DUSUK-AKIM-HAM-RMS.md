# MOD2-GRV006 — SCT013 sensör portföyü düşük akım ham RMS karşılaştırma deney raporu

- **Deney tarihi:** 2026-12-28
- **Görev:** MOD2-GRV006
- **Deney başlığı:** Aynı ESP32 ve aynı ADS1115 ölçüm zinciriyle 5A/1V, 15A/1V, 30A/1V ve 100A/1V SCT013 sensörlerinin karşılaştırılması
- **Rapor durumu:** İlk karşılaştırma ve kullanım kararı tamamlandı; tam kalibrasyon karakterizasyonu açık.
- **Ölçüm referansı:** PZEM
- **Karşılaştırma değişkeni:** BERO SCT013 ham RMS gerilimi (mV)
- **Yazılım/kalibrasyon:** Aynı BERO yazılımı; amper katsayısı karşılaştırma ölçütü olarak kullanılmadı.

---

## 1. Yönetici özeti

Bu deneyde dört farklı nominal akım aralığındaki SCT013 gerilim çıkışlı sensör, aynı ESP32D2 ve aynı ADS1115 kullanılarak, aynı BERO ölçüm yazılımı üzerinden sırayla test edildi. Böylece her sensör için farklı ADC, ESP32 veya yazılım zinciri kullanılmasından doğabilecek karşılaştırma farkları azaltıldı.

Yaklaşık 10 W akkor ampul yükünde PZEM akımı 0,045–0,046 A civarındayken dört sensörün ham RMS çıkışı kaydedildi. 100A/1V sensör ayrıca yaklaşık 0,045 A seviyesinde tekrarlandı ve 0,120 A ile 0,4725 A noktalarında test edildi.

Sonuçlar, 30A/1V sensörün düşük ev yükünde nominal beklentiye yakın sinyal verdiğini; 100A/1V sensörün ise nominal akım kapasitesi yüksek olmasına rağmen 0,045 A düzeyinde dahi tekrarlanabilir bir sinyal üretebildiğini gösterdi. Bu deney, BERO için ilk sensör yerleşim standardının belirlenmesini sağladı.

**Karar:** Ana pano için 100A/1V, fırın ve yüksek güçlü özel hatlar için 30A/1V, standart ev hatları için 15A/1V; mevcut üç adet 5A/1V sensör ise özel masaüstü/hassas deneyler için ayrılacaktır.

## 2. Amaç ve deney sorusu

Temel soru şuydu:

> Aynı primer akımı ve aynı ölçüm elektroniği altında farklı nominal akım sınıfındaki SCT013 sensörler, BERO'nun ADS1115 tabanlı ölçüm zincirine ne büyüklükte ham RMS gerilimi verir ve bu sinyal evdeki düşük güçlü yüklerde kullanılabilir mi?

Deneyin amaçları:

1. Sensörleri aynı ESP32 + ADS1115 zincirinde karşılaştırmak.
2. Akım kalibrasyon katsayısından bağımsız olarak ham RMS gerilimini değerlendirmek.
3. Yaklaşık 10 W seviyesindeki düşük akım davranışını gözlemek.
4. 100A/1V sensörün düşük akımda da kullanılabilir olup olmadığını daha yüksek akım noktaları ve tekrar ölçümüyle incelemek.
5. Sensörlerin BERO içindeki kullanım yerlerini belirlemek.

## 3. Deney düzeneği ve sabit tutulan koşullar

- **Denetleyici:** ESP32D2.
- **ADC:** ADS1115.
- **Ölçüm zinciri:** Aynı ESP32, aynı ADS1115, aynı BERO yazılımı ve aynı ham RMS hesaplama yaklaşımı.
- **Sensör bağlantısı:** Dört SCT013 sensör aynı zincire sırayla bağlandı; dört sensör aynı anda okunmadı.
- **Düşük yük:** 10 W akkor ampul.
- **Referans ölçer:** PZEM; her ölçüm serisinin akım/güç değeri kendi CSV kaydından değerlendirildi.
- **Ana karşılaştırma büyüklüğü:** BERO SCT013 Ham RMS Gerilimi.
- **Kullanılmayan büyüklük:** Sensörlere özel amper kalibrasyon katsayısı. Bu deneyde ham gerilim karşılaştırmasını değiştirmemesi için uygulanmadı.
- **Ek gözlem:** Yüksüz RMS taban değerleri.

Bu yaklaşım, sensör değişkenini ön plana çıkarmak için ölçüm elektroniğini sabit tutar. Ancak sensörler sırayla bağlandığından şebeke akımının her seri sırasında aynı olduğu varsayılmamış; PZEM değeri referans olarak tutulmuştur.

## 4. Sensörler ve burden bilgileri

| Sensör | Burden bilgisi | Bilginin niteliği |
|---|---:|---|
| 5A/1V | 390 Ω varsayımı | Önceki matematiksel eşleştirme; bu raporda fiziksel teyit yok |
| 15A/1V | 120 Ω varsayımı | Önceki matematiksel eşleştirme; bu raporda fiziksel teyit yok |
| 30A/1V | Tek 82 Ω direnç | Kullanıcının sensör üzerinde okuduğu fiziksel bilgi |
| 100A/1V | 22 Ω // 2200 Ω | Kullanıcının sensör üzerinde okuduğu fiziksel bilgi |

100A sensörün paralel direnç eşdeğeri:

`R_{eq} = (22 \times 2200)/(22+2200) = 21,78\ \Omega`

30A sensörde tek 82 Ω direnç vardır; bu model için 2200 Ω paralel direnç kullanılmamıştır.

**Burden yorumunun sınırı:** Burden direnci CT sekonder akımını gerilime dönüştüren yükün parçasıdır. Sensörün sarım oranı, üretim toleransı ve iç bağlantısı da çıkış oranını etkiler. Dolayısıyla direnç bilgisi nominal çıkış teorisini yorumlamaya yardım eder; tek başına tam dönüşüm oranını veya kalibrasyon doğruluğunu ispatlamaz.

## 5. Düşük yük karşılaştırması — yaklaşık 10 W

PZEM akımı yaklaşık 0,045–0,046 A iken alınan ham RMS değerleri:

| Sensör | Nominal çıkış oranı | 0,045 A için teorik RMS | BERO ham RMS | Yüksüz ham RMS |
|---|---:|---:|---:|---:|
| 5A/1V | 5 A / 1 V | 9,000 mV | 8,127 mV | 1,939 mV |
| 15A/1V | 15 A / 1 V | 3,000 mV | 2,476 mV | 0,769 mV |
| 30A/1V | 30 A / 1 V | 1,500 mV | 1,573 mV | 0,450 mV |
| 100A/1V | 100 A / 1 V | 0,450 mV | 0,580 mV* | yazılım 0,000 mV gösterdi** |

`V_{out,rms} = I_{primary}/I_{nominal}\times1V` nominal oran yaklaşımı kullanılmıştır. Teorik değerler yaklaşık karşılaştırma referansıdır; sensör toleranslarını veya ölçüm belirsizliğini içermez.

- 5A/1V ölçümü teorik değerin yaklaşık %9,7 altındadır.
- 15A/1V ölçümü teorik değerin yaklaşık %17,5 altındadır.
- 30A/1V ölçümü teorik değerin yaklaşık %4,9 üstündedir.
- 100A/1V ilk seri medyanı teorik değerin yaklaşık %28,9 üstündedir.

* 100A için ilk karşılaştırma serisinin medyanı verilmiştir. Daha sonra yapılan tekrarların istatistikleri Bölüm 6'dadır.
** Yüksüz ekranda 0,000 mV görünmesi analog girişte fiziksel gürültünün sıfır olduğunu kanıtlamaz; yazılımın çözünürlük, eşik veya yuvarlama davranışı etkili olabilir.

## 6. 100A/1V sensörün tekrar ve ara akım testleri

100A sensör için üç ayrı yük noktası ve 10 W tekrar kaydı incelendi.

| PZEM akımı | Yaklaşık güç | Örnek sayısı | Ham RMS ortalaması | Medyan | Standart sapma |
|---:|---:|---:|---:|---:|---:|
| 0,045 A | 10,0–10,1 W | 163 | 0,5782 mV | 0,5800 mV | 0,0425 mV |
| 0,1195 A | yaklaşık 27,3 W | 56 | 1,1599 mV | 1,1630 mV | 0,0495 mV |
| 0,4725 A | yaklaşık 108,2 W | 51 | 4,5190 mV | 4,5168 mV | 0,0430 mV |

100A/1V nominal oranıyla teorik değerler:

| PZEM akımı | Teorik RMS | Ölçülen ortalama | Yaklaşık sapma |
|---:|---:|---:|---:|
| 0,045 A | 0,450 mV | 0,5782 mV | +%28,5 |
| 0,1195 A | 1,195 mV | 1,1599 mV | -%2,9 |
| 0,4725 A | 4,725 mV | 4,5190 mV | -%4,4 |

10 W seviyesindeki iki ayrı ölçümde yaklaşık 0,58 mV medyanın tekrar etmesi, bu seviyede sensörün tekrarlanabilir sinyal ürettiğine dair kanıttır. Bununla birlikte sinyalin küçük olması nedeniyle yüksüz taban ve gürültü etkisi önemini korur. 0,12 A ve 0,4725 A noktalarında nominal oranla uyum daha yakındır.

Bu veriler, 100A sensörün yalnızca yüksek akım devrelerinde kullanılabileceği varsayımını desteklememektedir. Test edilen ev yükü aralığında düşük akımı da ölçülebilir biçimde takip etmiştir.

## 7. Teori ile deneyin birlikte değerlendirilmesi

Nominal SCT013 çıkış oranı, aynı primer akımında sensörün yaklaşık RMS gerilim ölçeğini verir. Burden direnci de sekonder akımın gerilime çevrilmesinde rol oynar. Deneyde:

- 30A sensörün 82 Ω burden bilgisiyle 0,045 A'da 1,573 mV ölçmesi, 1,50 mV nominal beklentiye yakındır.
- 100A sensörde 22 Ω ve 2200 Ω paralelinin 21,78 Ω eşdeğeri hesaplandı. Sensör 0,12 A ve 0,4725 A noktalarında nominal 100A/1V ölçeğine yakın sonuçlar verdi.
- 5A ve 15A sensörlerin ham RMS değerleri de nominal teorik mertebededir; ancak burden eşleştirmeleri fiziksel direnç okumasıyla teyit edilmediği için bu iki modelin direnç bazlı açıklaması geçici kabul edilmelidir.

Sonuç olarak deney, nominal oran teorisinin ölçüm sonuçlarını genel mertebe bakımından desteklediğini gösterir. Fakat yalnızca burden dirençleriyle tüm sapmaları açıklamak mümkün değildir. Sarım oranı, sensör toleransı, gerçek primer akımı, analog giriş koşulları ve RMS algoritmasının taban davranışı da etkilidir.

## 8. BERO sensör kullanım kararı

| BERO kullanım alanı | Seçilen sensör | Gerekçe |
|---|---|---|
| Ana pano / ana besleme | **100A/1V** | Geniş akım aralığı; test edilen düşük akım noktalarında da ölçülebilir sinyal |
| Mutfak fırını ve yüksek güçlü özel hatlar | **30A/1V** | 0,045 A'da nominal beklentiye yakın ham RMS; yüksek güçlü hatlara ayrılmış aralık |
| Standart ev hatları | **15A/1V** | Hassasiyet ve akım kapasitesi dengesi |
| Masaüstü / özel hassas deneyler | **Mevcut 3 adet 5A/1V** | Özel düşük akım deneylerinde kullanılmak üzere elde tutulacak |

Bu seçim sensörün nominal ölçüm aralığına ilişkin bir donanım tercihidir. Sensör nominal değeri, kablo kesiti, sigorta değeri veya hattın izin verilen akımını belirlemez. Her kurulumda hattın gerçek maksimum akımı, CT'nin mekanik/elektriksel uygunluğu ve güvenli montaj koşulları ayrıca değerlendirilmelidir.

## 9. Deneyin sınırları

Bu çalışma aşağıdakileri **kanıtlamaz**:

1. Tüm sensörlerin tüm akım aralığında kalibrasyon doğruluğunu.
2. Faz hatası, güç faktörü veya aktif güç doğruluğunu.
3. Harmonikli ve doğrusal olmayan yüklerde eşit performansı.
4. 100A sensörün gerçek minimum ölçüm sınırını; yalnız test edilen noktaları gösterir.
5. ADS1115'in tüm analog pin mutlak gerilim ve ortak-mod koşullarının bu deneyde bağımsız olarak doğrulandığını.
6. 5A/1V ve 15A/1V burden dirençlerinin fiziksel olarak kesin teyit edildiğini.

100A sensörün 10 W noktasında ölçülebilir ve tekrarlanabilir çıkış vermesi, sıfıra yakın akımlarda sınırsız hassasiyet anlamına gelmez. Daha düşük akım sınırı için yüksüz taban, tekrar dağılımı ve sinyal/gürültü oranı ayrı deneyle belirlenmelidir.

Bu çalışmada yeni YAML/firmware üretilmedi veya mevcut referans kod değiştirilmedi. Gerçek ESPHome seri logu ve ham ADC count dökümü bu raporun kanıt setinde bulunmamaktadır. Kaynak olarak kullanıcı tarafından sağlanan Home Assistant History CSV dışa aktarımları ve bu dosyalardan çıkarılan istatistikler kullanılmıştır.

## 10. Veri kaynakları ve izlenebilirlik

Analizde kullanılan kullanıcı tarafından sağlanan CSV dışa aktarımlarının dosya adları:

- `history - 2026-12-28T224149.062.csv` — ilk 10 W sensör karşılaştırma serisi.
- `history - 2026-12-28T230347.351.csv` — 100A/1V, yaklaşık 0,045 A tekrar testi.
- `history - 2026-12-28T225855.657.csv` — 100A/1V, yaklaşık 0,120 A testi.
- `history - 2026-12-28T225550.994.csv` — 100A/1V, yaklaşık 0,4725 A testi.

Bu dosya adları izlenebilirlik amacıyla yazılmıştır; CSV dosyalarının kendileri bu rapor oluşturulurken GitHub deposuna yüklenmemiştir. Ham CSV'ler ayrıca depoya eklendiğinde bu bölüm gerçek depo bağlantılarıyla güncellenmelidir.

## 11. Nihai karar ve sonraki çalışma

**İlk BERO SCT013 sensör yerleşimi kabul edildi:**
- Ana pano: 100A/1V.
- Fırın/yüksek güçlü özel hatlar: 30A/1V.
- Standart ev hatları: 15A/1V.
- Özel masaüstü/hassas ölçümler: eldeki 3 adet 5A/1V.

MOD2-GRV006 açık kalacaktır. Sonraki aşamada aynı ölçüm zinciriyle farklı yük noktalarında 15A ve 30A karşılaştırması, 100A düşük akım taban/gürültü karakterizasyonu, tüm aralık lineerlik ve kalibrasyon kontrolleri yürütülecektir.

**Deneyin ana kazanımı:** Sensörleri aynı ESP32 ve aynı ADS1115 ile karşılaştırmak, nominal akım kapasitesinin tek başına düşük akımda ölçüm yeteneğini belirlemediğini gösterdi. BERO için sensör dağılımı kararı ölçüm verisi ve nominal teori birlikte değerlendirilerek verildi.
