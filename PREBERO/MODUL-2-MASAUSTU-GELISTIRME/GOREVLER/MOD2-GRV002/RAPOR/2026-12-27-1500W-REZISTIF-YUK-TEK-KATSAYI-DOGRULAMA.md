# 1500 W rezistif test yükü — tek katsayılı akım eşlemesi

- **Tarih:** 2026-12-27
- **Test yükü kimliği:** `BERO-HW-LOAD-INC-008`
- **Yük:** Elektronik devresi bulunmayan, doğrudan rezistif 1500 W sınıfı cihaz
- **Kullanıcı bildirimi:** Yaklaşık 7 A çalışma akımı
- **Kaynak:** `history - 2026-12-27T203946.754.csv` (1.087 satır; `entity_id,state,last_changed`)
- **Karşılaştırma:** ESP32D2 BERO akım ölçümü ↔ PZEM-REF-WROOM-01 akım referansı

## 1. Kararlı pencereler

Yük geçişleri regresyona alınmadı. İki kararlı bölüm kullanıldı:

| Bölüm | Yerel zaman (Europe/Istanbul) | PZEM örneği | BERO ESP32D2 örneği |
|---|---|---:|---:|
| Düşük akım | 23:15:00–23:15:30 | 7 | 31 |
| Yüksek akım | 23:15:36–23:16:06 | 5 | 30 |

| Kararlı bölüm | PZEM akım ortalaması | BERO ESP32D2 akım ortalaması |
|---|---:|---:|
| Düşük | 0,0444286 A | 0,0431785 A |
| Yüksek | 6,9854000 A | 6,9485642 A |

BERO kanalı: `sensor.esp32d2_bero_irms_katsayi_5_3831`  
PZEM kanalı: `sensor.bero_modul_3_wroom_bero_pzem_akim`

## 2. Tek katsayılı doğrusal model

İki kararlı çalışma noktasının ortalamaları kullanılarak, sabit terimi olmayan tek çarpanlı en küçük kareler katsayısı hesaplandı:

```
K = Σ(I_BERO × I_PZEM) / Σ(I_BERO²)
K = 1,005302
```

**Tek denklem:**

```
I_BERO_düzeltilmiş = I_BERO × 1,0053
```

Bu denklem, bu kayıtta gözlenen yaklaşık **0,04–6,96 A BERO ölçüm aralığı** için tek katsayılı düzeltme adayıdır. Parçalı katsayı veya ayrı düşük/yüksek akım katsayısı kullanılmamıştır.

## 3. Yorum ve sınırlar

- Düşük kararlı noktada BERO ortalaması 0,0431785 A, PZEM ortalaması 0,0444286 A'dır.
- Yüksek kararlı noktada BERO ortalaması 6,9485642 A, PZEM ortalaması 6,9854000 A'dır.
- Bulunan katsayı küçük bir genlik düzeltmesidir; BERO ölçümünü PZEM referansına yaklaştırmak için hesaplanmıştır.
- PZEM bu deneyde karşılaştırma referansıdır; mutlak laboratuvar standardı değildir.
- PZEM ve BERO örnekleme/yayın sayıları farklıdır. Bu nedenle regresyon, eşzamanlı örnek bazlı bir kalibrasyon sertifikasyonu değildir; iki kararlı pencerenin ortalamalarına dayalı tek çarpanlı modeldir.
- Ara akım seviyesinde bağımsız bir kararlı yük noktası bu CSV'de bulunmadığından, 0,04–6,96 A aralığının tamamında doğrusallık henüz doğrulanmış değildir.
- ZMCT206-1500 ayrı ölçüm kanalıdır; bu denklem ZMCT206-1500 firmware katsayısı 25,47 A/V'yi değiştirmez.
- **Firmware'e uygulanmadı.** Bu kayıt, deneysel tek katsayı adayını belgeler. Mevcut firmware ve M2-REF-01 referansı değiştirilmemiştir.

## 4. Aynı kayıttaki yükün elektriksel gözlemi

Yükün yüksek kararlı penceresinde:
- PZEM gerilim ortalaması: yaklaşık 226,08 V
- PZEM aktif güç ortalaması: yaklaşık 1.579,3 W
- BERO ESP32D2 aktif güç ortalaması: yaklaşık 1.566,7 W
- BERO ESP32D2 akım ortalaması: yaklaşık 6,9486 A
- ZMCT206-1500 akım ortalaması: yaklaşık 7,1137 A

1500 W ürün bilgisi nominal sınıf bilgisidir; ölçülen aktif güç yerine kullanılmaz. Ölçümde yaklaşık 1,58 kW görülmüştür.

## 5. Sonuç

1500 W sınıfı doğrudan rezistif yük, BERO masaüstü yük envanterine yeni yüksek akım test noktası olarak eklenmiştir. ESP32D2 akım kanalı için tek katsayılı aday **1,0053** ve denklem **I_düzeltilmiş = I_BERO × 1,0053** olarak kaydedilmiştir. Katsayı firmware'e yazılmamış ve genel aralık doğruluğu iddiası yapılmamıştır.

Ham kaynak dosya bu raporun üretiminde kullanılmıştır; GitHub'a bu commit kapsamında ham CSV değil, ölçüm özeti ve türetilmiş kararlı nokta sonuçları kaydedilmiştir.
