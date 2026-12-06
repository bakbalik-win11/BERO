# 2026-12-06 — 3 LED yükü: BERO 0.3 / PZEM çapraz doğrulaması

## Kaynak ve yöntem
- Kaynak Home Assistant history CSV: `history - 2026-12-06T125047.989.csv`
- Kaynak CSV SHA-256: `a4e2ae317e35220dd48fba54ef987d7ee5572bb11d6dac84a2f47b325fe9da65`
- İncelenen firmware: `KOD/AKIM-KATSAYI-TEST-0.3-FAZ-ADAYI/esp32d2.yaml` (kod değiştirilmedi).
- Ham CSV zaman aralığı: 2026-12-06 09:33:00–09:50:47 UTC (12:33:00–12:50:47 Türkiye saati).
- İlk kısımda yük geçişleri var; kararlı 3 LED bölümü 09:34:35–09:50:44 UTC (12:34:35–12:50:44 Türkiye saati) olarak ayrıldı.
- Kararlı bölümde BERO Vrms için 970 adet yaklaşık 1 saniyelik örnek bulunuyor.
- PZEM aktif güçte 106 değişim kaydı var. Karşılaştırma için her PZEM aktif güç kayıt zamanına ±1.5 saniye içindeki en yakın BERO örneği alındı. 106/106 kayıt eşleşti.
- Karşılaştırma CSV'sinde PZEM'in son bilinen V/I/PF durumları sonraki güncellemeye kadar taşındı. Home Assistant history kayıtları değişim odaklı olduğundan bu, gerçek zamanlı eşzamanlı ADC örneklemesi değildir; yaklaşık zaman eşleştirmesidir.

## 106 PZEM aktif güç kaydıyla eşleştirilmiş ortalamalar

| Ölçüm | BERO | PZEM | BERO farkı |
|---|---:|---:|---:|
| Vrms | 228.131 V | 228.175 V | -0.020% |
| Irms | 0.15220 A | 0.15325 A | -0.682% |
| Aktif güç | 26.447 W (P80) | 26.086 W | +1.385% |
| Görünür güç | 34.722 VA | 34.975 VA* | -0.699% |
| PF | 0.76150 (PF80) | 0.74547 | +2.150% |

*PZEM VA ayrı bir sensör akışı olarak kullanılmadı; eşleştirilmiş PZEM ortalama gerilim × ortalama akım çarpımıdır: 34.975 VA. Bu değer üzerinden türetilen PZEM PF 0.7460'tır ve PZEM PF sensör ortalaması 0.7455 ile uyumludur.

## Faz düzeltmesinin etkisi
- BERO faz düzeltmesiz aktif güç `Praw`: ortalama 5.250 W.
- BERO +80° aday aktif güç `P80`: ortalama 26.447 W.
- BERO faz düzeltmesiz `PFraw`: ortalama 0.15163.
- BERO +80° aday `PF80`: ortalama 0.76150.
- PZEM aktif güç ortalaması 26.086 W ve PF ortalaması 0.74547.

Bu 3 LED yükünde +80° aday düzeltmesi, aktif gücü PZEM'e yaklaşık %1.4 farkla yaklaştırdı; PF farkı yaklaşık %2.15 oldu. Böylece 80° düzeltme yalnızca önceki akkor yük ölçümünde değil, farklı güç faktörlü LED yükünde de iyi sonuç verdi. Bu, aday düzeltme için önemli bir çapraz doğrulamadır; ancak tek bir LED yük konfigürasyonu, 80° değerinin bütün LED sürücülerinde veya motor yüklerinde evrensel olduğunu kanıtlamaz.

## Kararlılık ve veri kalitesi notu
- BERO örnekleme hızı kararlı bölgede ortalama 272.9 sample/s (yaklaşık 269.0–274.1).
- BERO 200 ms ölçüm pencereleri boyunca yaklaşık 55 örnek üretti.
- BERO aktif güç standart sapması yaklaşık 1.42 W; PZEM olay kayıtları arasındaki standart sapma yaklaşık 0.23 W. BERO'nun anlık sonuçları PZEM'in raporladığı olay değerlerinden daha fazla oynuyor. Ortalama hata küçük olmakla birlikte daha uzun kayıt ve filtreleme/kararlılık değerlendirmesi sürmeli.
- BERO akım standart sapması yaklaşık 0.0067 A; PZEM durum değerlerinin standart sapması yaklaşık 0.0014 A. PZEM'in daha seyrek ve kuantalı güncellenmesi bu farkta etkili olabilir; tek başına sensör hatası olarak yorumlanmamalı.
- Kararlı aralıkta gözlenen BERO-PZEM gerilim ortalamaları neredeyse aynı. Önceki enterpolasyon kaynaklı yaklaşık %16.6 gerilim kaybı bu ölçümde görülmüyor.

## Karar
1. **0.3 sürümünün 3 LED yükündeki runtime ölçüm sonucu başarılı bir çapraz testtir.** Vrms, Irms, W, VA ve PF ortalamaları PZEM'e yakın.
2. **+80° faz düzeltmesi şimdilik güçlü aday olarak korunmalı.** Akkor yük ve bu LED yükündeki sonuçlar birbirini destekliyor; farklı LED sürücüleri ve motor yükleriyle test gereklidir.
3. BERO'nun örnekten örneğe değişkenliği PZEM'den yüksek. Ortalama uyum iyi olsa da ölçüm penceresi/filtreleme ve kararlılık ayrıca izlenmeli.
4. Firmware değiştirilmedi; K=27.0829, gerilim ölçeği 1420.4 ve +80° adayı korunmuştur.
5. 0.3 kod incelemesinde not edilen PF geçerlilik mantığı ve PF sınır kontrolü tutarsızlığı henüz düzeltilmedi. Bu CSV'de PF80 yaklaşık 0.76 olduğu için söz konusu sınır çelişkisi tetiklenmemiştir.

## Arşiv
- Eşleştirilmiş 106 PZEM aktif güç olayını ve en yakın BERO örneklerini içeren veri: `RAPOR/KAYIT/2026-12-06-3LED-PZEM-EVENT-ESLESTIRILMIS-VERI.csv`
- Bu rapor ham 1.32 MB Home Assistant export'un tamamı değildir; kararlı bölümün PZEM olaylarına eşleştirilmiş 106 satırlık analiz veri setini saklar.
