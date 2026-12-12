# ZMCT206-1500 — 75 Ω burden sonrası ilk runtime kaydı

- **Tarih:** 2026-12-12
- **Deney:** MOD2-GRV003 / ZMCT206-1500 bağımsız ESP32-C3 + ADS1115 ham RMS deneyi
- **Firmware:** ESPHome 2026.11.3; derleme zamanı 2026-12-12 21:52:26 +0300.
- **Donanım:** ESP32-C3 rev0.4; ADS1115 0x48; SDA GPIO5, SCL GPIO6, I²C 100 kHz; A0-A1 diferansiyel; PGA ±2.048 V; 860 SPS single-shot yapılandırması.
- **Sekonder yükü:** Kullanıcı, nominal 75 Ω işaretli direnci ölçtüğünü ve 73,80 Ω bulduğunu bildirdi. Direnç ZMCT206-1500 sekonderinin iki ucu arasına bağlanarak burden olarak kullanıldı. Direnç toleransı/ölçüm koşulu ayrıca not edilmelidir.
- **YAML:** [ZMCT206-1500 ESP32-C3 test YAML](../KOD/ZMCT206-1500-ESP32-C3-TEST-0.1/esp32-c3-1.yaml).

## Gerçek runtime logundan kanıt

Kullanıcının 2026-12-12 tarihli ESPHome logundan:

```text
INFO ESPHome 2026.11.3
INFO Successfully connected to esp32-c3-1 @ 192.168.0.83
INFO Successful handshake with esp32-c3-1
ESP32 Chip: ESP32-C3 rev0.4
I2C SDA GPIO5, SCL GPIO6, 100000 Hz
Found device at address 0x48
Wi-Fi Connected: YES
IP Address: 192.168.0.83
```

Örnek ölçüm satırları:

```text
[22:15:56.648] VALID N=73 SPS=362.7 window=0.201s raw_min=-0.013000V raw_max=0.013000V DC=-0.000014V AC_RMS=0.009505V K=0.0000A/V
[22:15:57.533] VALID N=74 SPS=366.1 window=0.202s raw_min=-0.013000V raw_max=0.013000V DC=-0.000041V AC_RMS=0.009433V K=0.0000A/V
[22:15:58.551] VALID N=73 SPS=361.5 window=0.202s raw_min=-0.013000V raw_max=0.013000V DC=-0.000068V AC_RMS=0.009447V K=0.0000A/V
[22:16:00.540] VALID N=74 SPS=365.6 window=0.202s raw_min=-0.013000V raw_max=0.013000V DC=-0.000108V AC_RMS=0.009489V K=0.0000A/V
[22:16:02.542] VALID N=72 SPS=356.4 window=0.202s raw_min=-0.013000V raw_max=0.013000V DC=-0.000153V AC_RMS=0.009517V K=0.0000A/V
```

Tanı entity'leri aynı pencerelerde I²C hata sayısı=0, dönüşüm timeout sayısı=0 ve ölçüm geçerliliği=1 yayınladı.

## Sayısal özet ve yorum

- Görünen örneklerde ham AC RMS yaklaşık **9,433–9,517 mV**.
- DC ortalama yaklaşık **−0,014 ila −0,153 mV**; bu kesitte sıfıra yakın.
- Ölçüm penceresi **200–202 ms**.
- Örnek sayısı **72–74**; efektif hız **356,4–366,1 sample/s**.
- I²C hatası ve dönüşüm timeout'u **0**.
- Ölçüm geçerliliği **1**.
- K değeri **0,0000 A/V** olduğundan akım entity'sinin NAN olması tasarlanmış davranıştır; kalibre akım ölçümü henüz yoktur.

Önceki kullanıcı logunda (75 Ω burden bağlantısı öncesi olduğu bildirilen kayıt) ham RMS yaklaşık 3,633–4,330 mV bandındaydı. Yeni kayıtta yaklaşık 9,4–9,5 mV görülmesi burden bağlantısı sonrasında ADC'de daha yüksek AC bileşen gözlendiğini düşündürür. Ancak iki kayıt için yük koşulu, kablo düzeni, ortam gürültüsü ve aynı anda ölçülen referans akım bilgisi bulunmadığından bu fark tek başına sensörün doğru akım algıladığını veya kazancın doğru olduğunu kanıtlamaz.

## Teknik değerlendirme / sınırlar

1. ESPHome cihaz bağlantısı, API handshake, Wi-Fi, I²C bus recovery ve ADS1115 0x48 tarama sonucu başarılıdır.
2. Firmware'in A0-A1 dönüşüm okuma, DC ortalama çıkarma ve RMS yayınlama akışı runtime'da çalışmaktadır.
3. Yapılandırılmış ADS1115 hızı 860 SPS olmasına rağmen ölçülen efektif döngü hızı yaklaşık 360 SPS'tir. 50 Hz için çevrim başına yaklaşık 7,2 örnek eder; bu sonuç ön gözlem için kullanılabilir, fakat doğruluk/ölçüm performansı kabulü değildir.
4. Bu logda clipping görülmemiştir; fakat analog girişin tüm olası yüklerde güvenli olduğu yalnız bu logla kanıtlanamaz.
5. K=0 bırakılmıştır. PZEM ile eşleştirilmiş sabit yük ölçümleri olmadan K hesaplanmayacak ve amper entity'si NAN kalacaktır.
6. Kullanıcı logunda yükün bağlı olup olmadığı ve PZEM akımı belirtilmediği için bu kayıt **yüksüz baseline veya sabit yük kalibrasyon noktası** olarak etiketlenemez.
7. ADS1115'in ortak-mod aralığı, bias ve giriş korumasının fiziksel devre üzerinde doğrulanması ayrı donanım güvenliği kontrolüdür. I²C ve RMS logu bu güvenlik doğrulamasının yerine geçmez.

## Sonraki deney adımı

- Yük kapalı koşulda en az 60 saniye ham RMS ve DC offset kaydı al; yük durumunu açıkça yaz.
- Ardından tek sabit yükü bağla; aynı zaman penceresinde PZEM akımı ile ZMCT206-1500 ham RMS değerini kaydet.
- Her yükte tekrar ölçümü yap; daha sonra ampul + ütü noktasını al.
- Her nokta için (K_i=I_{PZEM}/V_{RMS}) hesapla. Birden fazla geçerli nokta ve tekrar olmadan nihai katsayı ilan etme.
- Efektif örnekleme hızını artırma/ölçüm zinciri optimizasyonu ayrı yazılım işi olarak açık tut.

**Durum:** Firmware'in OTA/API üzerinden bağlı olduğu ve ham RMS hesaplayıp yayınladığı gerçek logla doğrulandı. Kalibrasyon, sabit yük testi, PZEM karşılaştırması, analog ön uç güvenlik kabulü ve nihai K katsayısı tamamlanmadı.
