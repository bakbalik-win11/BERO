# ZMCT206-1500 — PZEM ve SCT ile son doğrulama / deney kapanışı

- **Tarih:** 2026-12-13
- **Kaynak CSV:** `history - 2026-12-13T011736.929.csv`
- **CSV satır sayısı:** 2.650.
- **Yerel zaman aralığı:** 2026-12-13 01:13:00–01:17:35 (Europe/Istanbul).
- **Sensör:** ZMCT206-1500; nominal 75 Ω burden, kullanıcı ölçümü 73,80 Ω.
- **Ölçüm platformu:** ESP32-C3 rev0.4 + ADS1115 0x48; SDA GPIO5, SCL GPIO6, 100 kHz; A0-A1 diferansiyel.
- **Karar:** Kullanıcının kabulüyle ZMCT206-1500 sensör deneyi tamamlandı ve bu sensör bu ölçüm düzeninde **OK** olarak işaretlendi. Kabul edilen firmware katsayısı **25,47 A/V**'dir.

## Veri içeriği ve işleme yöntemi

CSV'de 272 ZMCT ham RMS ve 272 ZMCT akım kaydı, 27 PZEM akım güncellemesi ve 244 SCT akım kaydı bulunmaktadır.

1. ZMCT RMS zamanları referans alındı.
2. SCT akımıyla en fazla 600 ms fark içindeki en yakın kayıt eşleştirildi.
3. PZEM akım ve güç serilerinde son bilinen değer, en fazla 7 saniyelik süre için ileri taşındı.
4. Yük geçişleri dışarıda tutularak üç kararlı aralık analiz edildi.
5. Düşük/orta/yüksek yük aralıklarının birleşik PZEM+SCT referans akımı ile ZMCT RMS arasındaki katsayısı, orijinden geçen en küçük kareler yöntemiyle hesaplandı.

## Kararlı yük aralıkları

| Yük bölümü | ZMCT–SCT–PZEM eşleşmesi | PZEM akım medyanı | SCT akım medyanı | ZMCT RMS medyanı |
|---|---:|---:|---:|---:|
| Düşük, yaklaşık 8,4–9,0 W | 22 | 0,055 A | 0,05716 A | 0,002207 V |
| Orta, yaklaşık 46,6–47,2 W | 27 | 0,207 A | 0,20566 A | 0,008219 V |
| Yüksek, yaklaşık 1.586–1.591 W | 21 | 6,998 A | 7,02037 A | 0,275471 V |
| **Toplam** | **70** |  |  |  |

Kısa süreli 3,86 A geçiş bölümü kararlı kabul edilmedi: SCT akım serisinin saçılması yüksekti ve bu bölüm kalibrasyon setine alınmadı. Yük geçişleri de kararlı yük noktası olarak kullanılmadı.

## Katsayı hesabı

70 kararlı eşleşmiş nokta üzerinden:

- PZEM referansına göre orijinden geçen en küçük kareler katsayısı: **25,39846 A/V**.
- SCT referansına göre orijinden geçen en küçük kareler katsayısı: **25,47747 A/V**.
- PZEM ve SCT akımlarının eşit ağırlıklı ortalamasına göre birleşik katsayı: **25,43797 A/V**.
- Birleşik sonuç iki ondalığa yuvarlandığında: **25,44 A/V**.
- Önceki kalibrasyon kararı olan **25,47 A/V**, yeni birleşik regresyon sonucundan yaklaşık **%0,13** farklıdır.

### Firmware katsayısının çalışma doğrulaması

CSV'deki ZMCT Akım ve ZMCT Ham RMS serileri 150 ms zaman toleransıyla eşleştirildi:

- Eşleşme: **271 çift**.
- Akım / ham RMS oranı medyanı: **25,469999 A/V**.
- Oran minimum/maksimum: yuvarlama hassasiyetinde 25,47 A/V.

Bu kontrol firmware'in 25,47 A/V katsayısını uyguladığını doğrular; tek başına bağımsız kalibrasyon değildir. Bağımsız kontrol, yukarıdaki PZEM/SCT regresyonudur.

## Son karar

- **Kabul edilen katsayı:** `K_ZMCT206_1500_A_PER_V = 25.47f`.
- Yeni CSV, bu katsayıyla çalışan firmware çıktısını doğrulamış ve PZEM/SCT referanslarına yakınlık göstermiştir.
- Katsayı değiştirilmedi; 25,47 A/V korundu.
- ADS1115 okuma, 200 ms ölçüm penceresi, DC çıkarma ve AC RMS hesaplama algoritması değiştirilmedi.
- Bu kabul; ZMCT206-1500, 73,80 Ω burden ve kullanılan analog ön uç/ADS1115 düzeni içindir. Başka CT modeline veya farklı analog devreye taşınmaz.
- Bu deney kapanışı, ölçümün tüm dalga şekilleri/koşulları için laboratuvar sertifikasyonu veya nominal aralık dışında doğruluk garantisi değildir.

## Firmware ve kayıtlar

- Deney kodu: [ZMCT206-1500 ESP32-C3 test YAML](../KOD/ZMCT206-1500-ESP32-C3-TEST-0.1/esp32-c3-1.yaml).
- Donanım arşivindeki kod kopyası: [ZMCT206-1500 donanım YAML](../../../../DONANIM/ZMCT206-1500/KOD/esp32-c3-1.yaml).
- Donanım kaydı: [ZMCT206-1500 README](../../../../DONANIM/ZMCT206-1500/README.md).

## MOD2-GRV003 güncel açık deneyler

Kullanıcının 2026-12-13 tarihli kapsam teyidine göre MOD2-GRV003 içinde açık kalan deney işleri yalnızca:

1. SCT013 100 A / 1 V sensörün 390 Ω direnç modifikasyonuyla 5–6 A / 1 V hedefi için test edilmesi.
2. İkinci SCT013 100 A / 1 V sensörün 120 Ω direnç modifikasyonuyla 15 A / 1 V hedefi için test edilmesi.

ZMCT206-1500 deneyi bu iki açık işten biri değildir; tamamlandı ve OK olarak arşivlendi.
