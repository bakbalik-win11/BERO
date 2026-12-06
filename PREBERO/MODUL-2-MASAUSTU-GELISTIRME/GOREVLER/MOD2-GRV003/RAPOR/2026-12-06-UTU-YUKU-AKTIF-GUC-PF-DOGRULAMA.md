# 2026-12-06 — Ütü yükü: BERO 0.3 / PZEM aktif güç ve PF doğrulaması

## Kaynak ve sürüm
- Kaynak Home Assistant export: `history - 2026-12-06T130447.306.csv`
- Arşivlenmiş ham kaynak: `RAPOR/KAYIT/2026-12-06-UTU-YUKU-HOME-ASSISTANT-HISTORY.csv`
- Analiz edilen firmware: `KOD/AKTIF-GUC-PF-TEST-0.3-CALISAN/esp32d2.yaml`
- Firmware üzerinde değişiklik yapılmadı. K=27.0829 A/V, RN gerilim ölçeği 1420.4 ve +80° faz düzeltme adayı korunmuştur.
- Ham CSV SHA-256 (orijinal yüklenen dosya): `c5d2376f7fdfbb443723774008839d8c2328c7dd75be829779b44ce255fcebea`
- Kaynak CSV aralığı: 2026-12-06 10:03:00–10:04:46 UTC (13:03:00–13:04:46 Türkiye saati).
- Ham export: 1706 kayıt; 108 BERO ölçüm örneği / sensör serisi.

## Kararlı ütü ısıtma aralığı
- Türkiye saati: **13:03:55–13:04:37**.
- Süre: 43 saniye.
- Kararlı bölümde 43 adet yaklaşık 1 saniyelik BERO ölçüm kaydı kullanıldı.
- PZEM aktif güç başlangıç değeri 13:03:54.985 civarında 2332.2 W; kararlı dönem içinde sonraki 8 güç güncellemesiyle toplam 9 PZEM aktif güç seviyesi karşılaştırıldı.
- PZEM gerilim/akım history değerleri değiştikçe güncellenir; her saniyelik aralıkta son bilinen değer taşınarak ortalama hesaplandı. Bu, zaman aralığına dayalı history karşılaştırmasıdır; ADC düzeyinde eşzamanlı örnek yakalama değildir.
- PZEM PF için kararlı aralığa girerken tek bir `1.00` değeri kaydedilmiştir; bu nedenle PZEM PF ortalaması, tekrarlı 43 saniyelik bağımsız PF ölçümleri olarak yorumlanmamalıdır.

## BERO / PZEM ortalama karşılaştırması

| Ölçüm | BERO | PZEM | BERO farkı |
|---|---:|---:|---:|
| Vrms | 221.331 V | 221.028 V | +0.137% |
| Irms | 10.4063 A | 10.3840 A | +0.215% |
| Aktif güç | 2290.240 W (P80) | 2294.491 W | -0.185% |
| Görünür güç | 2303.224 VA | 2295.129 VA* | +0.353% |
| PF | 0.99424 (PF80) | 1.00 (tek history kaydı) | -0.00576 |

*PZEM VA ayrı bir sensör değeri değildir; zaman kovalarında taşınan PZEM gerilim ve akım değerlerinin çarpımının ortalamasıdır. PZEM aktif güç ortalaması 2294.491 W; türetilen VA 2295.129 VA'dır.

## Faz düzeltmesinin etkisi
- BERO faz düzeltmesiz aktif güç `Praw`: 649.368 W ortalama.
- BERO faz düzeltmesiz güç faktörü `PFraw`: 0.28193 ortalama.
- BERO +80° aktif güç `P80`: 2290.240 W ortalama.
- BERO +80° güç faktörü `PF80`: 0.99424 ortalama.

Büyük fark, SCT akım sinyalinin gerilim referansına göre faz düzeltmesi olmadan aktif gücü doğru temsil etmediğini gösterir. +80° adayı ütü yükünde PZEM aktif gücünü yaklaşık %0.19 farkla yakalamıştır.

Aynı sinüzoidal faz modelinde `P(θ)=A cos(θ)+B sin(θ)` kabul edilirse, kararlı aralık ortalamalarındaki `Praw` ve `P80` kullanılarak PZEM aktif gücünü karşılayan matematiksel ara açı yaklaşık **78.96°** hesaplanır. Bu, +80° değerinin bu ütü çalışma noktasında doğruya çok yakın olduğunu destekler. Bu açı yeni firmware ölçümü değil, mevcut iki ölçüm noktasından yapılan model hesabıdır.

## Kararlılık / örnekleme
| Parametre | Ortalama | Minimum | Maksimum |
|---|---:|---:|---:|
| BERO Vrms | 221.331 V | 220.493 V | 222.806 V |
| BERO Irms | 10.406 A | 10.236 A | 10.601 A |
| BERO P80 | 2290.24 W | 2256.48 W | 2332.31 W |
| PZEM P | 2294.49 W | 2263.50 W | 2332.20 W |
| BERO sample rate | 273.21 sample/s | 271.51 | 273.73 |
| Gerilim fit hata RMS | 0.004804 V ortalama | 0.00257 V | 0.00734 V |

BERO P80'nin 43 saniyelik standart sapması yaklaşık 20.83 W; PZEM'in taşınan aktif güç değerlerinin standart sapması yaklaşık 22.86 W'tır. Bu pencere içinde her iki sistem de ısıtma gücündeki benzer değişimi izlemiştir. BERO'nun gerilim ve akım ortalamaları da PZEM'e %0.3'ten daha yakın düzeydedir.

## Geçiş anları ve veri sınırı
- Başlangıçta PZEM kısa süreli 1273.6 W / 6.092 A / PF 0.93 durumu kaydetmiş, yaklaşık beş saniye sonra 2332.2 W / 10.565 A / PF 1.00 durumuna geçmiştir. BERO'nun yüksek güç ölçümleri geçiş civarında başlamıştır. Bu nedenle ilk geçiş okumaları kararlı ortalamaya dahil edilmemiştir.
- 13:04:38 civarında BERO akımı yaklaşık 0.022 A seviyesine düşmüş, 13:04:39 civarında PZEM de 0.022 A / 0 W göstermiştir. Kapanış çevrimi kararlı ısıtma aralığına dahil edilmemiştir.
- CSV tek bir kısa ütü ısıtma çevrimini kapsar. Termostatın uzun süreli döngüsü, soğuk/sıcak eleman davranışı ve farklı ütü güç kademeleri ayrıca incelenmelidir.

## Karar
1. **Ütü testinin kararlı bölümü başarılıdır.** BERO 0.3 +80° sonucu, yaklaşık 2.29 kW çalışma noktasında PZEM aktif güç ortalamasından yalnızca %0.19 farklıdır.
2. Bu sonuç, +80° düzeltme adayını akkor ampul, 3 LED testi ve şimdi ütü gibi rezistif yüksek güçlü yükte destekler.
3. Önceki fan testinde 1. ve 2. hız kademelerinde +80° güç sonucu yaklaşık %4.6 yüksek çıkmıştı; 3. hızda uyum daha iyiydi. Dolayısıyla +80° değerinin her yükte evrensel olarak doğru olduğu henüz kanıtlanmış değildir. Fan ve ütü arasındaki fark, faz davranışının yük/sensör dalga şekli ve örnekleme koşullarıyla değişebileceğini gösteren bir açık araştırma konusudur.
4. Akım katsayısı K=27.0829 ve RN gerilim ölçeği 1420.4 değiştirilmemelidir; bu veri seti bu iki katsayıda düzeltme gerektiren bir sapma göstermemektedir.
5. Firmware değiştirilmedi. Bu test çalışan 0.3 snapshot'ının ek bir doğrulama kaydıdır; yeni sürüm veya genel kalibrasyon onayı değildir.

## Arşiv
- Ham Home Assistant export: `RAPOR/KAYIT/2026-12-06-UTU-YUKU-HOME-ASSISTANT-HISTORY.csv`
- Kararlı aralık özet verisi: `RAPOR/KAYIT/2026-12-06-UTU-YUKU-KARARLI-OLCUM-OZETI.csv`
