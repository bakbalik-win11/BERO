# 2026-12-06 — GND noktası değişimi sonrası ESP32D2 runtime log doğrulaması

## Deney bağlamı
Önceki denemede shield üzerindeki GND bağlantısı kullanılırken ESP32D2 açılış/çalışma kararsızlığı, ADS1115 I2C hataları ve reset/crash kayıtları görülmüştü. Kullanıcı eski GND bağlantısını söküp başka bir GND noktasına bağladıktan sonra cihazın çalıştığını bildirdi ve bu logu gönderdi.

Bu kayıt, yeni GND bağlantısı ile alınan ESPHome API logudur. GND bağlantısının fiziksel kök nedeni kesin olarak kanıtlanmış değildir; ancak önceki ve yeni log arasındaki fark, GND temas/ortak dönüş yolu/referans bağlantısını güçlü şüpheli yapmaktadır.

## Test ortamı
- Cihaz: ESP32D2, ESP32 rev3.1
- ESPHome: 2026.11.2
- Firmware derleme zamanı: 2026-12-06 11:48:14 +0300
- Bağlantı: ESPHome API, 192.168.0.82
- Kod referansı: `KOD/AKIM-KATSAYI-TEST-0.2/esp32d2.yaml`
- Akım ADC: ADS1115 0x48, A0-A1 diferansiyel
- Gerilim ADC: ADS1115 0x49, A0-GND single-ended
- I2C: GPIO21 SDA, GPIO22 SCL
- Akım katsayısı: K=27.0829 A/V (değiştirilmedi)
- Gerilim ölçeği: 1420.4 (değiştirilmedi)

## Ölçüm özeti
Gönderilen logdan ayrıştırılan kayıt sayısı:
- 20 geçerli akım ölçüm satırı
- 19 geçerli gerilim ölçüm satırı

| Parametre | Minimum | Maksimum | Ortalama |
|---|---:|---:|---:|
| SCT RMS | 0.007109 V | 0.007229 V | 0.007163 V |
| Irms (K=27.0829) | 0.1925 A | 0.1958 A | 0.1940 A |
| Akım efektif örnekleme hızı | 548.5 SPS | 551.6 SPS | 550.2 SPS |
| Gerilim ham RMS | 0.161190 V | 0.162882 V | 0.161930 V |
| Gerilim 50 Hz fit RMS | 0.161389 V | 0.162384 V | 0.161796 V |
| BERO Vrms (ölçek 1420.4) | 229.24 V | 230.65 V | 229.82 V |
| Gerilim efektif örnekleme hızı | 543.8 SPS | 547.5 SPS | 546.2 SPS |

Gerilim Vrms oturum standart sapması yaklaşık 0.36 V'tur. Bu değer yalnızca bu kısa log aralığının dağılımını tanımlar; PZEM ile doğruluk karşılaştırması değildir.

Her iki kanalın tüm ölçüm satırlarında:
- I2C_ERR=0
- TIMEOUT=0
- VALID=1

Bu oturumda yeni `Guru Meditation`, `IllegalInstruction`, `assert failed`, `Checksum failed` veya I2C hata satırı bulunmamaktadır.

## Ham log örnekleri

Akım:
```text
[12:02:58.649][I][bero_sct:460]: N=110 T=0.201s SPS=548.5 SCT_RMS=0.007229V K=27.0829A/V Irms=0.1958A I2C_ERR=0 TIMEOUT=0 VALID=1
```

Gerilim:
```text
[12:02:59.042][I][bero_voltage:709]: N=110 T=0.202s SPS=545.4 A0_MIN=1.3250V A0_MAX=1.7990V VRAW=0.161993V VFIT=0.161642V FIT_ERR=0.006223V SCALE=1420.4 Vrms=229.60V I2C_ERR=0 TIMEOUT=0 VALID=1
```

## Önceki crash uyarısının yorumu
Log başlangıcında ESPHome şu kaydı bildiriyor:
- CRASH DETECTED ON PREVIOUS BOOT
- Reason: Abort
- Crashed core: 0
- Adresler farklı bir firmware build'i tarafından yakalanmış.

Ayrıca `Last reset too quick; invoke in 4 restarts` safe-mode uyarısı var. Bunlar önceki açılışa ait crash/reset geçmişidir. Gönderilen mevcut runtime aralığında yeni panic/reset görünmemektedir. Logun sonunda arayüzün gösterdiği "This device crashed on a previous boot" metni de önceki boot crash kaydıyla uyumludur; bu oturumda yeni crash oluştuğunu tek başına göstermez.

## Teknik değerlendirme
1. GND noktası değiştirildikten sonraki kayıtta hem 0x48 akım ADC hem de 0x49 gerilim ADC düzenli örnek üretiyor.
2. Önceki logda gerilim kanalında sürekli I2C_ERR=1 görülürken bu oturumda iki kanalda da I2C_ERR=0 ve TIMEOUT=0.
3. Akım ve gerilim değerleri, örnek sayıları ve efektif örnekleme hızları kısa oturum boyunca dar aralıkta kalıyor.
4. Bu değişim, eski GND bağlantı noktasında kötü temas, ortak dönüş yolu empedansı veya analog referans bağlantısı sorunu olabileceğini düşündürüyor. Kök neden, eski GND noktasına kontrollü geri dönüş testi veya elektriksel ölçüm yapılmadan kesinleştirilmemelidir.
5. Ortak GND referansı korunmalıdır: ESP32, iki ADS1115 ve analog sinyal koşullandırma devresinin referansları elektriksel olarak ortak olmalıdır. GND'yi başka noktaya taşımak, ortak referansı ortadan kaldırmak anlamına gelmemelidir.

## Sonuç ve durum
- **Runtime ölçüm testi: başarılı.** Yeni GND bağlantısı ile 20 akım ve 19 gerilim ölçüm satırının tamamı geçerli.
- **I2C: başarılı.** Her iki ADC için hata ve timeout sıfır.
- **Uzun süreli kararlılık: henüz kanıtlanmadı.** Mevcut kayıt yaklaşık 20 saniyelik ölçüm aralığıdır.
- **Kalibrasyon doğruluğu: bu logla doğrulanmadı.** Aynı zaman aralığında PZEM referans karşılaştırması yoktur.
- **Kod değişikliği: yapılmadı.** `AKIM-KATSAYI-TEST-0.2` ve katsayılar korunmuştur.
- **Flash/OTA temizleme: bu test kapsamında yapılmadı.**

Sonraki testte mevcut GND bağlantısı korunarak daha uzun log alınmalı; ardından PZEM ile eşzamanlı gerilim/akım karşılaştırması yapılmalıdır. Eski GND bağlantısı, enerjili kart üzerinde yeniden denenmemelidir.
