# AKIM-KATSAYI-TEST-0.3-FINAL-ACIKLAMA-REV1 — derleme kaydı

- **Tarih:** 2026-12-06
- **Görev:** MOD2-GRV003
- **Durum:** YAML dosyası kullanıcı tarafından derlendiği teyit edildi; bu sürüm derlenmiş final olarak arşivlendi.
- **Kod:** [esp32d2.yaml](../KOD/AKIM-KATSAYI-TEST-0.3-FINAL-ACIKLAMA-REV1/esp32d2.yaml)
- **Kaynak dosya:** Kullanıcının onayladığı `BERO_MOD2-GRV003_esp32d2_ACIKLAMA_REV1.yaml` (716 satır).
- **Değişiklik kapsamı:** Önceki sürümden yalnızca açıklama/yorum metinleri düzenlendi. C++ hesaplama mantığına müdahale edilmedi. Lambda içindeki açıklama, 50 Hz fit katsayılarının güç hesabında da kullanıldığını doğru ifade edecek şekilde düzeltildi.
- **Derleme kanıtı:** Kullanıcı bu final dosyanın derlendiğini bildirdi. Bu kayıtta ham ESPHome build logu veya ekran görüntüsü paylaşılmadığından derleme çıktısı uydurulmamıştır; ESPHome/ESP-IDF sürümü ve bellek raporu bu teyit için ayrıca doğrulanmış değildir.
- **Runtime kanıtı:** Bu teyit yalnız derlemeyi kapsar. Bu sürüm için yeni cihaz yükleme/runtime logu veya yeni fiziksel ölçüm sonucu bu kayıtla doğrulanmış sayılmaz.

## Dosyanın teknik kapsamı

- ESP32D2 + iki ADS1115.
- Akım ADC: 0x48, A0-A1 diferansiyel; SCT013-030; 200 ms pencere; 860 SPS single-shot.
- Gerilim ADC: 0x49, A0-GND; 50 Hz sinüs fit'i; başlangıç gerilim ölçeği 1420.4 ve Home Assistant üzerinden ayarlanabilir.
- Akım katsayısı: 27.0829 A/V; akkor ampul veri setinden türetilmiş deneysel katsayı.
- +78.96° faz düzeltmesi deneysel adaydır; evrensel faz kalibrasyonu olarak kabul edilmez.
- Güç ve PF hesabında zaman damgalı gerilim-akım eşleştirmesi kullanılır.
- Görünür güç 5 VA altındaysa Irms, W ve VA sıfırlanır; ana PF=0 ve PF_VALID=0 olur. PF=0 burada gerçek PF ölçümü değil, boşta durum göstergesidir. Ham SCT RMS ve gerilim ölçümü tanı için korunur.
- PZEM firmware tarafından okunmaz; Home Assistant tarafında karşılaştırma referansıdır.

## Log biçimi ve yorum

Aşağıdaki satır YAML içindeki `ESP_LOGI` çağrısının beklenen biçimidir; **gerçek cihaz logu değildir**:

```text
N=<sample_count> SPS=<sample_rate> Vrms=<voltage_rms>V Irms=<current_a>A Pphase=<phase_corrected_W>W Praw=<raw_W>W S=<VA>VA PFphase=<phase_corrected_PF> PFraw=<raw_PF> PF_VALID=<0|1>
```

- `N`: eşleştirilmiş örnek sayısı.
- `SPS`: ölçüm penceresindeki efektif örnekleme hızı.
- `Vrms`: gerilim fit'inden ve ölçek katsayısından elde edilen gerilim.
- `Irms`: katsayı uygulanmış akım; boşta koşulunda sıfırlanır.
- `Pphase`: +78.96° deneysel faz adayı uygulanmış aktif güç.
- `Praw`: faz düzeltmesi uygulanmamış aktif güç tanısı.
- `S`: görünür güç.
- `PFphase`: faz adayıyla hesaplanan PF; boşta değilken geçerlilik koşullarını sağlamalıdır.
- `PFraw`: ham fazsız PF tanısı.
- `PF_VALID`: PF'nin geçerli ölçüm olarak kabul edilip edilmediği. Boşta durumda 0 olması beklenir.

**Kayıt disiplini:** Ham build logu ve runtime logu geldiğinde bu rapora ayrı ayrı eklenmelidir. Şablon satır gerçek ölçüm kanıtı yerine kullanılamaz.



## Gerçek cihaz logu — 2026-12-06 14:29:21–14:37:47 TSİ

**Kaynak:** Kullanıcının yüklediği `Yapıştırılan metin(20261206-113753).txt`. 3.556 satır / 243.119 karakter. Ham dosya: [ESP32D2 OTA logu](../LOG/2026-12-06-ESP32D2-REV1-OTA-LOG.txt).

### Derleme ve bağlantı kanıtı

- ESPHome **2026.11.2**.
- Firmware derleme zamanı: **2026-12-06 14:28:37 +0300**.
- Cihaz: **ESP32 rev3.1**, 2 çekirdek.
- API bağlantısı ve handshake başarılı; ölçüm satırları kayıt boyunca devam ediyor.

### Ölçüm özeti — boşta kaydı

506 adet `bero_power` ölçüm satırı incelendi.

| Alan | Sonuç |
|---|---:|
| Kayıt süresi | 8 dk 25 sn (14:29:22–14:37:47) |
| Örnek sayısı N | 54–55, ortalama 54.91 |
| Efektif SPS | 265.7–272.2, ortalama 271.22 |
| Vrms | min 227.11 V / maks 233.23 V |
| Vrms ortalaması | 230.28 V |
| Vrms medyanı | 230.33 V |
| Irms | 506/506 kayıtta 0.0000 A |
| Pphase / Praw / VA | 506/506 kayıtta 0.00 |
| Yayımlanan HA PF | 0.000 |
| PF_VALID | 506/506 kayıtta 0 |

### Yorum ve önceki testlerle birlikte değerlendirme

- Bu log **boşta davranışın runtime doğrulamasıdır**: yayımlanan Irms, aktif güç, görünür güç ve ana PF sıfır; PF_VALID=0.
- Log satırındaki `PFphase` alanı 405 kayıtta `nan` görünürken HA ana PF sensörü 0.000 yayınlıyor. Bunlar aynı alan değildir: PFphase ara/hesaplanan tanı alanıdır; kullanıcıya yayımlanan ana PF ve geçerlilik bayrağı ayrı değerlendirilmelidir. Bu kayıtta ana PF'nin 0 olması ve PF_VALID=0 beklenen boşta davranışıdır.
- Gerilim ölçümü çalışıyor; ortalama 230.28 V. Örnekleme döngüsü ortalama N=54.91 ve SPS=271.22 ile devam etmiş.
- **Bu logun boşta olması, yük altında testlerin yapılmadığı anlamına gelmez.** Yük altı testleri 13:47–13:59 HA geçmişiyle daha önce tamamlandı ve [78.96° final test raporunda](2026-12-06-BERO-FINAL-TEST-78-96-FAZ-SONUCLARI.md) 64 eşleşik aktif güç noktası, 71 gerilim, 44 akım ve 18 PF karşılaştırması olarak kayıtlıdır. O testin kabul sonuçları geçerliliğini korur.
- Ayrıca 0.4 boşta PF davranışı raporunda ana PF=0 ve PF_VALID=0 no-load sentinel davranışı olarak açıklanmıştır. Bu yeni OTA logu, ana PF'nin boşta 0 yayınlandığını gerçek runtime kaydıyla destekler.
- Dolayısıyla bu log, yük testi yerine geçmez; daha önce tamamlanan yük testlerini de geçersiz kılmaz. İki kayıt farklı test amaçlarını doğrular: yük altında ölçüm performansı ve boşta sıfırlama davranışı.

### Uyarılar

- Üç ESPHome uyarısı optimizasyon önerisidir: `flash_chip: generic`, `minimum_chip_revision: "3.1"`, `sram1_as_iram: true`.
- 14:29:23.538'de `esphome-device-builder` bağlantısında `CONNECTION_CLOSED errno=128` görülmüş; cihazın API bağlantısı başarılı olmuş ve ölçüm logları devam etmiştir.

### Sonuç

**Bu kayıt, boşta Irms/W/VA/PF=0 ve PF_VALID=0 davranışını doğrulayan runtime kanıtıdır.** Yük altındaki ölçüm testleri daha önce tamamlanmış ve 78.96° final raporunda belgelenmiştir. Bu nedenle “yük altında testler henüz yapılmadı” şeklinde yorumlanmamalıdır.

## Koruma kararı

- MOD2-GRV001 V1.6, AKKOR-AMPUL-KALIBRASYON-0.1 ve önceki 0.3/0.4 deney dosyaları değiştirilmedi.
- Bu dosya kendi sürüm klasöründe ayrı saklandı.
- MOD2-GRV003 ana görevi açık kalır; 5 A/15 A SCT fiziksel testleri ve ZMCT103C araştırması bu kodun derlenmesiyle kapanmış sayılmaz.
