# 2026-12-05 — 42,8 W ve 100 W akkor yükü birleşik katsayı ön analizi

## Amaç
42,8 W ve yaklaşık 100 W akkor yük deneylerindeki BERO/PZEM eşleşmelerini bir araya getirerek akım ve aktif güç düzeltme katsayısı çıkarmak; tek katsayının iki yük noktasında tutarlı olup olmadığını değerlendirmek.

## Veri kaynakları ve sınırlar
- 100 W deney kaynağı: Home Assistant dışa aktarımı, `history - 2026-12-05T203405.088.csv`; UTC 17:30:00–17:34:04 (Türkiye saati 20:30:00–20:34:04).
- 42,8 W deney kaynağı: aynı gün önceki CSV analizinde kaydedilmiş özet: PZEM akım 0,187 A, BERO akım 0,19571 A; PZEM aktif güç 42,80 W, BERO aktif güç 44,6577 W.
- PZEM karşılaştırma cihazıdır; mutlak laboratuvar standardı değildir.
- 100 W CSV'de BERO tarafında 226 ölçüm; PZEM aktif güçte 41, akımda 14 kayıt vardır. Akım eşleştirmesi en yakın zaman damgası ve ±2 s toleransla yapılmıştır (12 eşleşme). Güç eşleştirmesinde aynı yöntemle 38 eşleşme elde edilmiştir.
- 100 W deneyindeki nominal ampul etiketi, anlık aktif güç değildir. PZEM aktif güç ortalaması yaklaşık 108,02 W'tır.
- 42,8 W verisinin ham CSV'si bu hesapta yeniden açılmadı; önceki analizdeki özet değerler kullanıldı.

## 100 W deneyinin ham özet istatistikleri
| Alan | BERO ortalama | BERO medyan | PZEM ortalama | PZEM medyan |
|---|---:|---:|---:|---:|
| Akım (A) | 0,477446 | 0,476630 | 0,472500 | 0,472500* |
| Aktif güç (W) | 108,481474 | 108,065392 | 108,024390 | 108,100000 |

`* ` PZEM akım için 14 kayıt.

BERO akım standart sapması 0,003424 A; filtreli akım standart sapması 0,002528 A. BERO aktif güç standart sapması 1,564 W; filtreli güç standart sapması 1,241 W.

## 100 W katsayıları
Akım için eşleştirilmiş 12 PZEM/BERO zaman noktasında:
- Ortalama oran: 0,987223
- Medyan oran: **0,989711**
- Oran standart sapması: 0,008823

Tüm serilerin ortalamaları oranı:
- 0,472500 / 0,477446 = **0,989640**

Aktif güç için eşleştirilmiş 38 zaman noktasında:
- Ortalama oran: 0,995523
- Medyan oran: **1,001276**
- Oran standart sapması: 0,015946

Tüm serilerin ortalamaları oranı:
- 108,024390 / 108,481474 = **0,995787**

## İki yük noktasının birleştirilmesi
| Yük noktası | PZEM akım (A) | BERO akım (A) | Akım katsayısı |
|---|---:|---:|---:|
| 42,8 W | 0,187000 | 0,195710 | 0,955495 |
| ~108 W | 0,472500 | 0,477446 | 0,989640 |

| Yük noktası | PZEM güç (W) | BERO güç (W) | Güç oranı |
|---|---:|---:|---:|
| 42,8 W | 42,8000 | 44,6577 | 0,958401 |
| ~108 W | 108,0244 | 108,4815 | 0,995787 |

İki nokta için orijinden geçen en küçük kareler katsayısı:
- Akım: **0,984729**
- Aktif güç: **0,989934**

İki nokta üzerinden serbest doğrusal uyum (referans = eğim × BERO + sabit):
- Akım: referans ≈ 1,01336 × BERO − 0,011325 A
- Güç: referans ≈ 1,02106 × BERO − 2,798 W

Bu iki noktalı doğrusal uyum yalnızca tanısal gösterimdir; kalibrasyon modeli olarak kabul edilmemelidir.

## Teknik yorum ve karar
1. 100 W noktasında akım düzeltmesi yaklaşık 0,9896; 42,8 W noktasında 0,9555 çıkıyor. Aradaki fark yaklaşık 3,41 yüzde puanıdır. Tek bir çarpan iki yükte aynı hatayı vermiyor.
2. İki yük noktasından hesaplanan birleşik orijinden geçen akım katsayısı 0,984729'dur. Bu yalnızca geçici ortak katsayı adayıdır; düşük akım sapmasını bütünüyle çözmez ve ana firmware'e aktarılmamalıdır.
3. Güç oranları da 0,9584 ve 0,9958 olarak ayrışıyor. Güç için bağımsız düzeltme katsayısı uygulanmamalıdır; önce akım zinciri ve PF/faz hesabı doğrulanmalıdır.
4. 100 W yükte BERO/PZEM aktif güç farkı ortalama değerlerle yaklaşık +0,42%; akım farkı yaklaşık +1,05%'tir. Bu tek yükte iyi uyumdur, genel doğruluk kanıtı değildir.
5. 42,8 W ve 100 W noktaları arasında akım hatasının yükle değişmesi; düşük akım doğrusal olmama, SCT/analog ön uç davranışı, bias/offset veya örnekleme-hesaplama etkilerinin araştırılmasını gerektirir.
6. **Karar:** Ana V1.6 K(x), aktif güç ve PF formülü değiştirilmedi. 0,984729 yalnızca deneysel birleşik akım katsayısı adayı olarak kaydedildi. Yeni katsayı için en az 4–5 yük noktası, her noktada kararlı 2–3 dakikalık eşzamanlı kayıt ve düşük/orta/yüksek akım tekrarı gereklidir.

## Sonraki deney
Aynı bağlantı, aynı yazılım ve aynı ölçüm penceresiyle yaklaşık 20 W, 40 W, 60 W, 100 W ve mümkünse 200 W yük basamakları alınmalı. Her basamakta BERO ham akım, kalibreli akım, filtreli akım, PZEM akım, BERO/PZEM aktif güç, PF, SCT ham RMS gerilimi, örnekleme hızı ve hata sayaçları birlikte saklanmalı. Her yük noktasında zaman damgası eşleştirmesi yapılmalı. Katsayı; tüm noktalar üzerinde regresyon ve nokta bazlı hata karşılaştırmasıyla seçilmeli, tek nokta oranı ana koda taşınmamalıdır.
