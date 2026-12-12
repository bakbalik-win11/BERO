# ZMCT116A — ilk derleme/OTA ve ham RMS runtime logu (2026-12-13)

## Kaynak ve kapsam
- Kaynak: Kullanıcının 2026-12-13 tarihinde paylaştığı ESPHome log dışa aktarımı (368 satır).
- Cihaz: ESP32-C3-1, MAC 90:64:9B:E8:6C:04, IP 192.168.0.83.
- Firmware: ESPHome 2026.11.3; derleme zamanı 2026-12-13 00:45:34 +0300.
- YAML: [ZMCT116A test YAML](../KOD/ZMCT116A-ESP32-C3-TEST-0.1/esp32-c3-1.yaml).
- Bu rapor gerçek logdan seçilmiş temsilî satırları ve yorumunu saklar. Kaynak logun tamamı konuşma ekinde mevcuttur; bu rapor ham dosyanın birebir kopyası değildir.

## Doğrulananlar
- ESPHome API üzerinden 192.168.0.83 cihazına bağlantı ve handshake başarılı.
- ESP32-C3 rev0.4 firmware'i çalışıyor.
- I²C SDA=GPIO5, SCL=GPIO6, 100 kHz; bus recovery başarılı.
- I²C taramasında ADS1115 beklenen 0x48 adresinde bulundu.
- Wi-Fi bağlı; Home Assistant API bağlantısı kuruldu.
- Ölçüm döngüsü çalışıyor; yaklaşık 200–203 ms pencere içinde çoğunlukla 70–74 örnek alınıyor.
- Efektif örnekleme hızı gözlenen kesitte yaklaşık 347,1–366,2 sample/s.
- I²C hata sayısı ve dönüşüm timeout sayısı sıfır.
- K_ZMCT116A=0.0 A/V olduğu için akım entity'sinin NAN yayınlaması beklenen davranıştır.

## Gerçek logdan temsilî çıktı
```text
INFO ESPHome 2026.11.3
INFO Successfully connected to esp32-c3-1 @ 192.168.0.83
INFO Successful handshake with esp32-c3-1
[I][app]: ESPHome version 2026.11.3 compiled on 2026-12-13 00:45:34 +0300
[I][app]: ESP32 Chip: ESP32-C3 rev0.4, 1 core(s)
[C][i2c]: SDA Pin: GPIO5
[C][i2c]: SCL Pin: GPIO6
[C][i2c]: Frequency: 100000 Hz
[C][i2c]: Recovery: bus successfully recovered
[C][i2c]: Found device at address 0x48
[I][zmct116a]: VALID N=72 SPS=356.6 window=0.202s raw_min=0.000000V raw_max=0.000000V DC=0.000000V AC_RMS=0.000000V K=0.0000A/V
[S][sensor]: 'ZMCT116A Ham RMS' >> 0.000000 V
[S][sensor]: 'ZMCT116A Akım' >> nan A
[S][sensor]: 'ZMCT116A Olcum Gecerliligi' >> 1
```

## Ölçüm verisinin yorumu
- **Önemli bulgu:** Paylaşılan log kesitindeki ölçüm döngülerinde raw_min=0.000000 V, raw_max=0.000000 V, DC=0.000000 V ve AC_RMS=0.000000 V tekrarlanıyor.
- Bu, firmware'in ADS1115 dönüşüm okumalarından sıfır sayısal değer elde ettiğini gösterir. Ancak yalnız bu logla sensörün bozuk olduğu veya fiziksel sinyalin kesinlikle bulunmadığı söylenemez.
- I²C taramasında 0x48 bulunması, I²C cihazının adres düzeyinde yanıt verdiğini gösterir; analog giriş pinlerinin doğru bağlandığını, ADC dönüşüm verisinin değiştiğini veya CT sinyalinin ADS1115'e ulaştığını kanıtlamaz.
- `VALID` ve `Olcum Gecerliligi=1`, mevcut yazılımın örnek sayısı/hata/timeout/clipping kontrollerinin geçtiğini gösterir. Sinyal varlığı veya akım doğruluğu kontrolü değildir. Sıfır RMS'in geçerli sayılması mevcut yazılım davranışıdır.
- Efektif SPS yaklaşık 350–366 sample/s; 50 Hz için yaklaşık 7,0–7,3 örnek/çevrim. Bu hız önceki düzenle benzer; fakat sıfır veri sorunu çözülmeden katsayı kalibrasyonuna geçilemez.
- ZMCT116A akım katsayısı K=0.0 A/V olarak kalır; ZMCT206-1500 katsayısı aktarılmaz.

## Sonraki teşhis adımları
1. Bu logun alındığı anda primerden gerçekten akım geçip geçmediğini ve test yükünün açık olduğunu kaydet.
2. CT sekonderinin pin 1–2, ölçülmüş 98,60 Ω burden bağlantısını ve pin 3–4'ün boş bırakıldığını enerjisiz durumda doğrula.
3. ADS1115 A0 ve A1'in gerçek kart bağlantılarını, ortak-mod/bias/koruma devresini ve giriş sınırlarını şema üzerinden doğrula. Güvenlik ve giriş sınırları doğrulanmadan şebeke/CT sinyali uygulama.
4. Güvenli ve uygun ölçüm cihazıyla ADS1115 A0-A1 diferansiyel girişinde sinyal olup olmadığını ölç; mümkünse ADC'nin ham signed count değerlerini geçici tanı olarak logla.
5. Kontrollü akım altında ham min/max ve RMS'in sıfırdan ayrıldığını görmeden K hesabı yapma.

## Kabul durumu
- Derleme/firmware üretimi: logda derleme zamanı bulunduğu için başarılı.
- OTA/API runtime bağlantısı: başarılı.
- ESP32-C3 ve I²C/ADS1115 adres keşfi: başarılı.
- ADS1115 analog örneklerinin anlamlı olduğu: doğrulanmadı; mevcut örnekler sıfır.
- ZMCT116A ham RMS ölçüm performansı: doğrulanmadı.
- K kalibrasyonu: yapılmadı; K=0.0 A/V.
- Donanım analog güvenliği: bu logla doğrulanmış değildir.
