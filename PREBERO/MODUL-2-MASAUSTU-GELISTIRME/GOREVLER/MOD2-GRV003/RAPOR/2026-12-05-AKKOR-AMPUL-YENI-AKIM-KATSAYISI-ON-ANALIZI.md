# 2026-12-05 — Akkor ampul verileriyle yeni SCT akım katsayısı

## Amaç
Yeni bağlantı düzeninde yalnızca kullanıcının akkor ampul olarak tanımladığı yük kayıtlarından, SCT ham RMS gerilimini amper değerine dönüştüren yeni ve bağımsız bir katsayı çıkarmak. MOD2-GRV001 V1.6 K(x) modeli değiştirilmez.

## Veri kapsamı
Home Assistant CSV kayıtlarında sabit yük bölümleri ayrıldı. Her bölümde SCT ham RMS gerilimi ve PZEM akımı medyanları kullanıldı. PZEM karşılaştırma referansıdır; mutlak laboratuvar standardı değildir.

| PZEM güç | SCT ham RMS (V) | PZEM akımı (A) | Kaynak CSV |
|---:|---:|---:|---|
| 42.7 W | 0.006849567 | 0.1870 | history - 2026-12-05T190013.986.csv |
| 42.8 W | 0.006851000 | 0.1870 | history - 2026-12-05T200828.650.csv |
| 60.1 W | 0.009650000 | 0.2640 | history - 2026-12-05T204259.157.csv |
| 103.3 W | 0.016636061 | 0.4525 | history - 2026-12-05T190013.986.csv |
| 108.0 W | 0.017363000 | 0.4725 | history - 2026-12-05T203405.088.csv |
| 153.0 W | 0.024749000 | 0.6690 | history - 2026-12-05T204957.496.csv |
| 209.2 W | 0.033955194 | 0.9200 | history - 2026-12-05T190013.986.csv |
| 380.9 W | 0.061685000 | 1.6690 | history - 2026-12-05T205456.159.csv |

Not: 19:00:13 CSV'si tek bir sabit yük kaydı değildir; 42.7 W, 103.3 W ve 209.2 W kararlı bölümleri ayrı ayrı seçilmiştir. Diğer CSV'ler ilgili sabit yük bölümlerinden alınmıştır.

## Hesaplanan yeni katsayı

Kullanılan model tek katsayılı ve orijinden geçendir:

`Irms(A) = SCT_HAM_RMS(V) × K`

Sekiz nokta için en küçük kareler yöntemiyle:

`K = Σ(Vraw × Ipzem) / Σ(Vraw²) = 27.0829 A/V`

Aynı katsayıyla nokta bazında tahmini akım hataları yaklaşık -%1.00 ile +%0.19 aralığındadır. Sekiz noktanın RMSE değeri yaklaşık 0.00175 A'dır. Bunlar yalnızca bu kayıtların PZEM referansına göre uyum ölçüleridir.

## Yeni kod

- Kod: [AKKOR-AMPUL-KALIBRASYON-0.1/esp32d2.yaml](../KOD/AKKOR-AMPUL-KALIBRASYON-0.1/esp32d2.yaml)
- Kod, RN + SCT ölçüm akışını korur; akım dönüşümünde V1.6 üstel K(x) yerine `current_raw_rms × 27.0829` kullanır.
- V1.6 kaynak YAML'ı değiştirilmemiştir.
- Yeni kod henüz derlenmedi, cihaza yüklenmedi ve fiziksel testten geçmedi. Bu nedenle katsayı ve kod şu aşamada deneysel adaydır.

## 18 W noktası hakkında
Bu raporda kullanılan yeni bağlantı düzenine ait sekiz kararlı bölüm içinde 18 W seviyesinde eşleşmiş SCT ham RMS + PZEM akım noktası bulunmadı. Eski 18 W olarak anılan kayıt aynı bağlantı/ölçüm zinciri olduğu doğrulanmadan modele katılmadı. Bu nokta daha sonra kaynak CSV'si ve bağlantı koşulu doğrulanırsa ayrıca eklenebilir.

## Bağlantı ve beklenti
Kodun temel ölçüm bağlantısı, kaynak RN-SCT-VI-PF-0.3 ile aynıdır:
- ESP32D2 GPIO21 → ADS1115 SDA
- ESP32D2 GPIO22 → ADS1115 SCL
- ESP32D2 3.3 V → ADS1115 VDD
- ESP32D2 GND → ADS1115 GND
- ADS1115 ADDR → GND (0x48)
- SCT → ADS1115 A0–A1 diferansiyel
- RN130024 biaslı gerilim sinyali → ADS1115 A2–GND

Beklenen: 200 ms örnekleme pencerelerinden hesaplanan SCT ham RMS değeri 27.0829 ile çarpılarak amper cinsinden yayınlanır. Aktif güç/PF hesapları mevcut deney kodundaki yöntemle sürer; ampul kalibrasyonu PF doğruluğunu tek başına kanıtlamaz.

## Sonraki doğrulama
1. YAML'ı ESPHome 2026.11.1 ile derle.
2. Derleme başarılıysa aynı ampul kademelerinde kısa fiziksel doğrulama yap.
3. 42–60–100–150–200–380 W civarı noktaları PZEM ile tekrar karşılaştır.
4. Her noktada `SCT Ham RMS`, `Irms`, PZEM akımı, P, PF, N, SPS, I2C hata ve timeout değerlerini kaydet.
5. Katsayı ancak yeni kodun gerçek loglarıyla doğrulandıktan sonra kabul edilir.

## Karar
Yeni bağımsız ampul kalibrasyon kolu açıldı. `K=27.0829 A/V` deneysel aday olarak kodlandı. V1.6 korunur. Derleme, yükleme ve runtime doğrulaması henüz yapılmadı.
