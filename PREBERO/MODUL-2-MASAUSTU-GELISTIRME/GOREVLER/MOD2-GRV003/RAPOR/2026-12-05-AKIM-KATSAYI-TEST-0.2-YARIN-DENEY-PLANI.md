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
