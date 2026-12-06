# 2026-12-06 — Fan 1 / 2 / 3 hız kademeleri: BERO 0.3 / PZEM çapraz doğrulaması

## Kaynak ve sürüm
- Kaynak Home Assistant history export: `history - 2026-12-06T130221.583.csv`
- İncelenen firmware: `KOD/AKTIF-GUC-PF-TEST-0.3-CALISAN/esp32d2.yaml`
- Firmware değiştirilmedi; ölçüm K=27.0829, RN ölçeği 1420.4 ve +80° faz adayı ile yapıldı.
- CSV aralığı: 2026-12-06 09:55:00–10:02:20 UTC (12:55:00–13:02:20 Türkiye saati).
- Fan hızları PZEM aktif güç platolarından ayrıldı. Geçiş anları kararlı ortalamalara dahil edilmedi.
- BERO history değerleri 1 saniye zaman kovalarına alınıp ileri taşınan son değer yaklaşımıyla özetlendi. PZEM history değerleri de son bilinen değer olarak zaman boyunca taşındı; PZEM history olay sayısı seyrek ve kuantalıdır. Bu nedenle karşılaştırma aynı anda alınmış ADC örneklemesi değil, zaman aralığı bazlı history karşılaştırmasıdır.

## Kararlı kademe aralıkları
| Kademe | Türkiye saati | BERO 1 saniyelik kova | PZEM aktif güç değişim kaydı |
|---|---|---:|---:|
| Fan 1 | 12:55:35–12:57:54 | 140 | 16 |
| Fan 2 | 12:58:05–13:00:29 | 145 | 16 |
| Fan 3 | 13:00:45–13:01:59 | 75 | 11 |

## BERO / PZEM sonuçları

| Ölçüm | Fan 1 BERO | Fan 1 PZEM | Fan 2 BERO | Fan 2 PZEM | Fan 3 BERO | Fan 3 PZEM |
|---|---:|---:|---:|---:|---:|---:|
| Vrms | 227.433 V | 227.594 V | 227.382 V | 227.580 V | 227.962 V | 228.172 V |
| Irms | 0.1057 A | 0.1066 A | 0.1198 A | 0.1199 A | 0.1615 A | 0.1616 A |
| Aktif güç | 22.283 W (P80) | 21.310 W | 25.682 W (P80) | 24.558 W | 36.716 W (P80) | 36.559 W |
| Görünür güç | 24.047 VA | 24.253 VA* | 27.244 VA | 27.291 VA* | 36.817 VA | 36.870 VA* |
| PF | 0.9266 (PF80) | 0.8781 | 0.9427 (PF80) | 0.8996 | 0.9972 (PF80) | 0.9900 |

*PZEM görünür güç, PZEM gerilim ortalaması × akım ortalamasından türetilmiştir; ayrı PZEM VA sensör kaydı değildir.

### Aktif güç farkı
- Fan 1: +%4.56.
- Fan 2: +%4.58.
- Fan 3: +%0.43.

### PF farkı
- Fan 1: +0.0484 (yaklaşık +4.84 yüzde puanı).
- Fan 2: +0.0431 (yaklaşık +4.31 yüzde puanı).
- Fan 3: +0.0072 (yaklaşık +0.72 yüzde puanı).

Gerilim hatası üç hız kademesinde de yaklaşık %0.1'in altında; akım farkı Fan 1'de yaklaşık -%0.84, Fan 2'de -%0.08, Fan 3'te -%0.06'dır. Dolayısıyla temel uyuşmazlık gerilim veya akım ölçeğinde değil, aktif güç/PF faz hesabındadır.

## Fazsız ölçüm ve faz davranışı
- Fan 1 ortalama `Praw = -3.977 W`, `P80 = 22.283 W`.
- Fan 2 ortalama `Praw = -3.794 W`, `P80 = 25.682 W`.
- Fan 3 ortalama `Praw = +6.869 W`, `P80 = 36.716 W`.

Fazsız aktif güç Fan 1 ve Fan 2'de negatif görünürken Fan 3'te pozitiftir. Bu değerler faz düzeltmesiz yazılım projeksiyonudur; doğrudan gerçek tüketimin negatif olduğu anlamına gelmez. +80° düzeltme tüm kademeleri pozitif aktif güç bölgesine taşır. Buna rağmen Fan 1 ve 2'de PZEM'e göre yaklaşık %4.6 yüksek sonuç verir; Fan 3'te uyum çok daha iyidir.

## 73.7° ara açı hesabı — model tahmini, henüz cihaz testi değil
Mevcut yazılımın aynı örnek dizisi için ürettiği fazsız aktif güç ve +80° aktif güç sonuçları kullanılarak faz açısı ara değeri hesaplandı. Sinüzoidal fit modelinde güç, faz açısı için şu biçimde ifade edilebilir:

`P(θ) = A cos(θ) + B sin(θ)`

Burada `A`, fazsız `Praw`; `B` ise mevcut `Praw` ve `P80` sonuçlarından geri hesaplanan ikinci bileşendir. Fan 1, Fan 2 ve Fan 3 PZEM ortalama aktif güçlerine göre yüzde hata kareleri en aza indirildiğinde fan verisinin ortak en iyi açısı yaklaşık **73.69°** bulunur.

Bu modelde 73.69° ile tahmin edilen değerler:
| Kademe | Model P73.69 | PZEM P | Tahmini fark |
|---|---:|---:|---:|
| Fan 1 | 21.272 W | 21.310 W | -%0.18 |
| Fan 2 | 24.606 W | 24.558 W | +%0.19 |
| Fan 3 | 36.548 W | 36.559 W | -%0.03 |

Bu değerler firmware'den ölçülmüş sonuç değildir. Mevcut iki faz noktası (0° ve 80°) kullanılarak matematiksel ara değer hesaplanmıştır. Örnek zaman hizalaması ve PZEM'in seyrek/yuvarlanmış history kayıtları nedeniyle bu tahmin doğrudan yeni kalibrasyon kararı olarak alınmamalıdır. 3 LED verisi de aynı modele eklendiğinde ortak en iyi açı yaklaşık 73.6° civarındadır; bu da ayrı bir 74° test adayını destekleyen ek bir ipucudur.

## Örnekleme ve veri kalitesi
- BERO efektif örnekleme hızı üç kademede yaklaşık 273 sample/s.
- Ölçüm penceresi her döngüde yaklaşık 200 ms; tipik N yaklaşık 55.
- Ortalama fit hata RMS'i yaklaşık 0.0053–0.0057 V aralığındadır.
- Fan çalışmasının üç kararlı bölümünde BERO akım ve gerilim ölçüm geçerlilikleri 1 olarak görülmüştür.
- Fan kapatıldıktan sonra sıfıra yakın yükte geçerlilik bayraklarında kısa süreli değişim görülmüştür; bu, kararlı fan ölçüm bölümlerine dahil edilmemiştir.
- BERO P80'nin örnekten örneğe değişimi PZEM'in seyrek güncellenen history değerlerinden daha geniştir. Kararlı ortalamalar güçlü karşılaştırma sağlar; dinamik cevap ve filtreleme ayrı konudur.

## Karar
1. **Fan hız 1, 2 ve 3 testleri ölçüm olarak başarılıdır:** Vrms ve Irms PZEM'e çok yakındır.
2. **+80° düzeltme Fan 3'te çok iyi, Fan 1 ve Fan 2'de fazla yüksek güç/PF üretmektedir.** +80° değerini bu aşamada evrensel kalibrasyon olarak onaylamıyoruz.
3. Fan verisinden hesaplanan yaklaşık 73.7° ara değer üç hızın aktif gücünü PZEM'e model üzerinde yaklaştırmaktadır. Bu, yeni firmware'de doğrudan sınanması gereken bir adaydır; mevcut çalışan sürümde hiçbir değişiklik yapılmamıştır.
4. K=27.0829 ve gerilim ölçeği 1420.4 korunmuştur. Fan verisi bu katsayıların değiştirilmesini gerektiren bir kanıt sunmamaktadır.
5. Sonraki kontrollü adım, çalışan 0.3 kopyasını bozmadan ayrı bir yaklaşık 74° aday firmware hazırlamak veya açı değerini ayarlanabilir yaparak Fan 1/2/3 ve LED yüklerinde doğrudan karşılaştırmaktır.

## Arşiv
- Kademe özet tablosu: `RAPOR/KAYIT/2026-12-06-FAN-1-2-3-KADEME-OZETI.csv`
- Bu dosya, kaynak history export'un tamamı değildir; üç kararlı hız kademesinin bir saniyelik özet istatistiklerini ve zaman aralıklarını saklar.
