# SCT013 17.47 A/V – İkinci CSV Çoklu Yük Analizi

- Tarih: 2026-12-28
- Kaynak: `history - 2026-12-28T201355.270.csv`
- Deney: MOD2-GRV003 / SCT013 5A-1V
- Sonuç: geçici katsayı adayı **17.47 A/V**
- İlgili firmware: `esp32d2-GECICI-K17_47-A_V.yaml`

## Yöntem

CSV'de PZEM akım sensörünün medyan kayıt aralığı yaklaşık 5.02 saniye; ESP32D2 SCT akım ve ham RMS kayıtlarının medyan aralığı yaklaşık 1.00 saniyedir. PZEM'in gecikmeli/ortalama davranışı dikkate alınarak yük geçişleri kalibrasyon hesabına alınmadı. Kararlı yük aralıklarında PZEM akım ortalaması, SCT ham RMS gerilim ortalamasıyla karşılaştırıldı.

Her aralık için:

`K_i = Ortalama(PZEM_A) / Ortalama(SCT_Ham_RMS_V)`

Sekiz aralık ortalamasına sıfır ofsetli en küçük kareler uygulandı:

`K = Σ(V_i × I_i) / Σ(V_i²) = 17.4657 A/V`

Firmware için iki ondalıkla **17.47 A/V** kullanıldı.

## Kararlı aralıklar

Tüm zamanlar UTC'dir.

| Aralık | PZEM örnek | PZEM ort. (A) | SCT ort. (A, eski 17.62) | Ham RMS ort. (V) | K_i (A/V) |
|---|---:|---:|---:|---:|---:|
| 16:49:45–16:51:15 | 4 | 0.19200 | 0.19255 | 0.010928 | 17.5699 |
| 16:53:15–16:54:45 | 4 | 0.11000 | 0.10958 | 0.006219 | 17.6878 |
| 16:56:10–16:57:15 | 8 | 0.47100 | 0.47328 | 0.026860 | 17.5351 |
| 16:58:10–17:02:15 | 29 | 1.13431 | 1.14077 | 0.064743 | 17.5202 |
| 17:03:05–17:04:50 | 17 | 1.34971 | 1.35724 | 0.077028 | 17.5222 |
| 17:05:35–17:06:15 | 3 | 0.69900 | 0.69853 | 0.039644 | 17.6319 |
| 17:08:35–17:09:55 | 2 | 0.15150 | 0.15202 | 0.008628 | 17.5596 |
| 17:10:35–17:12:05 | 16 | 6.90025 | 6.96350 | 0.395204 | 17.4600 |

## Yorum

- Sekiz kararlı aralıktaki tek tek katsayı oranları yaklaşık 17.46–17.69 A/V aralığındadır.
- Oranların medyanı yaklaşık 17.55 A/V'dir.
- Sıfır ofsetli regresyon 17.4657 A/V verir. Yüksek akım aralığı regresyonda daha fazla ağırlık taşır; bu nedenle 17.47 A/V seçildi.
- Eski 17.62 A/V katsayısı, 6.9 A seviyesinde SCT ortalamasını PZEM ortalamasından yaklaşık %0.92 yüksek gösteriyordu. 17.47 A/V bu sapmayı azaltır.
- PZEM laboratuvar standardı değildir ve örnekleme sıklığı SCT'den düşüktür. Bu nedenle sonuç geçici çoklu-yük katsayısıdır; 15 A tam ölçek doğrulaması veya bağımsız kalibrasyon sertifikası değildir.
- PZEM gecikmesi yüzünden yük geçiş örnekleri katsayı hesabına katılmamıştır.

## Firmware değişikliği

Yeni ayrı YAML dosyası:

`KOD/SCT013-5A-1V-KALIBRASYON-TEST-0.1/esp32d2-GECICI-K17_47-A_V.yaml`

- `CURRENT_COEFFICIENT_A_PER_V = 17.47f`
- Home Assistant adı: `BERO SCT013 Akim (Gecici 17.47 A/V)`
- Ham RMS sensörü dışarıya açık/diagnostic olarak korunur.
- Log satırına ham RMS ve kullanılan katsayı eklenmiştir: `SCTraw=...V K=...A/V`
- Önceki 17.62 A/V YAML ve orijinal 5A masaüstü dosyası değiştirilmemiştir.

## Log doğrulama

Bu revizyon için gerçek cihaz logu henüz alınmadı. Beklenen log biçimi aşağıdaki gibidir; bu bir örnek şablondur, gerçek ölçüm çıktısı değildir:

```text
[INFO] [bero_power] N=<n> SPS=<rate> SCTraw=<rms_v>V K=17.47A/V Vrms=<vrms>V Irms=<amps>A ...
```

Derleme, OTA yükleme ve fiziksel doğrulama tamamlandığında gerçek log örneği ve yorum bu rapora eklenmelidir.

## Durum

- [x] İkinci CSV analiz edildi.
- [x] Kararlı aralıklar seçildi; geçişler dışarıda bırakıldı.
- [x] Çoklu yük katsayısı hesaplandı.
- [x] Ayrı YAML kopyası oluşturuldu.
- [ ] ESPHome derlemesi
- [ ] OTA yükleme
- [ ] Cihaz üzeri kararlı yük testi
- [ ] 15 A aralığına yönelik doğrulama
