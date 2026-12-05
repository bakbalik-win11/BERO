# 2026-12-05 — Bağımsız akım katsayısı testi 0.2 / kod hazırlık kaydı

## Amaç
Akkor ampul verilerinden türetilen sabit K=27.0829 A/V katsayısını, PF/faz/güç algoritmalarından tamamen bağımsız bir akım okuma yazılımında fiziksel olarak doğrulamak.

## Korunan eski kod
Önceki bağımsız çalışma aynen korunmuştur:
- `KOD/AKKOR-AMPUL-KALIBRASYON-0.1/esp32d2.yaml`
- Ön analiz: `RAPOR/2026-12-05-AKKOR-AMPUL-YENI-AKIM-KATSAYISI-ON-ANALIZI.md`

0.1 dosyası değiştirilmemiştir. İçinde 50 Hz gerilim fit, V-I eşleştirmesi ve aktif güç/PF hesapları bulunur. Yeni test bunları kullanmaz.

## Yeni kod
- Sürüm: `AKIM-KATSAYI-TEST-0.2`
- Dosya: `KOD/AKIM-KATSAYI-TEST-0.2/esp32d2.yaml`
- Donanım: ESP32D2 + ADS1115 0x48 + SCT013-030 (30 A / 1 V)
- I2C: GPIO21 SDA, GPIO22 SCL
- ADS1115: A0-A1 diferansiyel, ±2.048 V, 860 SPS single-shot
- Ölçüm: 200 ms örnek penceresi, yaklaşık 1 saniyede bir pencere
- Formül: `Irms(A) = SCT_HAM_RMS(V) × 27.0829`

## Yeni kodun kapsamı
Yalnız SCT ham RMS ve katsayıyla hesaplanan akımı yayınlar. Örnek sayısı, efektif SPS, pencere süresi, I2C hata/timeout ve geçerlilik tanısı da yayınlanır. Gerilim, güç, PF, faz açısı, sinüs fit veya V-I eşleştirmesi yoktur.

## Test sırası
1. ESPHome 2026.11.1 ile derleme.
2. Derleme başarılıysa ESP32D2'ye yükleme ve entity kontrolü.
3. Akkor ampulleri tek tek, kararlı yük koşulunda deneme.
4. Her yükte BERO SCT ham RMS ve BERO katsayılı akım ile PZEM akımını aynı zaman aralığında kaydetme.
5. Ampul serisi doğrulandıktan sonra aynı K katsayısını değiştirmeden LED yüklerinde deneme.
6. Ampul ve LED noktalarını aynı grafikte yük türü etiketleriyle karşılaştırma; LED sapmasını ampul referansına göre raporlama.

## Başarı ölçütü
Önce ampul serisinde 0.2 kodunun çıktısı, daha önce K katsayısını türeten ampul/PZEM noktalarıyla karşılaştırılır. Ardından LED verileri katsayı değiştirilmeden yeni ve bağımsız veri grubu olarak eklenir. Katsayı ampul verisine göre yeniden ayarlanmaz.

## Kod durumu
- Kaynak YAML depoya yazıldı.
- Derleme: henüz yapılmadı.
- Cihaza yükleme: henüz yapılmadı.
- Fiziksel runtime: henüz yapılmadı.
- Gerçek runtime logu bulunmadığından örnek başarılı log veya başarı iddiası eklenmedi.

## Sınırlamalar ve güvenlik
- K=27.0829 A/V, akkor ampul veri grubundan türetilmiş deneysel katsayıdır; LED için doğrulanmış değildir.
- PZEM karşılaştırma referansıdır, laboratuvar standardı değildir.
- ADS1115 A0 ve A1 pinlerinin her birinin mutlak gerilimi GND-VDD sınırları içinde kalmalıdır; diferansiyel PGA ayarı bu sınırı kaldırmaz.
- Fiziksel SCT çıkış/bias bağlantısı mevcut kurulumla aynı tutulmalı; bağlantı değişikliği yapılmadan önce kart üzerindeki gerçek hatlar doğrulanmalıdır.
