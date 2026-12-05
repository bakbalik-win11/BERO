# 2026-12-05 — AKIM-KATSAYI-TEST-0.2 / yükleme sonrası deney devam noktası

## Mevcut karar
Birinci ölçüm kolu için `KOD/AKIM-KATSAYI-TEST-0.2/esp32d2.yaml` kullanılacak. Kullanıcı kodu yüklemeyi planlıyor. Bu kod yalnızca SCT013-030 akım sinyalini ADS1115 A0-A1 diferansiyel girişinden okur; 200 ms pencerede ham RMS hesaplar ve sabit `K=27.0829 A/V` ile akıma çevirir.

## Bu kodun rolü
- Birinci kol: bağımsız akım referans kolu.
- Gerilim, güç, VA, PF, faz hesabı yok.
- Katsayı test boyunca sabit kalacak; ampul sonuçlarına göre dahi deney ortasında değiştirilmez.
- Eski `AKKOR-AMPUL-KALIBRASYON-0.1` kodu korunur; üzerine yazılmaz.

## Bir sonraki oturumda yapılacaklar
1. Kullanıcının yüklediği firmware'in derleme/yükleme sonucunu ve ESPHome logunu kontrol et.
2. ESP32'nin çevrimiçi olduğunu ve ADS1115 okumasının başladığını doğrula.
3. `BERO SCT Olcum Gecerliligi=1`, örnek sayısı, efektif SPS, I2C hata ve timeout değerlerini incele.
4. Akkor ampulleri tek tek bağla; her yük değişiminden sonra kararlı hale gelmesini bekle.
5. Her yükte aynı zaman aralığında BERO `SCT Ham RMS`, BERO `Irms Katsayi 27.0829` ve PZEM akımını kaydet. PZEM gerilim/güç değerleri yardımcı bağlam olarak tutulabilir; bu kodun çıktısı değildir.
6. Sapmayı `(BERO Irms - PZEM I) / PZEM I × 100` formülüyle hesapla.
7. Ham RMS, örnek sayısı/SPS, geçerlilik ve hata sayaçlarıyla birlikte kararlılığı değerlendir. Ölçüm sorunu varsa LED aşamasına geçme.
8. Akkor ampul doğrulaması tamamlanırsa aynı 27.0829 katsayısını değiştirmeden LED yükleri dene. Ampul ve LED veri noktalarını daha sonra aynı grafikte farklı yük türleriyle göster.

## Başarı / kayıt ilkesi
- Şu an için firmware derlendi, cihaza yüklendi veya fiziksel test başarılı oldu denemez.
- Gerçek log ve ölçüm değerleri henüz alınmadı. Log örneği uydurulmayacak.
- Kullanıcı logları ve ampul ölçüm sonuçlarını sağladığında ham kayıt, hesaplanan sapma, yorum ve karar ayrı deney raporuna eklenecek.
- PZEM karşılaştırma referansıdır; laboratuvar standardı olarak kabul edilmeyecek.

## Donanım kontrol notu
Mevcut SCT analog/bias bağlantısı değiştirilmeden korunmalı. ADS1115 A0 ve A1 pinlerinin her birinin mutlak gerilimi ADC besleme sınırları içinde kalmalıdır. Fiziksel bağlantı doğrulanmadan yeni kablo/pad varsayımı yapılmayacak.

## Sonraki mimari adım (henüz uygulanmadı)
Birinci akım kolu doğrulandıktan sonra ikinci ADS1115 ile gerilim/akım örneklerini kullanacak deneysel güç-faz kolu ayrıca tasarlanacak. Bu ikinci kol mevcut test koduna karıştırılmayacak. İki ADC ile örneklerin zaman eşlemesi ayrıca ele alınacak; faz/PF doğruluğu peşinen varsayılmayacak.


## İlk derleme / OTA sonucu — 2026-12-05 21:26 +0300

### Derleme
- ESPHome: 2026.11.2
- ESP-IDF: 5.5.6
- Sonuç: `INFO Successfully compiled program.`
- Üretilen dosya: `/data/build/esp32d2/build/firmware.ota.bin`
- Firmware binary: 714.191 byte; Flash kullanımı %38,9; RAM kullanımı %24,6.
- Derleme hatası veya bellek/partition taşması görünmüyor.

### OTA
- Hedef: `192.168.0.82:3232`
- Hata: `[Errno 113] No route to host`
- Paylaşılan log 4/5 denemede kesiliyor; beşinci denemenin sonucu görünmüyor.
- Bu nedenle OTA yüklemesi başarılı sayılmaz; cihazın firmware'i aldığı doğrulanmış değildir.

### Yorum ve devam
Derleme aşaması geçti. Mevcut engel ağ/cihaz erişimi aşamasındadır; bu çıktı tek başına cihazın çevrimdışı olduğunu kesin kanıtlamaz. ESP32'nin enerjisi, Wi-Fi bağlantısı ve IP adresi kontrol edilmeli; Home Assistant/ESPHome tarafından aynı ağdan `192.168.0.82` erişimi doğrulanmalıdır. Gerekirse USB/seri yükleme ve boot logu kullanılmalıdır.

**Deney durumu:** Fiziksel akkor ampul testi henüz başlamadı. Yükleme ve runtime logu doğrulandıktan sonra ampul-PZEM karşılaştırmasına geçilecek.


## İkinci OTA denemesi — flash yazma hatası (2026-12-05, kullanıcı logu)

### Gerçek log özeti
- Build: ESPHome 2026.11.2, ESP-IDF 5.5.6; `Successfully compiled program.`
- Build zamanı: 2026-12-05 21:37:18 +0300; config hash: `0x4ad61464`.
- Firmware: 714.191 byte (OTA aktarımındaki dosya 714.304 byte); RAM %24,6, Flash %38,9; uygulama bölümünde %61 boş alan.
- OTA hedefi: `192.168.0.82:3232`.
- Bağlantı kuruldu; OTA v2 desteklendi; sıkıştırılmış aktarım 492.381 byte; handshake ve hazırlık tamamlandı.
- Sonuç: `ERROR receiving chunk result: Writing OTA data to flash memory failed. See USB logs for more information.`
- ESPHome sonucu: `Install failed.`

### Teknik yorum
- İlk denemedeki `No route to host` engeli bu logda aşılmıştır; ESP32'ye ağ bağlantısı ve OTA handshake kurulmuştur.
- Hata artık bağlantı aşamasında değil, cihazın OTA verisini flash belleğe yazma aşamasındadır.
- Bellek tablosu ve partition kontrolü kapasite taşması göstermiyor. Bu nedenle yalnız bu loga dayanarak firmware boyutunun fazla olduğu söylenemez.
- Hatanın kesin nedeni bu ağ/derleme logundan belirlenemez. ESP32'nin USB/seri logu gereklidir; cihazın hata anındaki boot/OTA çıktısı görülmeden flash donanımı, güç beslemesi veya OTA partition durumu hakkında kesin teşhis konulmayacaktır.
- Firmware'in yeni sürümle güncellendiği doğrulanmadı; fiziksel ampul testi başlamadı.

### Sonraki adım
1. ESP32D2'yi USB üzerinden ESPHome seri loguna bağla ve OTA denemesindeki cihaz logunu al.
2. Mümkünse aynı YAML'ı USB/seri port üzerinden yükle; USB yükleme sonucunu ve ilk açılış logunu sakla.
3. Seri log görülmeden YAML, partition ayarı veya kalibrasyon katsayısı değiştirilmesin.
4. Firmware'in açıldığı ve ADS1115 entity'lerinin geçerli ölçüm verdiği doğrulanınca akkor ampul-PZEM testi başlatılsın.

### Ham hata satırı
```text
INFO Connected to 192.168.0.82
INFO Uploading /data/build/esp32d2/build/esp32d2.bin (714304 bytes)
INFO Connection established; device supports OTA version 2
INFO Compressed to 492381 bytes (deflate)
INFO Handshake complete
INFO Preparing for upload took 0.01 seconds
ERROR receiving chunk result: Writing OTA data to flash memory failed. See USB logs for more information.
WARNING Failed to upload to ['192.168.0.82']
Install failed.
```


## İlk cihaz runtime logu — 2026-12-05 21:39:56–21:40:05 +0300

### Cihaz ve API
- ESPHome logu `192.168.0.82` adresindeki `esp32d2` cihazından API üzerinden başarıyla alındı; çözümleme, bağlantı ve handshake başarılı.
- Cihaz raporu: ESPHome 2026.11.2; derleme zamanı `2026-12-05 21:38:44 +0300`; ESP32 rev3.1, çift çekirdek.
- Bu kayıt cihazın çevrimiçi olduğunu ve BERO SCT ölçüm döngüsünün çalıştığını gösterir.

### Gözlenen runtime değerleri
- 9 ardışık pencere: örnek sayısı 97–108; ölçüm süresi 0.200–0.202 s; efektif okuma hızı 481.1–535.8 sample/s.
- Tüm görünen pencerelerde I2C hata sayısı 0, dönüşüm timeout sayısı 0.
- Tüm görünen pencerelerde ham RMS `nan V`, katsayılı Irms `nan A`, ölçüm geçerliliği 0.
- Dolayısıyla firmware çalışıyor ancak bu log aralığında geçerli akım ölçümü üretmiyor. Ampul/PZEM kalibrasyon deneyi başlamış sayılmaz.

### Kaynak kodla karşılaştırma ve teknik yorum
- Depodaki `AKIM-KATSAYI-TEST-0.2/esp32d2.yaml` geçerlilik koşulları: okuma hatası olmaması, en az 20 örnek, I2C/timeout sayacının sıfır olması ve A0-A1 diferansiyel örneklerinin `±2.048 V × 0.98` sınırını aşmaması.
- Logda örnek sayısı ve hata sayaçları geçerlilik koşullarını karşılıyor. Bu nedenle mevcut kanıta göre en güçlü şüphe `clipping` koşuludur; ancak kaynak kod mevcut sürümde sample_min/sample_max değerlerini yayınlamadığı için clipping kesinleşmiş değildir.
- Kod her dönüşüm için en az 1.3 ms bekliyor ve I2C sorguları da süre alıyor. Bu nedenle 860 SPS ADC yapılandırmasına rağmen gözlenen yaklaşık 480–536 sample/s register-okuma hızı tek başına hata kanıtı değildir.
- Cihaz logundaki `flash_chip`, `minimum_chip_revision` ve `sram1_as_iram` mesajları uyarıdır; mevcut log bunları ölçümün geçersiz olmasının nedeni olarak göstermiyor. Şimdilik bu optimizasyonlar uygulanmayacak.

### Sonraki teşhis adımı
- YAML/katsayı/partition değiştirmeden önce A0-A1 örneklerinin minimum ve maksimum değerlerini (veya ham min/max ADC kodlarını) tanı amaçlı görünür kıl.
- Clipping doğrulanırsa fiziksel SCT analog çıkışı/bias ve A0/A1 girişlerinin mutlak gerilimleri güvenli biçimde ölçülüp bağlantı doğrulanacak. Her iki ADS1115 girişinin de GND–VDD sınırları içinde kalması gerekir; diferansiyel PGA aralığı pinlerin mutlak gerilim sınırlarını değiştirmez.
- Min/max tanısı görülmeden sensör kablosu, bias ağı, PGA, katsayı veya kalibrasyon değiştirilmesin.
- Geçerlilik 1 olmadan akkor ampul/PZEM karşılaştırmasına geçilmesin.

### Ham log özeti
```text
ESPHome 2026.11.2 compiled on 2026-12-05 21:38:44 +0300
ESP32 Chip: ESP32 rev3.1, 2 core(s)
N=97..108; window=0.200..0.202 s; effective rate=481.1..535.8 sample/s
I2C errors=0; conversion timeouts=0
SCT RMS=nan V; Irms=nan A; validity=0
```


---

# KAPANIŞ RAPORU — AKIM-KATSAYI-TEST-0.2 / 27.0829 A/V (2026-12-05)

## 1. Nihai karar

**AKIM-KATSAYI-TEST-0.2 bağımsız akım ölçüm kodu bulundu, derlendi, cihazda çalıştırıldı ve kullanıcı tarafından sağlanan yük/PZEM karşılaştırmalarıyla doğrulandı. Bu alt çalışma KAPATILDI.**

Kullanılan sabit dönüşüm:

`Irms (A) = SCT Ham RMS (V) × 27.0829 (A/V)`

**K=27.0829 A/V değiştirilmeden korunacaktır.** Bu kapanışta yeni katsayı türetilmemiş, yük türüne göre ayrı katsayı eklenmemiş ve PF düzeltmesi uygulanmamıştır.

Bu karar yalnızca bağımsız SCT akım ölçüm kolu ve mevcut deney kapsamı içindir. PF ölçüm algoritması, aktif güç/enerji ölçümü veya MOD2-GRV003 içindeki diğer SCT aralığı/ZMCT103C araştırmaları tamamlanmış sayılmaz.

## 2. Kod ve donanım kapsamı

- Kaynak: `KOD/AKIM-KATSAYI-TEST-0.2/esp32d2.yaml`
- Denetleyici: ESP32D2 / ESP32
- ADC: ADS1115, I2C adresi 0x48
- I2C: GPIO21 SDA, GPIO22 SCL
- Akım sensörü: SCT013-030 (30 A / 1 V)
- ADC girişi: A0-A1 diferansiyel
- PGA: ±2.048 V
- Örnekleme yapılandırması: 860 SPS single-shot; fiili pencere hızı yazılım/I2C süreleri nedeniyle yaklaşık 480–536 sample/s olarak gözlendi.
- RMS penceresi: 200 ms
- Çıkış: SCT ham RMS ve sabit katsayıyla Irms.

Kod yalnız akım ölçer. Şebeke gerilimi, aktif güç W, görünür güç VA, PF, faz açısı, faz düzeltmesi, sinüs fit veya V-I eşleştirmesi yapmaz. Bu ayrım bilinçli olarak korunmuştur.

Bağlantı ve güvenlik: ESP32 GPIO21/22 ADS1115 SDA/SCL; 3.3 V ve GND ortak; ADS1115 ADDR-GND ile 0x48; SCT analog diferansiyel çıkışı A0-A1. A0 ve A1 pinlerinin her birinin mutlak gerilimi ADS1115 GND–VDD sınırları içinde kalmalıdır. Şebeke gerilimi ESP32/ADS1115 girişlerine doğrudan bağlanmaz.

## 3. Karşılaştırma veri seti — 500 eşleşmiş kayıt

Aşağıdaki özet kullanıcı tarafından sağlanan akım bandı tablosundan aktarılmıştır. Ham CSV bu kapanışta sunulmadığı için bant istatistikleri bağımsız olarak yeniden hesaplanmamış; kullanıcı tablosundaki yuvarlanmış değerler korunmuştur.

| PZEM akım bandı | Eşleşen kayıt | PZEM ort. (A) | ESP32D2 ort. (A) | Ort. fark (A) | Bağıl hata | PF ort. (aralık) |
|---|---:|---:|---:|---:|---:|---:|
| 0–0,1 A | 12 | 0,054 | 0,053 | -0,000 | -1,88% | 0,63 (0,15–0,79) |
| 0,1–0,5 A | 176 | 0,239 | 0,240 | +0,001 | +0,94% | 0,87 (0,73–1,00) |
| 0,5–1,5 A | 68 | 0,970 | 0,960 | -0,009 | -0,96% | 0,99 (0,93–1,00) |
| 1,5–4,5 A | 68 | 3,912 | 4,000 | +0,088 | +2,25% | 0,93 (0,92–0,99) |
| 4,5–8 A | 76 | 7,027 | 6,703 | -0,324 | -4,78% | 1,00 (0,93–1,00) |
| 8–12 A | 64 | 10,423 | 10,518 | +0,095 | +0,95% | 0,99 (0,93–1,00) |
| >12 A | 36 | 13,803 | 13,486 | -0,317 | -2,75% | 1,00 (0,98–1,00) |
| **Toplam** | **500** |  |  |  |  |  |

### Bant sonuçlarının yorumu

- 0,1–0,5 A: +0,94%; 176 kayıtla en geniş banttır.
- 0,5–1,5 A: -0,96%.
- 1,5–4,5 A: +2,25%.
- 4,5–8 A: -4,78%; en belirgin bant sapmasıdır.
- 8–12 A: +0,95%.
- >12 A: -2,75%.
- 0–0,1 A bandındaki PF aralığı 0,15–0,79'dur; düşük akım/boşta bölgesinde PF değerleri yük karakteristiği olarak yorumlanmamalıdır.

Bantlar arasında hata yönü değişse de kullanıcı, mevcut doğruluk düzeyinin proje hedefini karşıladığına karar vermiştir. Bu nedenle 4,5–8 A bandındaki sapma ayrıca katsayı değişikliğine gerekçe yapılmayacaktır. Bu gözlem raporda saklanır; veri silinmez veya gizlenmez.

## 4. Yük bazlı ekran görüntüsü karşılaştırmaları

Kullanıcının Home Assistant grafiklerinden okunan son kararlı etiket değerleri:

| Yük / deney | PZEM akımı (A) | BERO Irms (A) | Görsel karşılaştırma |
|---|---:|---:|---|
| 2 LED | 0,095 | 0,096 | Yakın |
| 3 LED — ilk kayıt | 0,154 | 0,145 | BERO düşük |
| 3 LED — ikinci kayıt | 0,157 | 0,158 | Çok yakın |
| 3 LED + 1 vantilatör | 0,246 | 0,246 | Eşit |
| Vantilatör 2 | 0,260 | 0,259 | Çok yakın |
| Vantilatör 3 | 0,299 | 0,291 | Yakın |
| Isı tabancası 1 | 3,924 | 3,947 | Yakın |
| Isı tabancası 2 | 7,044 | 7,023 | Yakın |

Ekran görüntülerinde görülen bazı ham RMS başlık değerleri: 3 LED kaydında 0,005827 V; vantilatör 2'de 0,009566 V; vantilatör 3'te 0,010762 V; ısı tabancası 1'de yaklaşık 0,145727 V; ısı tabancası 2'de 0,259302 V. Bu değerler, aynı sabit katsayıyla akım çıktısına dönüştürülmüştür.

Grafiklerde yük geçişleri ve kararlı seviyeler genel olarak PZEM akımını takip etmektedir. Bunlar kullanıcı tarafından paylaşılan HA ekran görüntüleridir; ham history CSV dosyası bu kapanışta arşive eklenmemiştir.

## 5. PF zaman çizelgesi — PZEM referans gözlemi

PF değerleri kullanıcı tarafından aynı deneyin zaman serisi için sağlanan zaman aralıklarından aktarılmıştır:

| Zaman (05 Aralık 2026) | PZEM PF |
|---|---:|
| 21:54:00–21:54:58 | 0,00 — yüksüz/başlangıç |
| 21:54:58–22:00:38 | 0,73–0,75 |
| 22:00:38–22:02:43 | 0,85–0,87 |
| 22:02:43–22:05:53 | 0,92–0,93 |
| 22:05:53–22:06:48 | 0,99–1,00 |
| 22:06:48–22:07:13 | 0,92–0,93 |
| 22:07:13–22:07:58 | 0,99–1,00 |
| 22:07:58–22:08:48 | 0,92–0,93 |
| 22:08:48–22:12:33 | 0,98–1,00 |
| 22:12:33–22:13:08 | 0,92–0,93 |
| 22:13:08–22:14:03 | 0,79–0,85 |
| 22:14:03 sonrası | yaklaşık 0,15; düşük akım/boşta bölgesi |

PF, bu kodun hesapladığı bir büyüklük değildir; tabloda yalnızca PZEM referansından gelen deney bağlamı olarak tutulur. Akım doğruluğu ile PF doğruluğu birbirinden ayrıdır. Düşük akımda görülen 0,15 değeri yükün normal PF'si olarak kabul edilmez. PF basamaklarının akım hatasına doğrudan neden olduğu kanıtlanmamıştır.

## 6. Gerçek derleme ve çalışma kanıtı

- ESPHome 2026.11.2 / ESP-IDF 5.5.6 ile derleme başarılıdır; gerçek derleme çıktısı önceki bölümde saklanmıştır.
- İlk OTA denemesinde ağ erişim hatası, sonraki denemede flash yazma hatası yaşanmıştır; bu başarısız girişimler tarihsel kayıt olarak korunur.
- Sonraki cihaz API/runtime kaydında ESP32D2 çevrimiçi, ESPHome 2026.11.2 ve ESP32 rev3.1 bilgisi görülmüştür. İlk runtime pencerelerinde geçersiz örnekler oluşmuş; bu teşhis süreci de raporda korunmuştur.
- Kullanıcının sonraki Home Assistant ekran görüntülerinde BERO Irms ve PZEM akım eğrileri birlikte çalışır durumda ve birbirine yakın görünmektedir. Böylece ilk geçersiz runtime aşamasından sonra geçerli ölçüm ve fiziksel yük karşılaştırması elde edilmiştir.
- Bu kapanış için kullanıcı tarafından ayrı bir ham ESPHome log metni veya CSV sunulmamıştır. Bu nedenle yeni log satırı ya da ham kayıt üretilmiş gibi gösterilmemiştir. Mevcut gerçek derleme/runtime logları önceki rapor bölümlerinde kalır; yeni kanıt türü HA grafik ekran görüntüsü ve kullanıcı tarafından sağlanan 500 kayıtlık özet tablodur.

## 7. Nihai teknik karar ve kapsam

1. `AKIM-KATSAYI-TEST-0.2/esp32d2.yaml` bağımsız SCT akım ölçer kodu olarak kabul edildi.
2. `K=27.0829 A/V` sabit katsayısı korunacak; yeni katsayı veya PF düzeltmesi eklenmeyecek.
3. Kodun kapsamı yalnız SCT RMS → Irms dönüşümüdür. PF, gerilim ve aktif güç hesaplamaz.
4. Kullanıcı, mevcut 500 eşleşmiş kayıt ve farklı yük deneylerindeki PZEM uyumunu proje hedefi için yeterli kabul etti.
5. **AKIM-KATSAYI-TEST-0.2 alt çalışması tamamlandı ve kapatıldı.**
6. MOD2-GRV003 ana görevi, 5 A/15 A SCT fiziksel modifikasyonları ve ZMCT103C sensör araştırması gibi ayrı maddeler nedeniyle açık kalır. Bu kapanış ana görevin diğer deneylerini tamamlamaz.
7. İleride ikinci ADS1115 ile gerilim/faz/güç/PF çalışması ayrı bir geliştirme kolu olarak açılabilir; bu akım koduna eklenmez.

**Kapanış ifadesi:** BERO için sabit K=27.0829 A/V kullanan bağımsız SCT akım ölçer kodu bulunmuş, derlenmiş, cihazda çalıştırılmış ve 500 eşleşmiş PZEM kaydı ile farklı yük ekran görüntüleri üzerinden doğrulanmıştır. Akım ölçer kodu bu deney kapsamı için tamamlanmıştır.
