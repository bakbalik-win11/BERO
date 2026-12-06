# 2026-12-06 — Isı tabancası: +80° ve 78.96° faz düzeltme karşılaştırması

## Kaynak / sürüm
- Home Assistant history export: `history - 2026-12-06T131147.243.csv`
- Orijinal CSV SHA-256: `859c96a78cfac8dabb120df3f6586d6db30b1101586a804dadedaa219c1120fa`
- Kaynak aralığı: 2026-12-06 10:05:00–10:11:46 UTC (13:05:00–13:11:46 Türkiye saati).
- Aktif kod: `KOD/AKTIF-GUC-PF-TEST-0.3-CALISAN/esp32d2.yaml`; dosya ve firmware değiştirilmedi.
- Sabitler: K=27.0829 A/V, RN gerilim ölçeği=1420.4, firmware faz adayı=+80°.
- 78.96° değeri ütü testinden daha önce hesaplanan aday açıdır. Bu raporda mevcut `Praw` ve `P80` ölçümlerinden matematiksel olarak ara değer hesaplanmıştır; cihazda 78.96° ile yeni örnekleme yapılmamıştır.

## Kararlı bölümlerin seçimi
- Isı tabancası kapalı/başlangıç durumu yaklaşık 13:05–13:09:39; PZEM güç kaydı bu bölümde 0 W seviyesindedir. Bu kısım yük altında güç karşılaştırmasına dahil edilmedi.
- Yaklaşık 750 W kararlı bölüm: 13:09:45–13:10:48, 64 adet BERO saniyelik ölçüm, 11 PZEM güç güncellemesi.
- Geçiş bölümü yaklaşık 13:10:49–13:10:54; PZEM 861 W civarında ara değer verdiği için dışarıda bırakıldı.
- Yaklaşık 1.485 W kararlı bölüm: 13:10:55–13:11:36, 42 adet BERO saniyelik ölçüm, 9 PZEM güç güncellemesi.
- Kapanış bölümü yaklaşık 13:11:37'den sonra; dışarıda bırakıldı.
- Her dönem içinde BERO ve PZEM history değerleri bir saniyelik zaman çizgisine taşınarak ortalama alındı. PZEM history değişimleri yaklaşık 5 saniyede bir geldiğinden bu, zaman tabanlı history karşılaştırmasıdır; ADC seviyesinde aynı anda örnekleme değildir.

## Sonuçlar

| Ölçüm | Yaklaşık 750 W BERO | PZEM | Yaklaşık 1.485 W BERO | PZEM |
|---|---:|---:|---:|---:|
| Vrms | 225.980 V | 226.297 V | 222.926 V | 222.964 V |
| Irms | 3.6555 A | 3.6183 A | 6.6713 A | 6.6607 A |
| Aktif güç | 753.563 W (P80) | 749.211 W | 1,477.090 W (P80) | 1,484.783 W |
| Görünür güç | 826.068 VA | 818.806 VA* | 1,487.222 VA | 1,485.096 VA* |
| PF | 0.91223 (PF80) | 0.91391 | 0.99318 (PF80) | 1.00000** |

*PZEM görünür güç, PZEM gerilim ve akım ortalamalarının çarpımından türetilmiştir; ayrı bir VA sensör kaydı değildir.
**Yüksek güç bölümündeki PZEM PF history değeri 1.00 olarak kaydedilmiştir; bu, BERO ile aynı sıklıkta güncellenen bağımsız bir PF örnek dizisi değildir.

## 78.96° adayı ile karşılaştırma

| Güç bölümü | PZEM aktif güç | BERO P80 | P80 farkı | BERO P78.96 model | P78.96 farkı |
|---|---:|---:|---:|---:|---:|
| Yaklaşık 750 W | 749.211 W | 753.563 W | +0.581% | 754.111 W | +0.654% |
| Yaklaşık 1.485 W | 1,484.783 W | 1,477.090 W | -0.518% | 1,479.704 W | -0.342% |

- 78.96° modeli yüksek güç bölümündeki farkı bir miktar azaltıyor; düşük güç bölümündeki farkı ise biraz artırıyor.
- Her iki açı da iki güç bölümünde %0.7'den düşük ortalama aktif güç farkı veriyor.
- Bu testte 78.96° değerinin 80° değerine genel ve açık bir üstünlüğü yoktur. Firmware'deki +80° değerini değiştirmek için kanıt oluşmamıştır.
- 78.96° güçleri firmware'den ölçülmüş değildir. Kodun mevcut `Praw` ve `P80` sonuçlarından sinüzoidal model kullanılarak türetilmiş karşılaştırma değeridir.

## Gerilim / akım doğrulaması
- Yaklaşık 750 W: gerilim farkı -0.140%, akım farkı +1.028%.
- Yaklaşık 1.485 W: gerilim farkı -0.017%, akım farkı +0.160%.
- Bu karşılaştırma K=27.0829 veya 1420.4 katsayılarını değiştirmeyi gerektiren bir sapma göstermiyor.

## Örnekleme ve oynaklık
- Efektif örnekleme hızı yaklaşık 273 sample/s.
- 200 ms pencerede tipik örnek sayısı 55.
- Gerilim fit hata RMS ortalaması düşük güç bölümünde 0.00527 V, yüksek güç bölümünde 0.00582 V.
- BERO P80 standart sapması düşük bölümde 6.39 W, yüksek bölümde 9.64 W; PZEM taşınan history güç değerlerinin standart sapması sırasıyla 3.68 W ve 5.08 W. BERO'nun saniyelik okumaları PZEM'in seyrek history güncellemelerinden daha oynaktır; ortalama güç farkı ise küçüktür.

## Karar
1. Isı tabancası iki çalışma noktasında da BERO 0.3 ölçümünün PZEM ile ortalama aktif güç uyumu iyidir.
2. +80° düzeltme düşük güçte +0.58%, yüksek güçte -0.52% aktif güç farkı vermiştir.
3. 78.96° model karşılaştırması düşük güçte +0.65%, yüksek güçte -0.34% vermiştir. Bir kademe iyileşirken diğerinde kötüleştiği için açı değişikliği yapılmamalıdır.
4. PF80 ortalaması düşük güçte 0.9122 (PZEM 0.9139), yüksek güçte 0.9932 (PZEM history 1.00) seviyesindedir.
5. K=27.0829, RN ölçeği 1420.4 ve çalışan firmware +80° adayı korunmalıdır. Firmware değiştirilmedi.
6. Bu test; akkor, LED, fan, ütü ve ısı tabancası denemelerinin birlikte değerlendirilmesi için yeni bir çapraz yük verisidir. +80° düzeltmenin bütün yük türlerinde evrensel olduğu hâlâ garanti edilmez.

## Arşiv
- İki kararlı güç seviyesinin özet tablosu: `RAPOR/KAYIT/2026-12-06-ISI-TABANCASI-IKI-GUC-SEVIYESI-OZETI.csv`
- Orijinal export, dosya adı ve SHA-256 ile tanımlanmıştır. Kaynak yükleme konuşma ekinde korunur.
