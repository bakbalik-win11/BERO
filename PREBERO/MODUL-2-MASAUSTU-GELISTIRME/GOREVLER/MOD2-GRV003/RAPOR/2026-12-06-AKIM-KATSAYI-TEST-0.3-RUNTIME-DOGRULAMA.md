# 2026-12-06 — AKIM-KATSAYI-TEST-0.3-FAZ-ADAYI derleme ve runtime doğrulaması

## Kaynaklar
- Firmware: `KOD/AKIM-KATSAYI-TEST-0.3-FAZ-ADAYI/esp32d2.yaml`
- Ham cihaz logu: `RAPOR/KAYIT/2026-12-06-AKIM-KATSAYI-TEST-0.3-RUNTIME-LOG.log`
- Önceki gerilim-enterpolasyon analizi: `2026-12-06-BIRLESIK-KOD-GERILIM-ENTERPOLASYON-ANALIZI.md`
- Test zamanı: 6 Aralık 2026, yaklaşık 12:22:15–12:22:30 (Türkiye saati, logdaki ESPHome zamanı)
- Derleme: ESPHome 2026.11.2; firmware derleme zamanı 12:20:40 +0300.
- Cihaz: ESP32 revizyon 3.1; API bağlantısı başarılı.

## Sonuç özeti
- Kod derlenmiş, cihaza yüklenmiş/çalışır durumda API üzerinden log vermiştir.
- Logda 15 ardışık geçerli ölçüm penceresi bulunur.
- Her pencerede N=55; efektif örnekleme hızı ortalama 272.9 sample/s (271.5–273.9).
- Ölçüm penceresi yaklaşık 0.201–0.203 s.
- Akım ve gerilim ölçüm geçerliliği tüm görünen pencerelerde 1.
- I2C hatası ve dönüşüm timeout sayıları her iki ADS1115 için 0.

## 15 pencerenin özet istatistikleri

| Değer | Ortalama | Minimum | Maksimum |
|---|---:|---:|---:|
| Vrms | 230.045 V | 229.26 V | 230.72 V |
| Irms | 0.1929 A | 0.1908 A | 0.1953 A |
| Praw (faz düzeltmesiz) | 7.902 W | 7.12 W | 8.55 W |
| P80 (+80 derece adayı) | 44.165 W | 43.51 W | 44.75 W |
| VA | 44.373 VA | 43.89 VA | 44.92 VA |
| PFraw | 0.1781 | 0.161 | 0.190 |
| PF80 (+80 derece adayı) | 0.9953 | 0.991 | 0.999 |

## Teknik yorum
1. **Gerilim örnekleme düzeltmesi runtime'da beklenen sonucu verdi.** Önceki birleşik sürümde yaklaşık 192 V'a düşen Vrms, doğrudan 0x49 gerilim örnekleri ve zaman damgalı 50 Hz fit ile yeniden yaklaşık 230 V seviyesine çıktı. Bu, gerilim kanalında doğrusal enterpolasyon kaynaklı genlik kaybının giderildiğini gösteren güçlü runtime kanıtıdır.
2. **Akım kanalı çalışıyor ve kararlı görünüyor.** 15 pencere boyunca Irms 0.1908–0.1953 A aralığında; I2C/timeout hatası yok.
3. **+80 derece faz adayı sayısal olarak güçlü sonuç verdi.** P80 ortalaması 44.165 W, PF80 ortalaması 0.9953. Faz düzeltmesiz sonuç ise Praw 7.902 W ve PFraw 0.1781. Bu, akım kanalının gerilim referansına göre yaklaşık 80 derece faz düzeltmesine ihtiyaç duyabileceğine işaret eder.
4. Önceki 6 Aralık PZEM veri setindeki yaklaşık 43.94 W referansla P80 aynı seviyededir. Ancak bu yeni 12:22 logunda PZEM eşzamanlı kayıt yoktur; bu nedenle bu karşılaştırma aynı anda alınmış bir doğrulama değildir.
5. +80 derece yalnızca **aday düzeltmedir**. Tek yük/tek çalışma noktasında iyi sonuç vermesi, LED, motor, fan veya farklı güç faktörlü yüklerde aynı açının doğru olacağını kanıtlamaz. Yük çeşitliliğiyle test edilmelidir.

## Kod incelemesinden kalan not
- Kodda genel ölçüm `valid` koşulu `pf_valid` değerine bağlıdır. PF geçersiz olduğunda akım ve gerilim sensörlerinin de geçersizleştirilmesi gereksiz bir bağımlılık yaratır. İleride ölçüm geçerliliği ile güç/PF geçerliliği ayrılmalıdır.
- PF kontrolünde `pf_valid` 1.02'ye kadar kabul ederken hemen sonrasında `pf > 1.0` ise PF değeri `NAN` yapılır. Bu iki koşul birbiriyle tutarlı hale getirilmelidir.
- Bu iki durum mevcut logda tetiklenmedi; tüm görünen PF80 değerleri 0.991–0.999 aralığında ve PF_VALID=1.
- Bu kayıt bir derleme/runtime doğrulamasıdır; farklı yüklerde tamamlanmış kalibrasyon veya nihai üretim sürümü onayı değildir.

## Karar
- 0.2 referans dosyası değiştirilmedi.
- 0.3, ayrı bir **FAZ-ADAYI** klasöründe saklandı.
- Derleme ve kısa runtime denemesi başarılıdır.
- +80 derece faz düzeltmesi henüz genel/geçerli kalibrasyon olarak ilan edilmemiştir.
- Sonraki doğrulama: aynı koşulda PZEM ile eşzamanlı V, I, W, VA, PF kaydı ve ardından LED/motor gibi farklı karakterdeki yüklerde test.

