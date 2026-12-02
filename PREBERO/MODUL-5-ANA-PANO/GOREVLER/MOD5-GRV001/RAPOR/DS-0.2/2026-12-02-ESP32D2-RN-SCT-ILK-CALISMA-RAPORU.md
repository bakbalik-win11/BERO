# MOD5-GRV001 — ESP32D2 RN + SCT DS-0.2 runtime ve gerilim kararlılığı değerlendirmesi

- **Tarih:** 2026-12-02
- **Firmware/YAML:** DS-0.2 — `esp32d2.yaml`
- **Fiziksel cihaz kimliği:** ESPHome `name: esp32d2`, `friendly_name: ESP32D2`
- **Durum:** **İki kanal runtime döngüsü çalıştı; gerilim kararlılığı, akım kalibrasyonu ve PF/güç doğrulanmadı.**
- **Kaynak kod:** [DS-0.2 YAML](../../KOD/DS-0.2/esp32d2.yaml)
- **Log örneği:** [Runtime log kesiti](../../LOG/DS-0.2/2026-12-02-ESP32D2-RN-SCT-RUNTIME-ORNEGI.txt)

## 1. Amaç ve donanım bağlantıları

ESP32D2 üzerinde tek ADS1115 (I2C 0x48) ile iki kanalı ardışık okumak:
- RN130024 analog ön uçtaki biaslı AC+DC düğümü → ADS1115 A2-GND, PGA ±2.048 V.
- SCT013 30 A / 1 V çıkışı → ADS1115 A0-A1 diferansiyel, PGA ±2.048 V.
- ESP32 GPIO21 → SDA; GPIO22 → SCL; ADS1115 ADDR → GND; ortak düşük gerilim GND.

ADS1115 MUX kanalları eşzamanlı değildir. Her iki kanal tek cihazda sırayla okunur.

## 2. Runtime logundan gözlenenler

04:41:21.952 ile 04:45:18.956 arasında **238 ölçüm penceresi** kaydedilmiştir. Her pencere yaklaşık 200 ms sürer ve sonuç yaklaşık saniyede bir yayımlanır.

| Gözlem | Pencere sayısı | Sonuç |
|---|---:|---|
| İlk yüksüz bölüm, SCT ham RMS sıfır | 155 | `I_OK=1` olsa da akım sinyali yok |
| Yük seviyesi 1 | 45 | Ham SCT RMS ortalaması 0.016958 V; mevcut yazılım akım çıktısı ortalaması 0.510 A |
| Yük seviyesi 2 | 37 | Ham SCT RMS ortalaması 0.026554 V; mevcut yazılım akım çıktısı ortalaması 0.776 A |
| Geçersiz pencere | 1 | 3 I2C hatası; iki kanal da NaN/invalid |

Kanal başına efektif örnekleme yaklaşık **212–244 sample/s** aralığındadır. 200 ms pencerede tipik olarak yaklaşık 47 örnek alınır. 50 Hz için bu yaklaşık **4.7 örnek/periyot** eder.

Yük eklendikten sonra SCT kanalında iki ayrı sıfır-olmayan ölçüm seviyesi görülmesi, akım girişinin artık sinyal yakaladığını gösterir. Ancak bunların PZEM'e göre doğru amper olduğu anlamına gelmez.

### 2.1 Geçici I2C olayı

04:44:41.957 penceresinde `I2C_ERR=3`, `V_OK=0` ve `I_OK=0` oluşmuştur. Bir sonraki 04:44:42.954 penceresinde hata sıfırlanmış ve iki kanal yeniden geçerli sonuç üretmiştir. Tekil olay kayıttan çıkarılmamıştır.

### 2.2 Geçerlilik bayrağı sınırı

İlk 155 pencerede SCT ham RMS sıfır olduğu halde örnek sayısı yeterli ve I2C hatasız olduğu için `I_OK=1` yayımlanmıştır. Dolayısıyla mevcut `I_OK` yalnızca pencerenin örnek/iletişim koşullarını ifade eder; yük varlığını veya akım ölçümünün kalibrasyonlu olduğunu ifade etmez. DS-0.3A gerilim-only testinde SCT entity ve durumları kaldırılacaktır.

## 3. Gerilim ortalaması ve saçılma — ayrı analiz notu

Kullanıcının ilettiği Codex değerlendirmesinde 229 eşleştirilmiş kayda göre:
- BERO gerilim ortalaması: **234.77 V**
- PZEM gerilim ortalaması: **234.67 V**
- BERO standart sapması: **2.33 V**
- PZEM standart sapması: **0.34 V**
- Eşleştirilmiş farkın standart sapması: yaklaşık **2.31 V**

Ortalama farkının küçük olması, RN ölçek katsayısının PZEM ortalamasına göre ayarlanmış olmasının beklenen sonucudur; bağımsız doğruluk/kararlılık kanıtı değildir. BERO saçılması PZEM'e göre belirgin biçimde yüksektir. PZEM daha seyrek güncellendiğinden standart sapmalar bire bir aynı örnekleme koşulunun karşılaştırması değildir; buna rağmen BERO dalgalanmasının ayrıca araştırılması gerekir.

Bu sayısal özet kullanıcı tarafından aktarılan Codex analizinden alınmıştır. Bu raporun yanında 229 eşleşmenin ham kaynak CSV'si bulunmadığından özet sayılar bağımsız olarak yeniden hesaplanmış sayılmaz.

## 4. Örnekleme ve I2C kontrol akışı

Yaklaşık 47 örnek / 200 ms = 235 SPS; 50 Hz'de yaklaşık 4.7 örnek/periyot. Örneklerin dalga üzerindeki faz konumu ve seyrek örnekleme, pencere RMS değerinin değişmesinde başlıca araştırılacak etkenlerdir. Bu veri tek başına nedeni kesinleştirmez.

YAML yorumunda her 1 ms interval adımında en fazla bir kısa I2C işlemi yapıldığı belirtilmiştir. Ancak dönüşüm hazır görüldüğünde aynı lambda çağrısında önce CONFIG/status register, ardından CONVERSION register okunabilmektedir. Yani bazı interval çağrılarında **iki I2C işlemi** yapılabilir. Yorum ile gerçek kontrol akışı uyuşmamaktadır. Bu durum örnekleme ritmini etkileyebilir ve DS-0.3A'da açık state-machine adımlarına ayrılmalıdır.

## 5. Akım kalibrasyonu neden henüz yapılmadı?

DS-0.2 mevcut V1.6 zincirini korur:
- Doğrusal başlangıç: `I_linear = SCT_raw_RMS × 27.59`
- Üstel düzeltme: `K(x) = 26.89 + 5.39 × exp(-x / 0.882)`
- Mevcut çıkış: `I_corrected = I_linear × K(x) / 27.59`

Bu kodun hesapladığı yaklaşık 0.510 A ve 0.776 A sonuçları PZEM'e göre yeni kalibrasyon değildir. Yüklenen `history (76).csv` PZEM akım, aktif güç ve PF alanlarında yalnızca 0.0 başlangıç kaydı içeriyor ve 04:29–04:31 Türkiye saati döneminde; DS-0.2 runtime logu ise 04:41–04:45 dönemindedir. Aynı yük platosuna ait PZEM akım kaydı bu dosyada bulunmamaktadır.

**Karar:** Akım katsayısı şimdilik değiştirilmez. Aynı sabit yük platosunda PZEM akımı, SCT ham RMS ve BERO akım çıkışı zamanla eşleştirilmiş veriyle gelince kalibrasyon yapılır. Tercihen en az iki kararlı akım seviyesi kullanılır.

## 6. Güç ve PF için hesap tanımları

- Görünür güç: `S = Vrms × Irms` (VA). Aynı kararlı çalışma rejimindeki RMS ölçümleri gerekir.
- Aktif güç: `P = mean(v[n] × i[n])` (W). Gerilim ve akım örnekleri ortak zaman eksenine alınmalıdır.
- Gerçek güç faktörü: `PF = P / S`.
- Reaktif güç/klasik Q, harmonikli yüklerde ayrıştırma yöntemi belirlenmeden ilk firmware'e konmayacaktır.

ADS1115 MUX kanalları eşzamanlı olmadığı ve bu sürümde ham V-I örnek zamanları kaydedilmediği için DS-0.2 logundan aktif güç veya True PF hesaplanamaz. Yalnız RMS değerlerinin çarpılması görünür güç verir; aktif güç yerine kullanılamaz.

## 7. Sonraki deney kararı — DS-0.3A RN-only izolasyon testi

Codex'in değerlendirmesi doğrultusunda ilk sonraki testte SCT taraması kapatılacak ve aynı ADS1115 ile yalnız A2-GND RN kanalı ölçülecektir. Amaç:
1. İki-kanal MUX taramasının RN örnek hızına etkisini ayırmak.
2. Kanal başına SPS'yi ve örnek/periyot sayısını artırıp artırmadığını görmek.
3. Aynı sabit yük, aynı analog ön uç, aynı PGA, aynı 200 ms pencere ve PZEM karşılaştırmasıyla gerilim saçılmasının değişip değişmediğini ölçmek.
4. I2C adımlarını tek interval çağrısında birden fazla işlem olmayacak şekilde ayrı state adımlarına ayırmak veya güvenli bekleme/okuma sırasını ölçümle doğrulamak.

DS-0.3A ana telemetrisi sade tutulacaktır: RN AC ham RMS, hesaplanan şebeke gerilimi, örnek sayısı/efektif SPS, pencere süresi, I2C hata sayısı ve geçerlilik. ADC min/max/ortalama ve ayrıntılı işlem sayaçları HA ana panelinden çıkarılıp gerektiğinde log/diagnostic düzeyinde tutulabilir. 200 ms pencere ve aynı test koşulları ilk karşılaştırmada korunacaktır.

DS-0.3A sonucu:
- Örnek hızı artar ve saçılma azalırsa, iki-kanal tarama/I2C zaman bütçesi temel etkendir.
- Örnek hızı artar ama saçılma sürerse, örneklerin dalga üzerindeki faz konumu, pencere fazı, analog ön uç veya RMS algoritması ayrıca incelenir.
- Yalnız kanal kapatmanın etkisi yoksa ADC / örnekleme topolojisi yeniden değerlendirilir.

## 8. Akım, görünür güç, aktif güç ve PF sırası

RN-only testi geçildikten sonra SCT taraması tekrar etkinleştirilir. PZEM ile aynı sabit yük döneminde zaman damgalı gerilim, akım, aktif güç, PF ve mümkünse PZEM frekans/enerji verisi alınır.

1. SCT ham RMS → PZEM Irms eşleşmesinden akım katsayısı/offset modeli belirlenir.
2. Vrms ve kalibre Irms üzerinden görünür güç S (VA) eklenir.
3. Zaman damgalı V-I örnekleriyle P (W) ve PF=P/S prototipi eklenir.
4. Dirençli yükte PF≈1 referansında faz/zaman kayması değerlendirilir.
5. Daha sonra LED/dimmer gibi harmonikli yükler ayrı doğrulanır.

PZEM 5 saniyelik yayın aralığı ve yük değişiminden sonraki settling süresi veri eşleştirmesinde dikkate alınacaktır. Kalibrasyon ve PF sonuçları bir yük tipinden diğerine kanıtsız genellenmeyecektir.

## 9. Sonuç

DS-0.2 iki kanalın runtime okumalarını üretti; SCT yük altında sıfır olmayan iki seviye gösterdi. Ancak gerilim saçılması PZEM'e yakın ortalamaya rağmen yüksek; örnekleme yoğunluğu yaklaşık 4.7 örnek/50 Hz periyot ve kodda iki I2C okuması aynı interval çağrısında yapılabiliyor. Bu nedenle sonraki geliştirme sırası önce RN-only izolasyon ve I2C zamanlama düzeltmesidir. Akım kalibrasyonu ve PF/güç hesapları bundan sonra, aynı koşullarda toplanan PZEM verisiyle ilerleyecektir.
