# 2026-12-06 — Isı tabancası yükü: +78.96° faz adayı doğrulaması

## Kaynak ve sürüm
- Home Assistant history CSV: `history - 2026-12-06T132830.615.csv`
- Kaynak SHA-256: `60d18f2b714b5d5438976e9b48ace6f9bb3680d9f7d1cdada9a55046e5310f97`
- Ham arşiv: `RAPOR/KAYIT/2026-12-06-ISI-TABANCASI-78-96-FAZ-HISTORY.csv`
- Testte kullanılan YAML: `KOD/AKTIF-GUC-PF-TEST-0.3-FAZ78-96-ADAYI/esp32d2.yaml`
- Repo'daki bu YAML sürümü: `AKIM-KATSAYI-TEST-0.3-FAZ78-96-ADAYI`, `PHASE_CANDIDATE_DEG = 78.96`.
- Ham veride Home Assistant faz sensörü test boyunca 78.96° değerini göstermektedir.
- K=27.0829 A/V, gerilim ölçeği 1420.4, faz adayı 78.96°; bu testte kod veya katsayı değiştirilmemiştir.
- Kaynak dönemi: 2026-12-06 10:25:00–10:28:29.959 UTC (13:25:00–13:28:29.959 Türkiye saati).
- Ham CSV: 3272 kayıt satırı + başlık.

## Kararlı bölümlerin seçimi
- Yaklaşık 750 W: 13:26:10–13:26:59 Türkiye saati; 50 adet 1 saniyelik BERO örneği.
- Kademe geçişi: yaklaşık 13:27:00–13:27:14; 292 W → 755 W plato → 962 W ara seviye → 1499 W yüksek kademe geçişi. Kararlı ortalamaya katılmadı.
- Yaklaşık 1505 W: 13:27:15–13:28:18; 64 adet 1 saniyelik BERO örneği.
- Kapanış: 13:28:19 civarında PZEM akım ve güç 0'a düştü; bu örnek yüksek kademe ortalamasına dahil edilmedi.
- Zamanlar Türkiye saati olarak yazılmıştır; kaynak CSV UTC zaman damgası taşır.

## BERO / PZEM karşılaştırması

| Ölçüm | Yaklaşık 750 W BERO | PZEM | Yaklaşık 1505 W BERO | PZEM |
|---|---:|---:|---:|---:|
| Vrms | 226.424 V | 226.424 V | 224.553 V | 224.589 V |
| Irms | 3.6515 A | 3.6108 A | 6.7178 A | 6.7050 A |
| Aktif güç | 753.831 W (78.96°) | 748.582 W | 1501.489 W (78.96°) | 1505.605 W |
| Görünür güç | 826.787 VA | 817.567 VA* | 1508.509 VA | 1505.859 VA* |
| PF | 0.91175 | 0.91520 | 0.99519 | 1.00000** |

*PZEM VA, PZEM gerilim ortalaması × akım ortalaması üzerinden türetilmiştir; bağımsız PZEM VA sensör kaydı değildir.
**Yüksek kademe PZEM PF history değeri 1.00 olarak tek değişim kaydından taşınmıştır; BERO'nun tekrarlı PF örnekleriyle aynı örnekleme sıklığında bağımsız bir ortalama değildir.

## Hata değerlendirmesi
- 750 W kademesi: gerilim farkı +0.0002%, akım farkı +1.127%, aktif güç farkı +0.701%, görünür güç farkı +1.128%, PF farkı -0.00345.
- 1505 W kademesi: gerilim farkı -0.016%, akım farkı +0.192%, aktif güç farkı -0.273%, görünür güç farkı +0.176%, PF farkı (PZEM'in taşınan 1.00 değerine göre) -0.00481.

Bu sonuçlar her iki güç seviyesinde de BERO 78.96° aktif güç değerinin PZEM'e yaklaşık %0.7 içinde yaklaştığını gösterir. Gerilim uyumu çok yüksek; yüksek kademede akım da yaklaşık %0.2 farktadır. Düşük kademedeki akım farkı %1.13'tür ve aktif güç farkının bir kısmını açıklayabilir.

## Faz düzeltmesinin rolü
- 750 W bölümünde BERO fazsız `Praw` yaklaşık 168.10 W iken +78.96° sonucu 753.83 W'tur; PZEM 748.58 W.
- 1505 W bölümünde BERO fazsız `Praw` yaklaşık 420.40 W iken +78.96° sonucu 1501.49 W'tur; PZEM 1505.60 W.
- Faz düzeltmesi olmadan aktif gücün ciddi biçimde düşük kalması, SCT akım işaretinin/örnekleme zincirinin gerilimle göreli faz farkının yazılımsal olarak düzeltilmesi gerektiğini desteklemektedir.

## Ölçüm kararlılığı
| Parametre | 750 W bölümü | 1505 W bölümü |
|---|---:|---:|
| BERO SPS ortalaması | 272.80 sample/s | 272.78 sample/s |
| 50 Hz fit hata RMS | 0.00604 V | 0.00594 V |
| BERO P standart sapması | 8.45 W | 10.03 W |
| PZEM taşınan history P standart sapması | 1.88 W | 3.23 W |

BERO saniyelik ölçümleri PZEM'in daha seyrek güncellenen ve basamaklı history değerlerinden daha oynaktır. Ortalama karşılaştırma yakındır; örnekten örneğe dalgalanma ve filtreleme ayrı takip edilmelidir. İki kararlı bölümde BERO akım, gerilim ve PF geçerlilik durumları 1 olarak görünmekte; I2C hata/timeout sayıları 0 olarak kaydedilmiştir.

## 80° ile bağlam
Önceki 6 Aralık 2026 ısı tabancası testinde +80° sürümünde:
- Yaklaşık 750 W bölümünde BERO 753.56 W, PZEM 749.21 W (yaklaşık +0.58%).
- Yaklaşık 1485 W bölümünde BERO 1477.09 W, PZEM 1484.78 W (yaklaşık -0.52%).

Yeni 78.96° çalışmasında:
- Yaklaşık 750 W: +0.70%.
- Yaklaşık 1505 W: -0.27%.

Yeni çalışma yüksek güç bölümünde biraz daha iyi, düşük güç bölümünde biraz daha kötü görünmektedir. Farklar küçük; güç kademeleri ve PZEM'in ölçüm güncelleme pencereleri aynı olmadığından bu iki koşuyu açı karşılaştırması için kontrollü A/B testi saymıyoruz.

## Karar
1. **78.96° faz adayı ısı tabancasının iki kararlı güç seviyesinde de PZEM aktif gücüyle iyi uyum gösterdi.**
2. Aktif güç farkı düşük kademede +0.70%, yüksek kademede -0.27%.
3. Gerilim ölçümü neredeyse birebir; akım farkı düşük kademede +1.13%, yüksek kademede +0.19%.
4. Düşük kademede BERO PF 0.9117, PZEM PF 0.9152; yüksek kademede BERO 0.9952, PZEM history 1.00 kaydıdır.
5. Bu veri +78.96° değerini destekler; ancak fan testinde 1. ve 2. kademelerde güç hâlâ PZEM'den %3–5 yüksek olduğundan tüm yükler için evrensel faz kalibrasyonu sonucu değildir.
6. K=27.0829 ve RN ölçeği 1420.4 değiştirilmemelidir. Firmware değiştirilmedi; bu rapor ayrı bir çapraz yük doğrulamasıdır.

## Arşiv
- Ham kaynak: `RAPOR/KAYIT/2026-12-06-ISI-TABANCASI-78-96-FAZ-HISTORY.csv`
- İki güç seviyesi özet CSV: `RAPOR/KAYIT/2026-12-06-ISI-TABANCASI-78-96-IKI-KADEME-OZET.csv`
- Deney YAML: `KOD/AKTIF-GUC-PF-TEST-0.3-FAZ78-96-ADAYI/esp32d2.yaml`
