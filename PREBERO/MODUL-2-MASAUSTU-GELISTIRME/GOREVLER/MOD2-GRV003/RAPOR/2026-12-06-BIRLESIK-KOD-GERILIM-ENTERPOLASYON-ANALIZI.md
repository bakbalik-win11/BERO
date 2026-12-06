# 2026-12-06 — Birleşik V-I ölçüm kodu: gerilim enterpolasyonu ve güç/PF analizi

## Kaynak ve test kapsamı
- İncelenen firmware: `AKIM-KATSAYI-TEST-0.2` üzerine V-I eşleştirme, aktif güç, görünür güç ve PF ekleyen kullanıcı tarafından yüklenmiş birleşik YAML.
- Veri kaynağı: Home Assistant history CSV, 2026-12-06 12:06–12:10 Türkiye saati civarı.
- CSV aralığı: 2026-12-06 09:06:00–09:10:17 UTC.
- Toplam satır: 3702.
- BERO ölçüm kayıtları: 259 Vrms/Irms/W/VA/PF örneği.
- PZEM kayıtları: 42 gerilim, 25 akım, 25 aktif güç, 1 PF.
- Bu rapor yazılım/veri analizi niteliğindedir; fiziksel bağlantı veya kod üzerinde değişiklik yapılmamıştır.

## Temel sonuç
Birleşik kodun gerilim sonucu belirgin biçimde düşük çıkmaktadır. Kayıttaki düşüş, kodun `V_before → I → V_after` sıralamasından sonra akım anındaki gerilimi iki gerilim örneği arasında doğrusal enterpole etmesiyle açıklanmaktadır.

### BERO – PZEM karşılaştırması

| Ölçüm | BERO ortalama | PZEM ortalama | Yorum |
|---|---:|---:|---|
| Gerilim | 192.029 V | 230.229 V | BERO %16.59 düşük |
| Akım | 0.19301 A | 0.19252 A | Fark yaklaşık %0.25 |
| Aktif güç | 6.488 W | 43.940 W | BERO belirgin düşük |
| Görünür güç | 37.054 VA | 44.324 VA* | BERO yaklaşık %16.4 düşük |
| PF | 0.17508 | 0.99 (tek kayıt) | Ciddi uyuşmazlık |

*PZEM görünür güç, PZEM gerilim ve akım ortalamalarının çarpımıdır; PZEM'den ayrı bir VA sensör kaydı olarak alınmamıştır. PZEM ortalama değerlerinden türetilen PF yaklaşık 0.991'dir; doğrudan PF sensöründe yalnızca 0.99 değerli tek kayıt vardır.

### Örnekleme ve enterpolasyonun matematiksel izi

Birleşik kodda eşleştirilmiş örnekleme hızı:
- Ortalama 270.080 örnek/s.
- Ölçüm penceresi yaklaşık 200 ms.
- Pencere başına yaklaşık 54–55 eşleşmiş örnek.
- Eşleşmiş gerilim örnekleri arasındaki yaklaşık süre: 1/270.080 = 3.703 ms.

Kodun akım örneğini iki gerilim ölçümü arasına doğrusal enterpole ettiği ve örneğin yaklaşık orta noktaya düştüğü durumda 50 Hz sinüs için genlik kazancı:

`G = cos(pi * 50 / 270.080) = 0.83558`

CSV'den ölçülen BERO/PZEM gerilim oranı:

`192.029 / 230.229 = 0.83408`

Teorik enterpolasyon kazancı 0.83558, ölçülen oran 0.83408'dir. Aradaki fark yaklaşık 0.18% (bağıl). Bu çok yakın örtüşme, gerilim genlik kaybının ana nedeninin enterpolasyon olduğunu güçlü biçimde doğrulamaktadır.

Bu sonuç sabit bir kalibrasyon katsayısı hatasına işaret etmemektedir. Çünkü 1420.4 ölçek değeri aynı kalırken, önceki bağımsız gerilim okuma kodunun logunda Vrms yaklaşık 229–230 V aralığındaydı. Yeni birleşik kodda örnek akışı farklıdır: bir gerilim dönüşümü, bir akım dönüşümü, ardından yeni gerilim dönüşümü. Böylece gerilim örnekleri aralıklı hale gelmekte ve enterpolasyon 50 Hz genliğini azaltmaktadır.

## Güç ve PF için ayrı sorun

Gerilim enterpolasyonunun 0.8356 kazancı, PZEM aktif gücünü yalnızca gerilim genlik kaybıyla ölçekleseydi beklenen aktif güç yaklaşık:

`43.940 W * 0.83558 = 36.715 W`

olurdu.

CSV'deki BERO aktif güç ortalaması ise 6.488 W'tır. Dolayısıyla aktif güçteki hata, yalnızca gerilim genlik kaybıyla açıklanamamaktadır. BERO görünür güç ortalaması 37.054 VA iken aktif güç 6.488 W ve PF 0.175 ortalamadadır. PZEM referansı yaklaşık 44 W ve PF yaklaşık 0.99 göstermektedir.

Bu nedenle ikinci bir problem daha araştırılmalıdır: V-I örneklerinin gerçek zaman hizalaması, ADS1115 single-shot dönüşümünün gerçek örnekleme anı ile yazılımın `micros()` zaman damgasının ilişkisi ve 270 SPS civarındaki eşleştirilmiş dalga biçiminden ortalama V×I hesabı. Mevcut history CSV'de ham zaman damgalı V ve I dalga şekli bulunmadığından bu ikinci sorunun kesin kök nedeni yalnızca bu dosyayla belirlenemez.

## Önemli ayrım: Vrms yayınlama ile VA hesabı
Birleşik kodda:
- `voltage_raw_rms` enterpole edilmiş gerilim örneklerinden hesaplanır.
- `apparent_power_va = voltage_raw_rms * scale * current_a`.
- Yayınlanan `Vrms` ise `fit_rms * scale` üzerinden gelir.

Her ikisi aynı enterpole edilmiş gerilim dizisinden türediği için yakın olsalar da aynı matematiksel hesap değildir. CSV'de ham RMS ve fit RMS ADC birimleri ortalamaları sırasıyla 0.135166 V ve 0.135194 V'tur; aralarındaki fark küçüktür. Ana gerilim hatası fit/ham RMS seçimi değil, enterpolasyondan önceki örnekleme/enterpolasyon yöntemidir.

## Korunması gereken referans
Önceki çalışan bağımsız gerilim zinciri korunmalıdır:
1. ADS1115 0x49 A0-GND örneklerini doğrudan 200 ms pencerede topla.
2. Her gerilim örneğinin zaman damgasını kaydet.
3. DC ortalamasını çıkararak ham AC RMS hesapla.
4. Gerçek örnek zamanlarıyla 50 Hz least-squares fit uygula.
5. Önceden kalibre edilmiş 1420.4 ölçek katsayısını uygula.

Önceki kodun yaklaşık 545 SPS gerilim örneklemesi ile birleşik kodun yaklaşık 270 SPS eşleştirilmiş örneklemesi aynı değildir. Önceki gerilim örnekleme/fit zincirini korumak, yeni güç/PF algoritmasını geliştirirken Vrms referansını kaybetmemek için önemlidir.

## Önerilen geliştirme sırası
1. Birleşik kodun mevcut sürümünü ve katsayıları değiştirmeden sakla.
2. Önce gerilim kanalını, bağımsız kodla aynı doğrudan örnekleme ve 50 Hz fit akışına döndür; V-I eşleştirme için enterpole edilmiş gerilimi Vrms/VA gerilim referansı olarak kullanma.
3. Ardından gerçek örnek zamanlarını dikkate alan V-I eşleştirmesini ayrı test et. Sabit gecikme/phase correction değerini veriyle doğrulamadan ekleme.
4. Aynı yükte PZEM ve BERO için Vrms, Irms, W, VA ve PF'yi karşılaştır.
5. Başarı ölçütü: gerilim BERO-PZEM farkı tekrar önceki düzeye inmeli; sonra W/PF uyuşmazlığı ayrı ele alınmalı.

## Karar
- **Gerilim hatasının nedeni güçlü biçimde belirlendi:** iki gerilim örneği arasındaki doğrusal enterpolasyon 50 Hz genliğini yaklaşık 0.8356'ya düşürüyor; CSV oranı 0.8341.
- **Akım kanalı yakın:** 0.19301 A BERO, 0.19252 A PZEM ortalaması.
- **Aktif güç/PF henüz başarısız:** 6.488 W ve PF 0.175, PZEM'in yaklaşık 43.94 W ve 0.99 değerleriyle uyuşmuyor.
- **Kod değiştirilmedi ve yeni düzeltme denenmedi.** Bu rapor analiz sonucudur, test edilmiş yeni firmware başarısı değildir.
