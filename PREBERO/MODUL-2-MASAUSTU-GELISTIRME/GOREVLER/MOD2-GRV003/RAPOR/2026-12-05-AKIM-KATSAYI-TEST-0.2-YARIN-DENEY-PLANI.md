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
