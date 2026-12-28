# MOD2-GRV006 — Aynı ESP32 + ADS1115 üzerinde SCT013 portföyü ham RMS karşılaştırması

- **Tarih:** 2026-12-28
- **Durum:** İlk karşılaştırma tamamlandı; sensör kullanım mimarisi karara bağlandı. Uzun dönem doğruluk/kalibrasyon karakterizasyonu açık.
- **Platform:** Aynı ESP32D2 + aynı ADS1115 + aynı BERO ham RMS ölçüm zinciri. Sensörler sırayla aynı ölçüm zincirine bağlandı; eşzamanlı dört sensör ölçümü yapılmadı.
- **Referans:** PZEM akımı ve gücü; karşılaştırma büyüklüğü BERO SCT013 ham RMS gerilimi. Amper kalibrasyon katsayısı kullanılmadı.

## 1. Deney amacı ve kapsamı

Aynı ADC/ESP32/yazılım zincirini sabit tutup farklı nominal akım aralığındaki SCT013 gerilim çıkışlı sensörlerin düşük yükte ürettiği ham RMS gerilimleri karşılaştırmak. Böylece sensör farkını ölçüm zinciri farkından mümkün olduğunca ayırmak.

- Sabit düşük yük: 10 W akkor ampul.
- Referans: PZEM yaklaşık 0,045–0,046 A.
- Her sensör aynı ESP32 ve ADS1115 zincirinde sırayla okundu.
- Karşılaştırmada **BERO SCT013 Ham RMS Gerilimi** kullanıldı; amper katsayısı uygulanmadı.
- Yüksüz ölçümler ayrıca taban/gürültü davranışını görmek için kaydedildi.

## 2. Sensör burden bilgileri

| Sensör | Kullanıcı tarafından bildirilen/okunan direnç düzeni | Eşdeğer |
|---|---:|---:|
| 5A/1V | 390 Ω (önceki hesap/tahmin; fiziksel direnç teyidi bu raporda yok) | 390 Ω varsayımı |
| 15A/1V | 120 Ω (önceki hesap/tahmin; fiziksel direnç teyidi bu raporda yok) | 120 Ω varsayımı |
| 30A/1V | Tek 82 Ω direnç (kullanıcının fiziksel incelemesi) | 82 Ω |
| 100A/1V | 22 Ω ve 2200 Ω paralel (kullanıcının fiziksel incelemesi) | 21,78 Ω |

100A hesabı:

`R = (22 × 2200) / (22 + 2200) = 21,78 Ω`

30A için tek 82 Ω direnç vardır; 2200 Ω paralel direnç bu modele ait değildir.

**Sınır:** Burden dirençleri sensörün çıkış oranını etkiler ve gözlenen farkları yorumlamaya yardımcı olur. Ancak sarım oranı, üretim toleransı ve devre bağlantısı bilinmeden direnç değerlerinden tek başına tam aktarım oranı kanıtlanamaz. 5A/15A için 390 Ω/120 Ω eşlemesi kesin fiziksel tespit değil, önceki matematiksel tahmindir.

## 3. 10 W düşük yükte ham RMS karşılaştırması

PZEM akımı yaklaşık 0,045–0,046 A iken kaydedilen karşılaştırma:

| Sensör | Nominal oran | Nominal teorik RMS (0,045 A) | BERO ham RMS | Yüksüz ham RMS |
|---|---:|---:|---:|---:|
| 5A/1V | 5 A / 1 V | 9,00 mV | 8,127 mV | 1,939 mV |
| 15A/1V | 15 A / 1 V | 3,00 mV | 2,476 mV | 0,769 mV |
| 30A/1V | 30 A / 1 V | 1,50 mV | 1,573 mV | 0,450 mV |
| 100A/1V | 100 A / 1 V | 0,450 mV | 0,580 mV (ilk seri medyanı) | yazılım 0,000 mV gösterdi |

Teorik sütun nominal 1 V çıkış oranından hesaplanmıştır: `Vout = Iprimary / Inominal`. Ölçülen değerler kalibrasyon katsayısıyla düzeltilmemiş ham RMS değerleridir.

100A sensörün yüksüz değeri için sıfır gösterimi, gerçek analog gürültünün fiziksel olarak sıfır olduğunu kanıtlamaz; yazılım çözünürlüğü/eşik/yuvarlama etkisi dışlanmış değildir.

## 4. 100A/1V sensörün 10 W tekrarları ve daha yüksek akım noktaları

Gerçek Home Assistant CSV kayıtlarından alınan özet:

| PZEM akımı | PZEM gücü | Ham RMS örnek sayısı | Ham RMS ortalama | Medyan | Std. sapma |
|---:|---:|---:|---:|---:|---:|
| 0,045 A | yaklaşık 10,0–10,1 W | 163 | 0,5782 mV | 0,5800 mV | 0,0425 mV |
| 0,1195 A | yaklaşık 27,3 W | 56 | 1,1599 mV | 1,1630 mV | 0,0495 mV |
| 0,4725 A | yaklaşık 108,2 W | 51 | 4,5190 mV | 4,5168 mV | 0,0430 mV |

100A/1V nominal oranına göre beklenen değerler sırasıyla yaklaşık 0,450 mV, 1,195 mV ve 4,725 mV'dur. Ortalama ölçüm sapmaları yaklaşık +%28,5, -%2,9 ve -%4,4'tür. İlk nokta sinyalin çok küçük olduğu bölgededir; iki ayrı 10 W kaydında medyanın 0,580 mV olması tekrarlanabilirlik lehine kanıttır. 0,12 A ve 0,472 A noktaları nominal oranla daha yakın uyuşur.

CSV dosyaları:
- `history - 2026-12-28T230347.351.csv` — 0,045 A tekrar testi.
- `history - 2026-12-28T225855.657.csv` — yaklaşık 0,120 A.
- `history - 2026-12-28T225550.994.csv` — yaklaşık 0,472 A.
- Önceki 10 W serisi: `history - 2026-12-28T224149.062.csv`.

## 5. Teknik sonuç

1. Aynı ESP32 + aynı ADS1115 + aynı yazılım zinciriyle sensörlerin ham RMS çıkışları karşılaştırıldı. Bu, farklı ADC/ESP zincirlerinin karşılaştırmaya karışmasını önledi.
2. 30A/1V sensör 0,045 A civarında yaklaşık 1,573 mV üreterek nominal 1,50 mV beklentiye yakın sonuç verdi.
3. 100A/1V sensör yalnız yüksek akım için uygun değildir. 0,045 A'da iki ayrı 10 W testinde yaklaşık 0,58 mV, 0,12 A'da yaklaşık 1,16 mV ve 0,472 A'da yaklaşık 4,52 mV ölçüldü. Bu yük aralığında ölçülebilir ve tekrarlanabilir sinyal üretti.
4. 5A ve 15A sensörlerin düşük akım çıkışları nominal beklenti mertebesindedir. 5A sensörün yüksek akım headroom'u daha sınırlıdır; 15A ev hatları için daha dengeli ana seçim olarak değerlendirildi.
5. Direnç değerleri ve nominal oranlar, ham RMS sonuçlarının genel mertebesini açıklıyor. Bu, sensörlerin tüm çalışma aralığında kalibrasyon doğruluğunun kanıtlandığı anlamına gelmez.

## 6. BERO sensör kullanım kararı

| Uygulama | Seçilen sensör |
|---|---|
| Ana pano / ana besleme | **100A/1V** |
| Mutfak fırını ve yüksek güçlü özel hatlar | **30A/1V** |
| Diğer standart ev hatları | **15A/1V** |
| Özel masaüstü / düşük akım hassas deneyleri | **Mevcut 3 adet 5A/1V** |

5A sensörler eldeki üç adet olarak korunacak; standart ev hatlarında 15A/1V tercih edilecek. 5A sensörün belirli bir özel kullanımda avantaj sağlamaması halinde ilgili noktada 15A/1V ile değiştirilmesi değerlendirilecek.

Sensör nominal akım aralığı, devre/hat koruma elemanının veya hattın izin verilen akımını belirlemez. Seçim, gerçek maksimum akım ve güvenli montaj koşullarıyla birlikte yapılmalıdır.

## 7. Sınırlamalar ve sonraki doğrulama

- Bu deney ham RMS genlik karşılaştırmasıdır; faz hatası, harmonik etkisi, gerçek güç doğruluğu ve tüm yük aralığında lineerlik testi değildir.
- 10 W seviyesinde 100A sensörün sinyali küçük olduğundan yüksüz taban, gürültü ve tekrar saçılımı ayrıca önemlidir.
- 5A/15A burden eşlemesi fiziksel ölçümle henüz teyit edilmedi.
- 30A ve 100A direnç düzenleri kullanıcı tarafından sensör üzerinde okunarak bildirildi; bu raporda laboratuvar tipi dört telli direnç ölçümü yapılmadı.
- Bu deneyde yeni YAML/firmware değişikliği yapılmadı; çalışan referans kod değiştirilmedi.
- Kaynak CSV'ler kullanıcı tarafından sağlanan Home Assistant history dışa aktarımlarıdır. Gerçek ESPHome seri logu veya ham ADC count kaydı bu deney paketinde bulunmamaktadır.

**Karar:** İlk sensör portföyü seçimi yapıldı. MOD2-GRV006, ek yük noktaları/kalibrasyon ve güvenlik doğrulamaları için açık kalır; bu rapor tüm sensör karakterizasyonunun tamamlandığı anlamına gelmez.
