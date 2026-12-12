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


## PZEM referanslı katsayı hesabı — 99 RMS kaydı

- **Kalibrasyon referansı:** `sensor.bero_modul_3_wroom_bero_pzem_akim`.
- **Ham sensör:** `sensor.esp32_c3_1_zmct206_1500_ham_rms`.
- **Yöntem:** PZEM akım güncellemeleri zaman damgasına göre ileri taşınarak (bir sonraki PZEM güncellemesine kadar son bilinen akım geçerli kabul edilerek) 99 sayısal RMS kaydına eşleştirildi.
- **PZEM akım zaman serisi:** 19:15:00 UTC = 0,190 A; 19:15:49.046 UTC = 0,189 A; 19:15:54.060 UTC = 0,190 A.
- **Eşleşen RMS kayıtları:** 99.
- **RMS ortalaması:** 0,009451971 V.
- **Eşleşmiş PZEM akım ortalaması:** 0,18994949 A.
- **Orijinden geçen en küçük kareler:** (K=\sum(V_i I_i)/\sum(V_i^2)=20,0957461\;A/V).
- **Uygulanan firmware katsayısı:** **20,10 A/V** (iki ondalık basamağa yuvarlandı).
- **Sınır:** Bu kayıt tek yük koşuluna aittir (PZEM yaklaşık 43,4–43,8 W, yaklaşık 0,189–0,190 A). PZEM akımı yalnız üç kez güncellendiği için aradaki RMS satırlarına son bilinen akım atandı. Bu yöntem sabit yük varsayımına uygundur, fakat dinamik yük geçişi kalibrasyonu değildir.
- **Kalibrasyon sınıfı:** İlk PZEM referanslı tek-yük kalibrasyonu; çok noktalı/çok aralıklı doğruluk onayı değildir.
- **Yazılım kararı:** Bağımsız ZMCT206-1500 test YAML'ındaki K sabiti 0.0'dan 20.10 A/V değerine alındı. Bu katsayı yalnız ZMCT206-1500 + mevcut 73,80 Ω ölçülmüş burden ve mevcut analog ön uç/ADS1115 düzeni için ilk deneysel katsayıdır; başka sensöre veya donanıma aktarılmaz.
- **Derleme/OTA:** GitHub dosyasının güncellenmesi derleme veya cihaza OTA yükleme kanıtı değildir. Güncellenmiş YAML henüz ESPHome'da derlenip cihaza yüklenmiş olarak kabul edilmez; yeni firmware runtime akımının PZEM ile doğrulanması gerekir.


## İkinci çalışma kaydı — 62 W civarı yükte üç sistem karşılaştırması (2026-12-12)

- **Kaynak:** Kullanıcının `history - 2026-12-12T223126.600.csv` dosyası; 855 satır, 2026-12-12 19:30:00–19:31:26 UTC aralığı.
- **PZEM akım güncellemeleri:** Başlangıçta 0 A; ardından 0,269 A, 0,268 A, 0,267 A ve 0,266 A.
- **PZEM güç:** 61,0–62,2 W aralığında (ilk sıfır başlangıç kaydı hariç).
- **Eşleştirme:** Başlangıçtaki sıfır/başlatma değerleri hariç tutuldu. Son bilinen PZEM akımı, bir sonraki PZEM güncellemesine kadar geçerli kabul edilerek 78 ZMCT206 akım/RMS kaydıyla zaman sırasına göre eşleştirildi.
- **PZEM eşleşmiş ortalama akım:** 0,2670897 A.
- **ZMCT206-1500 ortalama akım (mevcut 20,10 A/V ile):** 0,2647108 A. PZEM'e göre yaklaşık -%0,89.
- **ESP32D2 Irms ortalama akım:** 0,2650252 A. PZEM'e göre yaklaşık -%0,78.
- **Ham RMS ortalaması:** 0,01316969 V.
- **78 eşleşme için orijinden geçen en küçük kareler katsayısı:** (K=\sum(V_i I_i)/\sum(V_i^2)=20,2801957\;A/V).
- **Yorum:** 20,10 A/V katsayısı bu yaklaşık 0,267 A çalışma noktasında PZEM'e göre düşük okuyor. 20,28 A/V bu veri seti için hesaplanan yeni aday katsayıdır; firmware'e henüz uygulanmadı.
- **Sınırlamalar:** PZEM akımı bu kısa kayıtta yalnız birkaç kez güncellendi; son değer taşıma yöntemi yükün iki güncelleme arasında sabit kaldığı varsayımına dayanır. Bu tek yük/tek çalışma aralığıdır; çok noktalı kalibrasyon veya tüm aralıkta doğruluk kanıtı değildir.
- **Ek karşılaştırma:** PZEM gerilimi 229,3–231,5 V; frekans yaklaşık 49,9–50,0 Hz. PZEM gücü 61,0–62,2 W.
- **Yazılım kararı:** Firmware katsayısı 20,10 A/V olarak bırakıldı. 20,28 A/V yalnız adaydır; yeni katsayıyı uygulamadan önce başka yük noktası ve tekrar ölçümü alınmalıdır.


## Genişletilmiş PZEM karşılaştırması ve katsayı güncellemesi (2026-12-12)

- **Kaynak CSV:** Kullanıcının `history - 2026-12-12T224312.815.csv` dosyası; 7.275 satır, 2026-12-12 19:30:00–19:43:12 UTC.
- **Kapsam:** PZEM akımının 0 A olmayan güncel değerleri ile ZMCT206 ham RMS kayıtları zaman sırasına göre eşleştirildi. Son bilinen PZEM akımı ileri taşındı; eşleştirmede en fazla 8 saniyelik zaman toleransı kullanıldı. Başlangıç/sıfır geçişleri ve sıfır RMS değerleri dışarıda bırakıldı.
- **Eşleşme sayısı:** 443 örnek.
- **PZEM akım aralığı:** 0,192–10,664 A.
- **ZMCT ham RMS aralığı:** 0,0004875–0,5275708 V.
- **Orijinden geçen en küçük kareler katsayısı:** (K=\sum(V_i I_i)/\sum(V_i^2)=20,1483868\;A/V).
- **Firmware'e yuvarlanmış katsayı:** **20,15 A/V**.
- **Önceki katsayı:** 20,10 A/V. Güncelleme yaklaşık +%0,24'tür.
- **Veri notu:** Bu genişletilmiş CSV içinde yaklaşık 0,2–1,6 A ve 9–10,7 A seviyelerinde kayıtlar vardır; arada belirgin yük değişimleri ve PZEM akım güncelleme aralıkları bulunur. PZEM son-değer taşıma ve 8 saniye toleransı varsayımı nedeniyle bu, referans laboratuvar kalibrasyonu değildir.
- **İstatistik notu:** Ham nokta oranlarının ortalaması yerine RMS ağırlıklı orijinden geçen en küçük kareler katsayısı kullanıldı. Bu, yüksek RMS noktalarına daha fazla ağırlık verir. Veride PZEM ve RMS zaman güncellemeleri bire bir eşzamanlı değildir.
- **Yazılım kararı:** Bağımsız ZMCT206-1500 test YAML'ındaki katsayı 20,10'dan **20,15 A/V** değerine güncellendi. SCT013-030 BERO firmware'i değiştirilmedi.
- **Test talimatı:** Kullanıcı aynı yük seviyelerini yeniden çalıştırıp yeni CSV/log sağlayacak. Yeni testte PZEM ve ZMCT akım değerleri karşılaştırılacak; katsayının sapması yeniden değerlendirilecek.
- **Durum:** Katsayı GitHub YAML'ına yazıldı ve içerik doğrulaması bekleniyor; ESPHome derleme/OTA ve yeni test sonucu henüz yok.


## 20,15 A/V firmware OTA başlangıç kaydı (2026-12-12 22:46 +03)

- **Katsayı:** Firmware logunda `K=20.1500A/V` açıkça görüldü; güncel YAML'daki katsayı ile uyumlu.
- **Derleme:** ESPHome 2026.11.3, derleme zamanı 2026-12-12 22:45:58 +03.
- **Bağlantı:** OTA/API bağlantısı 192.168.0.83 adresinde başarılı; ESP32-C3 rev0.4.
- **I2C:** SDA GPIO5, SCL GPIO6, 100 kHz; bus recovery başarılı; ADS1115 0x48 bulundu.
- **Başlangıç örnekleri:** N=72–73, SPS=356,7–364,7, pencere 0,200–0,202 s; I2C hata=0, conversion timeout=0.
- **Bu kısa log bölümündeki ölçüm:** Ham RMS=0,000000 V, akım=0,000 A.
- **Önemli yazılım gözlemi:** RMS sıfır olmasına rağmen `Olcum Gecerliligi=1` yayınlanıyor. Mevcut valid bayrağı yalnız örnekleme/iletişim hata kontrollerini yansıtıyor; sinyal varlığını veya ölçümün fiziksel geçerliliğini garanti etmiyor.
- **Yorum:** OTA ve ADC haberleşme başlatması başarılıdır; bu log kesiti yük akımı ölçümünü doğrulamaz. Önceki testte de ilk saniyelerde sıfır değerlerden sonra AC sinyal görünmüştü. Yük altında daha uzun runtime logu gerekir.
- **Kalibrasyon kararı:** 20,15 A/V aktif katsayı olarak kalır; bu başlangıç kesitinden katsayı doğruluğu hakkında sonuç çıkarılmaz.
