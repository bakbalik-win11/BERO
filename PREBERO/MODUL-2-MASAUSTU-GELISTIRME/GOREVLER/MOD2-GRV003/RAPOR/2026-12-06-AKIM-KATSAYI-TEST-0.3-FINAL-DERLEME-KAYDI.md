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

## Koruma kararı

- MOD2-GRV001 V1.6, AKKOR-AMPUL-KALIBRASYON-0.1 ve önceki 0.3/0.4 deney dosyaları değiştirilmedi.
- Bu dosya kendi sürüm klasöründe ayrı saklandı.
- MOD2-GRV003 ana görevi açık kalır; 5 A/15 A SCT fiziksel testleri ve ZMCT103C araştırması bu kodun derlenmesiyle kapanmış sayılmaz.
