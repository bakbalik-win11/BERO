# 2026-12-06 — Fan 1/2/3, ütüden türetilen +78.96° faz adayı ile çapraz test

## Kaynaklar ve firmware
- Kaynak Home Assistant history export: `history - 2026-12-06T132236.024.csv`
- Ham CSV SHA-256: `2881005951dfb10e49f3e3b26d28217642c7eefd10ff8d963aabcd70a1762cdb`
- Ham CSV arşivi: `RAPOR/KAYIT/2026-12-06-FAN-1-2-3-FAZ78-96-HISTORY.csv`
- Testte kullanılan YAML: `KOD/AKTIF-GUC-PF-TEST-0.3-FAZ78-96-ADAYI/esp32d2.yaml`
- YAML sürüm başlığı: `AKIM-KATSAYI-TEST-0.3-FAZ78-96-ADAYI`; 637 satır.
- Faz düzeltme sabiti: 78.96°. Home Assistant history'de faz düzeltme sensörü bu değeri gösteriyor.
- 78.96° değeri önceki ütü testindeki verilerden türetilmişti. Bu rapor, ütüden türetilen açının üç fan hızında çapraz testidir.
- K=27.0829 A/V ve RN ölçeği 1420.4 korunmuştur. Bu testte firmware katsayıları değiştirilmeyecektir.

## Kararlı fan bölümleri
| Kademe | Türkiye saati | BERO saniyelik örnek |
|---|---|---:|
| Fan 1 | 13:17:50–13:19:24 | 95 |
| Fan 2 | 13:19:35–13:20:44 | 70 |
| Fan 3 | 13:20:55–13:22:30 | 96 |

Hız değişim anları kararlı dönem ortalamalarına alınmadı. BERO history ölçümleri yaklaşık 1 saniyede bir; PZEM değişim kayıtları çoğunlukla yaklaşık 5 saniyede bir geldi. Seriler bir saniyelik zaman çizgisinde son bilinen değer ileri taşınarak karşılaştırıldı. Bu, history zaman eşleştirmesidir; iki cihazın ADC düzeyinde aynı anda örneklemesi değildir.

## 78.96° ile ölçülen ortalama sonuçlar

| Ölçüm | Fan 1 BERO | Fan 1 PZEM | Fan 2 BERO | Fan 2 PZEM | Fan 3 BERO | Fan 3 PZEM |
|---|---:|---:|---:|---:|---:|---:|
| Vrms | 229.060 V | 229.311 V | 229.343 V | 229.204 V | 229.273 V | 229.467 V |
| Irms | 0.10436 A | 0.10595 A | 0.11968 A | 0.11971 A | 0.16086 A | 0.16094 A |
| Aktif güç | 21.758 W | 21.116 W | 25.692 W | 24.566 W | 36.790 W | 36.674 W |
| Görünür güç | 23.904 VA | 24.295 VA* | 27.447 VA | 27.439 VA* | 36.882 VA | 36.930 VA* |
| PF | 0.9101 | 0.8695 | 0.9360 | 0.8943 | 0.9973 | 0.9916 |

*PZEM VA, PZEM gerilim ve akım ortalamalarının çarpımından türetilmiştir; ayrı bir PZEM VA sensör ölçümü değildir. PZEM PF değerleri de history kaydı değiştikçe ileri taşınmış değerlerin ortalamasıdır.

### BERO-PZEM farkları
- Vrms: Fan 1 -0.109%, Fan 2 +0.060%, Fan 3 -0.084%.
- Irms: Fan 1 -1.502%, Fan 2 -0.031%, Fan 3 -0.046%.
- Aktif güç (78.96°): Fan 1 +3.040%, Fan 2 +4.584%, Fan 3 +0.317%.
- PF: Fan 1 +0.0406, Fan 2 +0.0418, Fan 3 +0.0058 mutlak fark.

Gerilim çok yakın; akım da Fan 2 ve 3'te çok yakın, Fan 1'de yaklaşık %1.5 düşük. Buna rağmen aktif güç Fan 1 ve 2'de yüksek hesaplanıyor. Dolayısıyla bu iki kademe için ana kalan fark faz/güç hesabındadır; gerilim ölçeği kaynaklı bir sapma görünmüyor.

## 78.96° ile aynı veri üzerinden 80° karşılaştırması
Firmware'de bu test boyunca 78.96° kullanıldı. Aynı ham `Praw` ve ölçülmüş `P78.96` değerlerinden sinüzoidal model kullanılarak 80° sonucu geriye hesaplandı. Bu 80° değeri cihazdan aynı anda alınmış ayrı bir ölçüm değil, model karşılaştırmasıdır.

Model:
`P(θ) = Praw × cos(θ) + Q × sin(θ)`

`Q`, her hız kademesinde `Praw` ve `P78.96` ölçümlerinden çıkarıldı.

| Kademe | PZEM | P78.96 gerçek | P80 model | P74.116 model |
|---|---:|---:|---:|---:|
| Fan 1 | 21.116 W | 21.758 W (+3.04%) | 21.918 W (+3.80%) | 20.916 W (-0.95%) |
| Fan 2 | 24.566 W | 25.692 W (+4.58%) | 25.853 W (+5.24%) | 24.829 W (+1.07%) |
| Fan 3 | 36.674 W | 36.790 W (+0.32%) | 36.786 W (+0.31%) | 36.650 W (-0.07%) |

Bu aynı kayıt içi model karşılaştırmasına göre 78.96°, 80°'den Fan 1 ve Fan 2'de daha iyi; Fan 3'te iki açı neredeyse aynı sonucu verir. Fakat 78.96° ile bile Fan 1/2 aktif güç farkı sırasıyla %3.04 ve %4.58 seviyesinde kalır.

## Üç kademe için ortak ara açı
Üç kararlı kademe ortalamasında, PZEM aktif güç değerlerine göre göreli hata karelerinin toplamı en aza indirildiğinde ortak model açısı **74.116°** bulunmuştur.

Bu açıdaki model güçleri:
- Fan 1: 20.916 W; PZEM 21.116 W; fark -0.95%.
- Fan 2: 24.829 W; PZEM 24.566 W; fark +1.07%.
- Fan 3: 36.650 W; PZEM 36.674 W; fark -0.07%.

74.116° cihazda denenmiş değildir. Yalnızca bu kaydın üç kademe ortalamasına uydurulmuş model sonucudur. Önceki +80° fan veri setinde de yaklaşık 74° civarında ortak aday çıkmış olması bu yönü tekrar düşündürür; fakat yeni açı ayrı firmware ile gerçek ölçümde denenmeden kalibrasyon yapılmamalıdır.

## Örnekleme ve kalite
- Efektif örnekleme hızı: Fan 1 273.02, Fan 2 273.06, Fan 3 273.22 sample/s ortalama.
- 200 ms pencere başına yaklaşık 55 örnek.
- Ortalama gerilim fit hata RMS'i yaklaşık 0.0057–0.0060 V.
- Akım/gerilim serileri kararlı kademe aralıklarında düzenli örneklenmiştir. History kaydı ve PZEM'in daha seyrek güncellemesi nedeniyle dinamik geçişler bu tabloya dahil edilmemiştir.

## Karar
1. Ütüden türetilen 78.96° faz adayı fanın üç hızında da pozitif ve PZEM'e yakın aktif güç üretti.
2. 78.96° ile Fan 3 çok iyi; Fan 1 ve 2'de aktif güç hâlâ sırasıyla +%3.04 ve +%4.58 yüksek.
3. Aynı kayıttan geriye hesaplanan 80° sonucu, 78.96°'den Fan 1/2'de daha kötü; Fan 3'te hemen hemen aynı.
4. Bu üç fan ortalamasına göre modelde 74.116° daha iyi ortak sonuç veriyor. Bu bir model adayıdır, ölçülmüş firmware doğrulaması değildir.
5. **78.96° henüz genel faz katsayısı olarak onaylanmamalı; +80° çalışan referans da değiştirilmemeli.** 78.96° kodu ayrı aday sürüm olarak arşivlenmiştir.
6. K=27.0829 ve RN ölçeği 1420.4 korunmalıdır; fan testi bu iki katsayıyı değiştirmek için kanıt oluşturmamaktadır.
7. Bir sonraki gerçek testte yaklaşık 74° ayrı aday olarak denenebilir; ancak önceki +80° ve ütüden türetilen 78.96° sürümleri de korunmalıdır.

## Arşiv
- Test YAML: `KOD/AKTIF-GUC-PF-TEST-0.3-FAZ78-96-ADAYI/esp32d2.yaml`
- Ham Home Assistant history: `RAPOR/KAYIT/2026-12-06-FAN-1-2-3-FAZ78-96-HISTORY.csv`
- Özet veri: `RAPOR/KAYIT/2026-12-06-FAN-1-2-3-FAZ78-96-OZET.csv`
