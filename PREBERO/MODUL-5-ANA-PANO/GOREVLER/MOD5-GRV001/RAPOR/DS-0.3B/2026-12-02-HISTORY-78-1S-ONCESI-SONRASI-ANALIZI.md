# MOD5-GRV001 — history (78).csv ile DS-0.2 / DS-0.3B öncesi-sonrası karşılaştırması

- **Tarih:** 2026-12-02
- **Görev:** MOD5-GRV001
- **Karşılaştırılan sürümler:** DS-0.2 (RN + SCT ardışık MUX) / DS-0.3B (RN-only continuous)
- **Kaynak veri:** Kullanıcının sağladığı `history (78).csv` (8.517 satır, Home Assistant state history)
- **Saat dilimi:** CSV UTC timestamp'leri Europe/Istanbul'a çevrildi.
- **Geçiş sınırı:** DS-0.3B'nin ilk yeni BERO gerilim değeri 05:16:30.041 yerel saat (02:16:30.041 UTC). Son DS-0.2 BERO gerilim örneği 05:16:09.077'dir; OTA/değişim sırasında yaklaşık 21 saniyelik BERO veri aralığı vardır.
- **Durum:** 1 saniyelik zaman dilimiyle önce/sonra karşılaştırması tamamlandı. Kalibrasyon ve mutlak doğruluk kabulü değildir.

## 1. Hesap yöntemi

BERO şebeke gerilimi state kayıtları yerel saat diliminde saniye başlangıcına göre 1 saniyelik dilimlere ayrıldı; aynı saniyeye düşen BERO örneklerinin aritmetik ortalaması alındı. Boş saniyeler hesaba katılmadı. Standart sapma, bu 1 saniyelik ortalama serisinin örnek standart sapmasıdır (ddof=1).

- **Önce / DS-0.2:** BERO'nun yeni firmware başlangıcından önceki state kayıtları. Yaklaşık 1 örnek/saniye.
- **Sonra / DS-0.3B:** 05:16:30.041'den 05:18:44.884'e kadar BERO state kayıtları. Yaklaşık 4–6 örnek/saniye.
- PZEM ortalamaları, aynı önce/sonra duvar saati bölümlerindeki PZEM state kayıtlarından hesaplandı; PZEM verisi saniyelik BERO binlerine yeniden örneklenmedi.
- Ham CSV kişisel ev ölçüm geçmişi içerdiğinden GitHub deposuna kopyalanmadı. Depoya yalnızca türetilmiş toplu istatistik ve yöntem kaydedildi; ham dosya kullanıcı tarafından sağlanan konuşma dosyasında kalır.

## 2. Bir saniyelik BERO karşılaştırması

| Ölçüt | Önce — DS-0.2 | Sonra — DS-0.3B |
|---|---:|---:|
| BERO ham state sayısı | 371 | 659 |
| Dolu 1 s BERO dilimi | 369 | 135 |
| BERO 1 s dilim ortalaması | 234.686 V | 234.271 V |
| BERO 1 s ortalamalarının std sapması | 2.097 V | 0.662 V |
| BERO efektif SPS medyanı | 238.05 read/s | 354.57 read/s |
| Pencere başına örnek sayısı medyanı | 48 | 71 |

BERO 1 saniyelik ortalamalarının standart sapması:

- Mutlak azalma: **1.435 V**
- Oransal azalma: **%68.4**
- Saçılma oranı: önce/sonra **3.17 kat**

Bu sonuç, yeni sürümde daha yoğun örnek alınmasının 1 saniyelik ortalama gerilim serisini belirgin biçimde sakinleştirdiğini gösterir. Bu, ölçüm doğruluğunun aynı oranda arttığını göstermez. Yeni dönemde 1 saniyelik dilimlerin çoğunda yaklaşık beş BERO ölçümü vardır; eski dönemde çoğunlukla tek ölçüm vardır. Dolayısıyla gözlenen iyileşme, tek-kanal örnekleme düzeninin ürettiği daha yoğun veri üzerinde saniyelik özetleme davranışını da içerir.

## 3. PZEM ile ortalama karşılaştırması

| Ölçüt | Önce — DS-0.2 | Sonra — DS-0.3B |
|---|---:|---:|
| PZEM gerilim kaydı sayısı | 60 | 23 |
| PZEM ortalaması | 234.613 V | 234.217 V |
| BERO 1 s ortalaması | 234.686 V | 234.271 V |
| BERO − PZEM ortalama farkı | +0.072 V | +0.054 V |

Her iki dönemde de BERO ve PZEM ortalamaları birbirine yakındır. PZEM, burada karşılaştırma referansıdır; mutlak ground truth değildir. Özellikle PZEM'in daha seyrek state güncellemesi BERO'nun 200 ms ham pencere dinamiğini bire bir temsil etmez.

DS-0.3B döneminde PZEM state güncellemelerinin medyan aralığı **5.001 s**, ortalama aralığı **5.651 s** olarak hesaplandı; bazı aralıklar 10 saniyeye uzamıştır. Bu, state yayın sıklığıdır; PZEM'in iç RMS/ortalama algoritmasının kesin pencere uzunluğunu kanıtlamaz.

## 4. Beş ve yirmi beş pencere medyanları

DS-0.3B dönemindeki Home Assistant rolling median serilerinden:

| BERO istatistiği | Ortalama | Serinin std sapması |
|---|---:|---:|
| Son 5 pencere medyanı | 234.280 V | 0.702 V |
| Son 25 pencere medyanı | 234.294 V | 0.328 V |
| PZEM ham state ortalaması | 234.217 V | — |

Son 25 pencere medyanı, bu veri kesitinde son 5 pencere medyanına göre daha düşük zaman serisi saçılması üretmiştir; iki rolling median ortalaması da PZEM ortalamasına yakındır. Bunun karşılığı daha uzun tepki/yerleşme süresidir: 5 pencere yaklaşık 1 saniye, 25 pencere yaklaşık 5 saniye geçmişi temsil eder. Bu iki filtre farklı amaçlara hizmet eder ve ham değerin yerine geçirilmemelidir.

Mevcut dönemdeki MAD serileri de kaydedilmiştir: son 5 pencere MAD medyanı 0.633 V (ortalama 0.734 V); son 25 pencere MAD medyanı 0.837 V (ortalama 0.849 V). MAD, pencere içindeki yerel dağılımın robust saçılma ölçüsüdür; kalibrasyon hatası veya doğruluk değeri değildir.

## 5. Örnekleme sınırı ve uzun aralık

DS-0.3B dönemindeki efektif register okuma hızının medyanı **354.57 read/s**'dir; 500 read/s scheduler çağrı hedefinin altındadır. Okuma aralığı diagnostic kayıtlarında tek bir pencerede **47.0 ms maksimum** değer görülmüştür (05:17:18.421 yerel saat).

Bu nedenle mevcut loglar:
- Her register okumasının ADS1115'te yeni tamamlanmış bir dönüşüme karşılık geldiğini kanıtlamaz.
- ADC'nin 860 SPS iç conversion ayarının yazılım tarafından aynı hızda okunduğunu göstermez.
- Aralıklı scheduler gecikmelerinin tüm nedenlerini (I2C, ESPHome task zamanlaması, logger/HA yayın yükü) tek başına ayırt etmez.

Ortalama register okuma aralığı yeni dönemde yaklaşık 2.82 ms olsa da, 47 ms'lik uç değer ayrıca izlenmelidir.

## 6. Sonuç

DS-0.3B ile RN-only çalışma, DS-0.2'ye göre efektif register okuma hızını yaklaşık 238 read/s medyanından 355 read/s medyanına çıkarmıştır. Aynı bir saniyelik özet yönteminde BERO gerilim saçılması 2.097 V'tan 0.662 V'a düşmüş; BERO ve PZEM ortalamaları iki dönemde de yakın kalmıştır.

**Teknik karar:** DS-0.3B, örnekleme yoğunluğu ve bir saniyelik gerilim serisi saçılması bakımından DS-0.2'ye göre olumlu sonuç vermiştir. Bu sonuç “gerilim doğruluğu %68 arttı” biçiminde yorumlanmayacaktır. PZEM karşılaştırması zaman yayın sıklığı farkı belirtilerek sürdürülecek; ham 200 ms BERO değeri, 5 pencere medyanı ve 25 pencere medyanı ayrı izlenecektir.

### Bir sonraki izleme düzeni

1. Aynı grafikte `BERO Sebeke Gerilimi` ham 200 ms değerini, `Son 5 Pencere Medyan`, `Son 25 Pencere Medyan` ve PZEM gerilimini ayrı seriler halinde göster.
2. PZEM'in her state timestamp'ini koru. BERO rolling median ile eşleştirmede PZEM zamanına en yakın önceki BERO değeri ve aradaki zaman farkını kaydet; çok eski eşleşmeleri geçersiz say.
3. 47 ms maksimum okuma aralığını yeni testlerde ayrı takip et. Ortalama SPS yanında DT_MAX ve pencere geçerlilik/I2C sayaçları da alınmalı.
4. Aynı yük koşulunda daha uzun zaman aralığında tekrar et; yük değişimi varsa değişim zamanı ayrıca etiketlenmeli.
5. Ham BERO/PZEM CSV kullanıcı dosyasında korunmalı; GitHub'a yalnızca kullanıcı açıkça isterse ham zaman serisi aktarılmalı.

## 7. Kaynak ve bağlantılar

- Kod: [DS-0.3B `esp32d2.yaml`](../../KOD/DS-0.3B/esp32d2.yaml)
- İlk OTA/runtime log kesiti: [DS-0.3B ham runtime logu](../../LOG/DS-0.3B/2026-12-02-ESP32D2-DS-0.3B-RN-ONLY-RUNTIME-OTA.txt)
- İlk runtime raporu: [DS-0.3B RN-only runtime raporu](2026-12-02-DS-0.3B-RN-ONLY-RUNTIME-RAPORU.md)
- Önceki aşama: [DS-0.2 runtime raporu](../../DS-0.2/2026-12-02-ESP32D2-RN-SCT-ILK-CALISMA-RAPORU.md)
