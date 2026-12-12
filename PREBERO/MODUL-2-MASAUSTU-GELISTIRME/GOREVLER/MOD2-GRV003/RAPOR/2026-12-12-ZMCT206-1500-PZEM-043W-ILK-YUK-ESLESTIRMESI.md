# ZMCT206-1500 — PZEM ile ilk yük noktası eşleştirmesi

- **Tarih:** 2026-12-12
- **Kaynak:** Kullanıcının Home Assistant history CSV dışa aktarımı: `history - 2026-12-12T221650.728.csv`
- **Aralık:** 2026-12-12 19:15:00–19:16:50 UTC (Türkiye saati 22:15:00–22:16:50, UTC+3)
- **Deney:** ZMCT206-1500 + 73,80 Ω ölçülmüş burden direnci + ESP32-C3/ADS1115 ham RMS; PZEM ile aynı zaman aralığında ilk yük gözlemi.
- **Firmware:** ESPHome 2026.11.3; ADS1115 0x48; A0-A1 diferansiyel; yapılandırma 860 SPS single-shot.
- **Önceki rapor:** [75 Ω burden sonrası ilk runtime](2026-12-12-ZMCT206-1500-ILK-RUNTIME-75R-BURDEN.md).

## CSV veri özeti

| Sinyal | Gözlenen değer |
|---|---:|
| PZEM gerilim | 229,2–231,0 V (16 kayıt) |
| PZEM güç | 43,4–43,8 W (15 kayıt) |
| PZEM akım | 0,189–0,190 A (3 kayıt) |
| PZEM frekans | 49,9–50,0 Hz (9 kayıt) |
| ZMCT206-1500 ham RMS | 9,3516–9,5583 mV (99 sayısal kayıt) |
| ZMCT ham RMS ortalaması | 9,4520 mV |
| ZMCT ham RMS standart sapması | 0,0495 mV |
| ZMCT efektif örnekleme | 352,9–366,8 sample/s (99 kayıt; ortalama 362,8) |
| Ölçüm penceresi | 200,0–202,7 ms (99 kayıt; ortalama 201,3 ms) |
| Örnek sayısı | 71–74 (54 sayısal kayıt; ortalama 73,0) |
| I²C hata / timeout / valid | CSV'de sayısal başlangıç durumları 0 / 0 / 1 |

## Zaman eşleştirilmiş ilk K gözlemleri

PZEM akım kayıtları seyrek olduğundan yalnız iki akım noktası, ZMCT RMS ile ±2 saniye tolerans içinde eşleştirilebildi. En yakın RMS değeri kullanıldı:

| UTC zaman | PZEM akım | ZMCT ham RMS | Noktasal K |
|---|---:|---:|---:|
| 19:15:49.046 | 0,189 A | 9,40 mV | 20,107 A/V |
| 19:15:54.060 | 0,190 A | 9,38 mV | 20,256 A/V |

İki eşleşmiş noktanın basit ortalaması yaklaşık **20,18 A/V**. İki noktadan orijinden geçen en küçük kareler katsayısı da yaklaşık 20,18 A/V düzeyindedir.

İlk akım kaydı 19:15:00'da mevcut olmakla birlikte o anda ZMCT ham RMS sayısal kaydı henüz oluşmadığı için eşleştirmeye alınmadı.

## Yorum

1. Bu CSV aralığında PZEM gücü 43,4–43,8 W bandında, gerilimi 229,2–231,0 V bandında; PZEM akımı kaydedilen üç güncellemede 0,189–0,190 A'dır.
2. ZMCT ham RMS 99 sayısal güncellemede yaklaşık 9,452 mV ortalamayla dar bir aralıkta kalmıştır. Bu, bu veri aralığında ham RMS sinyalinin kararlı göründüğünü gösterir.
3. İki zaman eşleşmiş akım noktası yaklaşık 20,18 A/V katsayı adayı verir. Bu değer **geçici tek-yük-noktası gözlemidir; FINAL kalibrasyon değildir.**
4. CSV, yükün fiziksel tanımını içermiyor. Bu nedenle yükü akkor ampul olarak adlandırmak veya yük türü hakkında kesin hüküm vermek mümkün değildir.
5. CSV'de sıfır-yük bölümü bulunmuyor. Bu nedenle 9,45 mV'nin sensör sinyali, ortam/ADC gürültüsü ve offset kaynakları açısından sıfır-yük taban çizgisine göre ayrıştırılması henüz yapılamaz.
6. PZEM akımı yalnız üç kez güncellenmiş, iki nokta RMS ile eşleştirilmiştir. Daha sağlam kalibrasyon için daha fazla zaman eşleşmiş akım ve RMS kaydı gerekir.
7. 860 SPS yapılandırmasına rağmen efektif hız ortalama 362,8 SPS'dir. Bu konu açık performans sınırlamasıdır.
8. CSV'deki `sensor.esp32d2_bero_vrms` değerleri yaklaşık 0,035–1,041 gibi değişken değerler göstermektedir; bu entity'nin bu deneyde şebeke RMS gerilimi olarak yorumlanması doğru değildir. PZEM gerilim entity'si referans alınmıştır.

## Kalibrasyon kararı

- Geçici gözlem: **K ≈ 20,18 A/V** (yalnız iki eşleşmiş örnek; tek yük seviyesi).
- Firmware'deki `K_ZMCT206_1500_A_PER_V` değeri henüz değiştirilmez; 0.0 kalır ve amper entity'si NAN yayınlamaya devam eder.
- Nihai katsayı için sıfır-yük baseline, birden fazla sabit yük seviyesi, tekrar ölçümleri ve yeterli zaman eşleşmiş PZEM akımı gerekir.
- Katsayı, sensör ve analog ön uç konfigürasyonuna özgüdür; başka sensöre aktarılmaz.

**Durum:** İlk PZEM-yük verisiyle ham RMS eşleştirmesi yapıldı. Tek yük seviyesinde iki eşleşmiş nokta mevcut. K katsayısı FINAL değildir; firmware'e uygulanmamıştır.
