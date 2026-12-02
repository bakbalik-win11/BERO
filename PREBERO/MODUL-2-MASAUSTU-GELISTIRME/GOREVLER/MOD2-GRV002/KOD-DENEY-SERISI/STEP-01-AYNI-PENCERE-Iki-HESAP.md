# STEP-01 — Aynı pencerede iki güç/PF hesabı: history (83)

- **Proje:** PREBERO / MOD2-GRV002
- **Adım:** STEP-01-AYNI-PENCERE-Iki-HESAP
- **Kod sürümü:** RN-SCT-VI-PF-0.4-STEP01
- **Yük:** Kullanıcı beyanına göre sabit 100 W akkor ampul
- **ESPHome cihazı:** esp32d2 / ESP32D2
- **PZEM rolü:** Yardımcı karşılaştırma referansı; BERO hesabına girdi değildir
- **Kaynak:** history (83) CSV özeti ve daha önce paylaşılan STEP-01 OTA ön logu
- **Durum:** Kullanıcı bildirimine göre ESPHome'da derlendi ve OTA ile çalıştı; 160 BERO penceresi üretildi. Ölçüm doğruluğu kabul edilmedi.

## Deney sorusu

Aynı ADC penceresi ve aynı akım örnekleriyle 50 Hz sinüs-fit eşleştirmesi ile komşu ham gerilim örneği ortalaması farklı aktif güç/PF sonuçları üretiyor mu?

## Kodun iki hesabı

**Kol A — 50 Hz sinüs-fit:** Ham RN gerilim örneklerine uydurulan 50 Hz model, her akım örneğinin zamanında değerlendirilir.

**Kol B — komşu örnek:** Her akım örneği için onu çevreleyen iki ham gerilim örneğinin aritmetik ortalaması kullanılır. Bu işlem zaman-ağırlıklı enterpolasyon değildir.

Her iki kol aynı ölçüm penceresini, aynı Irms'i, aynı Vrms'i, aynı gerilim ölçeğini ve aynı SCT K(x) modelini kullanır. PZEM verisi hesaplamaya girmez. PF trim uygulanmaz.

## PZEM kaydının kapsamı

history (83)'te PZEM akım, aktif güç ve PF için yalnızca birer kayıt vardır. Üçü de ilk BERO örnek penceresiyle aynı zaman damgasındadır: **2026-12-02 16:05:00 UTC**.

| PZEM metriği | İlk ve tek kayıt |
|---|---:|
| Akım | 0,474 A |
| Aktif güç | 110,6 W |
| PF | 1,00 |
| Gerilim | unavailable |
| Frekans | unavailable |

Bu değerler çok dakikalık PZEM zaman serisi değildir. Sabit yük beyanıyla birlikte yalnızca yardımcı eşzamanlı referans noktası olarak kullanılır.

## BERO uzun kayıt — 160 pencere

Pencere aralığı: **2026-12-02 16:05:00–16:07:38 UTC**. Aşağıdaki güç ve PF değerleri BERO pencerelerinin medyanı ve aralığıdır.

| Metrik | 50 Hz sinüs-fit | Komşu örnek ortalaması |
|---|---:|---:|
| Aktif güç medyanı | **24,73 W** | **20,51 W** |
| Aktif güç aralığı | 20,72–27,46 W | 17,67–22,85 W |
| PF medyanı | **0,209** | **0,173** |
| PF aralığı | 0,178–0,232 | 0,152–0,193 |

Ortak BERO değerleri: Vrms medyanı **230,43 V** (227,82–231,72 V); Irms medyanı **0,5126 A** (0,5074–0,5202 A); görünür güç medyanı **118,10 VA** (116,09–120,17 VA); sinüs-fit hata RMS medyanı **0,00289 V**; eşleşmiş örnek hızı medyanı **265,28 çift/s**; pencere süresi medyanı **0,2033 s**.

## Aynı zaman damgasındaki ilk pencere

| Metrik | PZEM | BERO 50 Hz-fit | BERO komşu örnek |
|---|---:|---:|---:|
| Akım | 0,474 A | 0,512 A | Ortak Irms: 0,512 A |
| Aktif güç | 110,6 W | 25,35 W | 21,15 W |
| PF | 1,00 | 0,214 | 0,179 |
| Gerilim | unavailable | 231,23 V | Ortak Vrms: 231,23 V |

Bu tek PZEM noktası, PF zaman serisi karşılaştırması değildir. BERO uzun kayıt medyanlarını PZEM'in tek örneğiyle aynı istatistikmiş gibi karşılaştırmamak gerekir.

## Sonuç ve yorum

1. İki hesap yolu aynı pencerelerde çalışmıştır. 50 Hz-fit medyanı komşu örnek kolundan **4,22 W** ve **0,036 PF** daha yüksektir.
2. Komşu örnek ortalaması güç/PF'yi düşürmüş ve PZEM referansına yaklaştırmamıştır. Bu nedenle komşu örnek yolu varsayılan hesap yöntemi yapılmayacaktır.
3. Aynı anda alınmış ilk BERO değerlerinde dahi aktif güç 25,35 W / 21,15 W iken PZEM 110,6 W'tır. İki yöntem de belirgin biçimde düşüktür.
4. BERO Irms medyanı, tek PZEM akım kaydından yaklaşık **%8,1** yüksektir. Bu fark, aktif güç/PF sapmasının büyüklüğünü tek başına açıklamaz.
5. BERO Vrms medyanı 230,43 V'tur; history (83)'te PZEM gerilimi unavailable olduğundan bu dosyadan gerilim karşılaştırması yapılamaz. history (82)'deki farklı zamanlı PZEM gerilimi bu deneyin referansı olarak kullanılmaz.
6. Eşleşmiş örnek hızı ve pencere süresi tutarlı görünür; bu, ADC'nin gerçek örnekleme anlarının veya iki kanalın faz ilişkisinin doğru bilindiğini kanıtlamaz.

### Hata/timeout durumu

history (83)'te I2C hata, timeout ve ölçüm geçerlilik alanı yalnızca bir durum kaydı içerir; uzun dönem sayaç sonucu çıkarılamaz. STEP-01 OTA ön logunda 25 örneğin tamamında I2C hata ve dönüşüm timeout sayısı sıfır olarak bildirilmiştir. Bu, haberleşme/çalışma kontrolüdür; PF doğruluğunu kanıtlamaz.

## STEP-01 kararı

- 50 Hz-fit, iki yöntem arasında PZEM'in tek eşzamanlı güç referansına daha yakın sonuç vermiştir; ancak 24,73 W medyan ve ilk penceredeki 25,35 W hâlâ 110,6 W'tan çok düşüktür.
- Komşu örnek kolu daha düşük sonuç verdiğinden varsayılan yapılmaz.
- BERO akım K(x) modeli, RN gerilim ölçeği ve PF hesabına trim eklenmez.
- Kök neden ilan edilmez. Örnekleme zamanlarının gerçek ADC ölçüm anını temsil etmesi ve SCT analog faz/dalga biçimi davranışı hâlâ açık sorulardır.

## Sonraki adım

Önce STEP-02 ile sabit yükte PZEM'in gerilim, akım, aktif güç ve PF kayıtlarının birkaç dakika boyunca Home Assistant geçmişinde gerçekten bulunduğu doğrulanır. Bu sağlanmadan yeni BERO algoritma değişikliği yapılmaz. Ardından STEP-03'te ADS1115 dönüşüm başlangıcı, hazır olma ve sonuç okuma zamanları görünür hâle getirilerek V-I zaman ilişkisi incelenir.

## Dosya ve kanıt durumu

- [STEP-01 YAML](STEP-01-AYNI-PENCERE-Iki-HESAP.yaml)
- history (83) ölçüm özeti bu rapora kullanıcı tarafından sağlanmıştır.
- history (83) ham CSV dosyası ve STEP-01 OTA ön logunun bağımsız dosyası bu güncellemede repo'ya eklenmemiştir; ham dosyalar erişilebilir olduğunda değişmeden LOG klasörüne alınmalıdır.
- YAML ESPHome'da derlenip OTA ile çalıştırılmıştır (kullanıcı bildirimi); bu rapor fiziksel PF doğruluğunu onaylamaz.
