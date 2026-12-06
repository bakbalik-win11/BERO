# BERO MOD2-GRV003 – 78,96° Final Sürüm Test Raporu

**Tarih:** 6 Aralık 2026  
**Test aralığı:** 13:47:00–13:59:59 (Europe/Istanbul)  
**Yazılım:** `AKIM-KATSAYI-TEST-0.3-FAZ78-96-BOS-PF1-SIFIR-AKIM-VALID-ADAYI`  
**Durum:** Final test verisi analiz edildi. Yük altındaki temel ölçüm hedefleri güçlü biçimde doğrulandı. Yüksüz akım sıfırlama eşiği ise bu kayıtta henüz yeterli değil.

## 1. Amaç ve test kapsamı

Bu test, BERO'nun PZEM'e bağlı kalmadan aşağıdaki ölçümleri üretme hedefini doğrulamak için yapıldı:

- Şebeke gerilimi (Vrms)
- Akım (Irms)
- Aktif güç (W)
- Görünür güç (VA)
- Güç faktörü (PF)
- Yüksüz durumda akım/güç çizgisinin sıfırda devam etmesi ve PF geçerliliğinin ayrı tutulması

PZEM bu testte karşılaştırma referansıdır; firmware tarafından okunmamıştır.

## 2. Test edilen kod ve korunan parametreler

Final testte kullanılan YAML ayrı FINAL klasörüne arşivlendi:

`KOD/AKTIF-GUC-PF-TEST-0.3-FINAL/esp32d2.yaml`

Korunan hesap parametreleri:

| Parametre | Değer |
|---|---:|
| SCT akım katsayısı | 27.0829 A/V |
| RN gerilim ölçeği | 1420.4 |
| Faz düzeltme adayı | 78.96° |
| Yüksüz görünür güç eşiği | 2.0 VA |
| Ölçüm penceresi | 200 ms |
| ADS1115 örnekleme ayarı | 860 SPS single-shot |
| Etkin eşleşmiş örnekleme hızı | Ortalama 271.34 sample/s |
| Ortalama ölçüm penceresi süresi | 0.20248 s |

**Kod iyileştirmesi:** Akım RMS doğrulamasında `current_raw_rms > 0.0f` koşulu `current_raw_rms >= 0.0f` olarak değiştirildi. Böylece tam sıfır RMS, tek başına ölçüm penceresini geçersiz kılmıyor. Bu değişiklik katsayıları veya faz formülünü değiştirmiyor.

Donanım yolu: ESP32D2 GPIO21/22 I²C hattı; akım ADS1115 0x48 A0-A1 diferansiyel; gerilim ADS1115 0x49 A0-GND. Ortak GND ve mevcut analog koşullandırma bağlantısı korundu.

## 3. Veri seti ve örnek kapsamı

Kaynak Home Assistant CSV'si 11.689 satır ve 33 entity içeriyor. Kayıt aralığı 13:47:00–13:59:59 (TSİ).

| Veri | PZEM kayıt sayısı | BERO kayıt sayısı |
|---|---:|---:|
| Gerilim | 136 | 781 |
| Akım | 83 | 692 |
| Aktif güç | 106 | 694 |
| PF | 39 | 657 |
| Görünür güç | PZEM'de doğrudan VA sensörü yok | 694 |

BERO ölçüm süresi ortalama 0.20248 s; efektif örnekleme hızı ortalama 271.34 sample/s. Kayıtlı I²C hata sayısı 0, dönüşüm timeout sayısı 0. Bu iki tanı entity'si CSV'de tek değişim kaydı verdiğinden, bunlar log düzeyinde bütün pencerelerin ayrı ayrı teyidi olarak yorumlanmamalıdır.

## 4. Yük kademelerine göre güç ve PF

Aşağıdaki tablo, test sırasında ayrılan kararlı/yarı kararlı yük bloklarının özetidir. PZEM PF'nin boş olduğu kademelerde referans PF değeri bulunmamıştır.

| TSİ aralığı | Yük bandı | PZEM W | BERO W | PZEM PF | BERO PF 78.96° | BERO PF fazsız | Fit hata RMS |
|---|---|---:|---:|---:|---:|---:|---:|
| 13:49:30–13:49:59 | >2300 W | 2858.2 | 2949.6 | 0.997 | 0.993 | 0.262 | 0.0061 V |
| 13:50:05–13:50:19 | ~1500–1900 W | 1610.0 | 1509.7 | — | 0.994 | 0.276 | 0.0050 V |
| 13:50:49–13:51:39 | ~10–12 W | 10.5 | 12.3 | 0.757 | 0.753 | 0.138 | 0.0048 V |
| 13:51:44–13:51:49 | ~18–20 W | 18.6 | 19.5 | 0.720 | 0.747 | 0.112 | 0.0061 V |
| 13:51:54–13:52:34 | ~25–30 W | 26.4 | 26.6 | 0.737 | 0.752 | 0.132 | 0.0043 V |
| 13:52:39–13:56:44 | ~50–90 W | 55.1 | 56.1 | 0.881 | 0.913 | 0.073 | 0.0054 V |
| 13:56:49–13:57:44 | ~100–350 W | 213.4 | 213.6 | 0.995 | 0.993 | 0.244 | 0.0049 V |
| 13:57:49–13:58:04 | >2300 W | 3065.2 | 3200.4 | 0.995 | 0.996 | 0.251 | 0.0056 V |
| 13:58:09–13:58:19 | ~1790–1810 W | 1794.6 | 1805.0 | — | 0.9995 | 0.277 | 0.0034 V |
| 13:58:24–13:58:34 | ~590–1050 W | 893.4 | 810.9 | 0.970 | 0.972 | 0.227 | 0.0049 V |
| 13:58:39–13:59:14 | ~100–350 W | 192.0 | 178.4 | 0.995 | 0.981 | 0.187 | 0.0083 V |
| 13:59:19–13:59:49 | ~45–55 W | 46.9 | 47.5 | 0.956 | 0.972 | 0.109 | 0.0059 V |

Yük kademeleri genel olarak PF değişimini takip ediyor. Özellikle 10–30 W bandında BERO PF ile PZEM PF yakın; 50–90 W bandında fark bir miktar artıyor; yüksek PF'li 100–350 W kademelerinde de yakınlık korunuyor. Bazı yüksek güç kademelerinde aktif güç farkı büyüyor; örneğin 590–1050 W kademesinde BERO 810.9 W, PZEM 893.4 W. Bu kademeyi kusursuz ölçüm olarak nitelemiyoruz.

## 5. Ev yükü bölümünde eşleştirilmiş karşılaştırma

13:50:45–13:57:45 aralığında PZEM aktif güç güncellemeleri BERO aktif güç örnekleriyle en fazla 1.5 saniye zaman farkıyla eşleştirildi. 64 eşleşik nokta elde edildi.

| Ölçüm | PZEM ort. | BERO ort. | Ortalama fark | Eşleşik nokta |
|---|---:|---:|---:|---:|
| Aktif güç | 74.531 W | 75.369 W | +0.838 W (+%1.12 ortalama bias) | 64 |
| Gerilim | 229.801 V | 229.667 V | -0.135 V (-%0.059) | 71 |
| Akım | 0.3902 A | 0.4074 A | +0.0172 A | 44 |
| PF | 0.8328 | 0.8448 | +0.0121 mutlak | 18 |

Aktif güç için eşleşik noktaların ortalama mutlak farkı 1.438 W, RMSE 1.944 W, en yüksek mutlak fark 7.919 W. Eşleşik güç serilerinin korelasyonu 0.9997.

Gerilimde ortalama mutlak fark 0.351 V; en yüksek mutlak fark 1.060 V. Gerilim ortalamaları arasındaki fark şebeke seviyesine göre çok düşük.

Akımda 44 eşleşik noktanın ortalama mutlak farkı 0.0217 A, medyan fark +0.0012 A ve korelasyon 0.958. Ortalama farkı özellikle kademe geçişlerindeki yüksek akım farkları büyütüyor; bu nedenle Irms başarısı, tüm aralıkta tek bir yüzdeyle tanımlanmamalı. Düşük/orta yük bloklarında akım seviyeleri yakın; yüksek yük ve geçiş noktalarında ek doğrulama gerekli.

PF için 18 eşleşik nokta bulundu; PZEM PF güncelleme sıklığı daha düşük. Ortalama mutlak fark 0.0188, RMSE 0.0219 ve korelasyon 0.9796. Bu sonuç yük altında 78.96° düzeltmesinin PF eğilimini iyi izlediğini destekliyor; örnek sayısı bütün 64 güç noktasında PF doğrulaması yapmaya yetmiyor.

PZEM'de doğrudan VA sensörü bulunmadığından, VA kontrolü PZEM gerilim × akım değerinden türetilerek yapıldı. Her iki referansla eşleşen 35 noktada PZEM türetilmiş VA ortalaması 95.859 VA, BERO VA ortalaması 95.794 VA; ortalama fark -0.065 VA, ortalama mutlak fark 1.162 VA. Bu karşılaştırma doğrudan PZEM VA ölçümü değildir.

### 78.96° faz düzeltmesinin rolü

13:50:45–13:57:45 bölümünde fazsız PF örneklerinin BERO güç olaylarıyla eşleşmiş ortalaması 0.1148 (aralık 0.0017–0.2730). Faz düzeltilmiş PF aynı referans zamanlarında ortalama 0.8917 düzeyinde; PZEM PF bulunan 18 örnekte BERO/PZEM ortalamaları 0.8448/0.8328.

Fazsız ve düzeltilmiş sonuç arasındaki belirgin fark, gerilim-akım örneklerinin faz hizalamasının gerekli olduğunu gösteriyor. 78.96° bu testte iyi çalışan bir düzeltme adayıdır; farklı yük türleri ve güç kademeleri arasındaki farklar nedeniyle evrensel, laboratuvar kalibrasyonu olarak tanımlanmıyor.

## 6. 50 Hz gerilim fit kalitesi

13:50:45–13:57:45 bölümünde 420 fit hata RMS örneği bulundu. Ortalama fit hata RMS 0.00540 V, %95 yüzdelik 0.01044 V, en yüksek değer 0.01287 V. Bu bölümde 50 Hz fit genel olarak kararlı. Geçişler dahil tüm 13 dakikalık kaydın en yüksek fit hatası daha yüksek olduğundan, kararlı blok ortalamaları ile bütün kayıt maksimumu birbirine karıştırılmamalı.

## 7. Yüksüz davranış – açık kalan konu

Kayıdın 13:48:27–13:49:25 bölümünde PZEM aktif güç durumu 0 W iken 58 BERO ölçüm kaydı incelendi:

| Ölçüm | BERO ortalama | BERO aralık |
|---|---:|---:|
| Irms | 0.01315 A | 0.00955–0.02155 A |
| Görünür güç | 3.021 VA | 2.187–4.970 VA |
| Aktif güç | 0.130 W | -0.416–+0.509 W |
| PF | 0.068 | 0.005–0.162 |

**Sonuç:** Kodda 2.0 VA altı için sıfırlama olsa da yüksüz SCT gürültüsünün görünür güç karşılığı 2 VA eşiğini aşıyor. Bu nedenle BERO Irms, W ve VA bu bölümde sıfıra oturmamış; PF de 1.0 yer tutucusuna geçmemiş. Tam sıfır RMS'in geçerli kabul edilmesi kod iyileştirmesi doğru, fakat bu fiziksel gürültü seviyesini sıfırlamıyor.

Bu bulgu, final testin tamamının başarısız olduğu anlamına gelmez. Yük altı ölçüm karşılaştırmaları başarılıdır; yüksüz sıfırlama hedefi ise henüz karşılanmamıştır. Eşik yükseltilecekse 10–12 W gibi en küçük gerçek yükü yanlışlıkla sıfırlamayacak biçimde yeniden test edilmelidir. Bu rapor 2 VA eşiğini değiştirmez ve yeni bir eşik kararı vermez.

## 8. Kabul durumu

| Hedef | Değerlendirme | Kanıt / sınır |
|---|---|---|
| Gerilim (Vrms) | **Doğrulandı** | 71 yakın zaman eşleşmesinde ortalama fark -0.135 V |
| Akım (Irms) | **Büyük ölçüde doğrulandı; sınırları var** | 44 eşleşmede korelasyon 0.958; bazı yüksek yük/geçiş noktalarında fark artıyor |
| Aktif güç (W) | **Doğrulandı – ev yükü bölümünde güçlü uyum** | 64 eşleşmede ortalama bias +0.838 W, +%1.12 |
| PF | **Yük altında doğrulandı** | 18 eşleşmede ortalama mutlak fark 0.0188; zaman eşleşmesi sınırlı |
| Görünür güç (VA) | **Türetilmiş referansla doğrulandı** | PZEM V×I ile 35 ortak eşleşme |
| Yüksüz Irms/W/VA sıfırlama | **Açık / henüz doğrulanmadı** | PZEM 0 W iken BERO 2.19–4.97 VA gürültü gösterdi |
| PF geçerlilik bayrağı | **Kod yolu mevcut; bu veriyle tam kabul değil** | Yüksüzde 2 VA eşiği aşılınca yer tutucu devreye girmiyor |

## 9. Kayıtlar ve kanıt sınırı

- Ham Home Assistant geçmişi: `RAPOR/KAYIT/2026-12-06-BERO-FINAL-TEST-HISTORY.csv`
- 64 nokta eşleştirilmiş veri: `RAPOR/KAYIT/2026-12-06-BERO-FINAL-64-NOKTA-ESLESTIRILMIS-VERI.csv`
- Yük kademesi özeti: `RAPOR/KAYIT/2026-12-06-BERO-FINAL-YUK-KADEMESI-OZETI.csv`
- Final YAML: `KOD/AKTIF-GUC-PF-TEST-0.3-FINAL/esp32d2.yaml`

Bu test için ayrı ESPHome runtime log dosyası paylaşılmadı. Firmware'in cihazda çalıştırıldığı kullanıcı tarafından bildirildi; raporun nicel değerlendirmesi Home Assistant CSV geçmişine dayanıyor. Derleme/runtime logu mevcutmuş gibi kabul edilmedi.

**Genel karar:** 78.96° sürümü yük altında Vrms, aktif güç ve PF ölçüm hedeflerinde güçlü sonuç verdi. Irms sonuçları genel olarak yakın olmakla birlikte bazı yük kademelerinde daha fazla hata var. VA, PZEM V×I referansına göre iyi uyum gösteriyor. Yüksüz akım sıfırlama ise 2 VA eşiğinin yetersiz kalması nedeniyle ayrı bir iyileştirme/test maddesi olarak açık tutulmalı.
