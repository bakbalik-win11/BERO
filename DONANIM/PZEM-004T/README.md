# PZEM-004T V3.0 — AC gerilim, akım, güç ve enerji ölçüm modülü

## Amaç ve model

Bu klasör, BERO'daki PZEM-004T ailesi için ortak donanım kaydıdır. TTL arayüzlü 10 A dahili şöntlü ve 100 A harici akım trafolu varyantları kapsar. Ürün dokümanında donanım revizyonu açıkça belirtilmiyorsa V3.0 uyumluluğu varsayılmamalı; kart etiketi ve sürümü doğrulanmalıdır.

- [Direnc.net ürün PDF'si — PZEM-004T TTL 0–100 A, 80–260 V](https://pdf.direnc.net/upload/guc-volt-akim-test-modulu-pzem-004t-arduino-icin-ttl-0-100a-80-260v.pdf)
- [PZEM-004T V3.0 kullanım kılavuzu / veri sayfası](https://eshop.tdmetal.cz/user/documents/upload/PZEM-004T-V3.0-Datasheet-User-Manual.pdf)
- [Alternatif PZEM-004T V3.0 kılavuz kopyası](https://mathieu.carbou.me/MycilaPZEM/PZEM-004T-V3.0-Datasheet-User-Manual.pdf)
- [mandulaj PZEM-004T v3.0 Arduino kütüphanesi](https://github.com/mandulaj/PZEM-004T-v30)
- [PlatformIO Library Registry](https://registry.platformio.org/libraries/mandulaj/PZEM-004T-v30)
- [ESPHome PZEM-004T enerji sensörü](https://esphome.io/components/sensor/pzemac/)

## Ölçüm ve arayüz

PZEM-004T V3.0; AC gerilim, akım, aktif güç, aktif enerji, frekans ve güç faktörü ölçer. Sonuçlar UART-TTL üzerinden, Modbus-RTU benzeri protokolle okunur.

| Parametre | Yayınlanan değer | Not |
|---|---|---|
| AC gerilim | 80–260 V AC | 0,1 V çözünürlük |
| Akım | 10 A veya 100 A varyantı | 100 A model harici CT kullanır |
| Başlangıç ölçüm akımı | Yaklaşık 0,01–0,02 A | Varyanta/kılavuza bağlı |
| Aktif güç | Yaklaşık 2,3 kW (10 A) / 23 kW (100 A) | Ürün sınıfı değeri |
| Frekans | 45–65 Hz | 0,1 Hz |
| Güç faktörü | 0,00–1,00 | 0,01 |
| Aktif enerji | Kılavuz sürümüne göre gösterim değişebilir | 1 Wh olarak listelenir |
| Seri haberleşme | UART-TTL | 9600 baud, 8N1 |

Üretici/kılavuz kaynaklarında yaklaşık %0,5 gerilim, akım, güç ve enerji; %1 güç faktörü doğruluğu bildirilebilir. Bunlar BERO'da doğrulanmış kalibrasyon sonucu değildir.

## Varyant ve akım trafosu

- 10 A varyantı genellikle dahili şönt kullanır.
- 100 A varyantı harici akım trafosu (CT) kullanır.
- CT modeli, oranı ve bağlantısı ürünle gelen şemaya göre doğrulanmalıdır.
- CT sekonderini üreticinin tarif ettiği yük dışında açık devre bırakma.
- Faz ve nötrü CT içinden birlikte geçirmek ölçümü iptal ettirebilir.

## UART-TTL bağlantısı

| PZEM TTL | MCU tarafı | Not |
|---|---|---|
| TX | MCU UART RX | Çapraz bağlanır |
| RX | MCU UART TX | Çapraz bağlanır |
| GND | MCU GND | Yalnızca izolasyon ve arayüz düzeni doğrulandıktan sonra |
| 5V/VCC | Uygun 5 V besleme | Ürün revizyonunun gereksinimini kontrol et |

UART-TTL portu RS-485 A/B değildir. PZEM'in 5 V pininin bulunması UART pinlerinin 5 V toleranslı olduğunu garanti etmez. ESP32 GPIO'larına 5 V lojik uygulama; TX çıkış seviyesini ve RX giriş uyumluluğunu doğrula, gerekiyorsa uygun seviye dönüştürücü kullan. PZEM'in 5 V pinini ESP32'nin 3V3 pinine bağlama.

## Elektrik güvenliği

PZEM 80–260 V AC şebeke ölçümü yapar; şebeke terminalleri ölümcül gerilim taşıyabilir.

- Enerjiyi tamamen kesmeden kablolama yapma.
- Uygun sigorta, muhafaza, izolasyon aralığı, kablo kesiti ve korumalı klemens kullan.
- Açıkta şebeke terminali bırakma; breadboard/jumper kabloyla 230 V taşıma.
- TTL tarafını şebeke terminallerinden fiziksel olarak ayır.
- USB/ESP32 bağlantısının güvenli izolasyon sağladığını varsayma.
- Şebeke bağlantısını yetkin kişi yapmalıdır.

## BERO devreye alma ve test sırası

1. Kart üzerindeki tam model/sürümü ve CT tipini kaydet.
2. UART pinlerini, besleme gereksinimini ve lojik seviyeleri doğrula.
3. UART'ı 9600 baud, 8N1 ile dene.
4. Gerilim, akım, güç, enerji, frekans ve güç faktörünü oku.
5. Geçersiz veri ve haberleşme kopması davranışını kontrol et.
6. Bilinen bir yükle değerleri uygun referans ölçüm cihazlarıyla karşılaştır.
7. Home Assistant aktarımından önce veri yenileme ve haberleşme hatalarını kontrol et.

## Arşivlenmiş BERO örnek kodu

Sökülecek Modül 3'ten kalan, yalnızca PZEM ölçümlerini Home Assistant'a aktaran ESPHome yapılandırması donanım arşivine eklendi:

- **Dosya:** [BERO-MODUL3-WROOM-PZEM-ONLY-ARSIV.yaml](KOD/BERO-MODUL3-WROOM-PZEM-ONLY-ARSIV.yaml)
- **Kart:** ESP32-WROOM (ESPHome yapılandırmasında `variant: esp32`)
- **UART:** ESP32 GPIO19 TX, GPIO18 RX; 9600 baud, 8N1
- **Yayın:** Gerilim, akım, güç, enerji, frekans ve güç faktörü; 5 saniye aralıkla
- **Kontrol:** Aç/kapa kontrolü içermez; yalnızca ölçüm ve yayın yapar.
- **Kayıt durumu:** Eski modülden kalan arşiv kodudur; aktif firmware değildir. Bu arşiv kaydı tek başına derleme veya fiziksel test doğrulaması anlamına gelmez.

## BERO test kaydı

ESP32D1 üzerinde ESPHome `pzemac` bileşeniyle başarılı okuma logu alınmıştır. Örnek ölçüm: 230,2 V, 0,028 A, 1,50 W, 10386 Wh, 50,0 Hz ve güç faktörü 0,23. Sonraki örneklerde de değerler tekrar okunmuştur. Bu, UART/Modbus haberleşmesinin çalıştığını gösterir; ölçüm doğruluğu bağımsız referansla henüz kalibre edilmiş değildir.

**Durum:** Ortak PZEM-004T kaydı. BERO'daki fiziksel modülün kesin varyantı/CT modeli ve ölçüm doğruluğu ayrıca doğrulanmalıdır.

## Kullanıcı tarafından sağlanan üretici kılavuzu — PZEM-004 V3.0

**Kaynak dosya:** `PZEM-004打印说明书(英文版）.doc` (kullanıcı tarafından 2026-12-16 tarihinde sağlandı).

Bu kılavuzdaki ürün tipi **PZEM-004 (V3.0)** olarak belirtilmiştir. Teknik özellikler:

- AC çalışma/ölçüm gerilimi: **80–260 V AC**
- Akım test aralığı: **0–100 A**
- Anma gücü: **100 A / 22.000 W**
- Frekans: **45–65 Hz**
- Belirtilen ölçüm doğruluk sınıfı: **1.0**
- Ölçülen parametreler: gerilim, akım, aktif güç ve enerji
- Seri arayüz: kart üzerinde TTL; USB veya RS232 bağlantısı için uygun TTL dönüştürücü gerekir.
- Kılavuz, akım ölçümünün 10 mA'dan başladığını; ancak mA düzeyinde hassasiyet gereken düşük güçlü yükler için bu yüksek güçlü modülün önerilmediğini belirtir.
- Enerji sayacı çözünürlüğü 1 Wh, güç gösterimi/ölçümü başlangıcı 1 W olarak açıklanmıştır.

**Önemli model ayrımı:** Bu yüklenen belge 100 A sınıfındaki PZEM-004 V3.0 dokümanıdır. Depoda ayrıca kayıtlı **PZEM-014 (0–10 A, dahili şönt, RS485 Modbus)** cihazının kılavuzu değildir. İki cihazın akım aralığı ve haberleşme arayüzü birbirine karıştırılmamalıdır.

**Arşiv notu:** Bu kayda, kullanıcı kılavuzundan teknik özellik özeti aktarılmıştır. Yüklenen özgün `.doc` dosyasının ikili içeriği bu GitHub metin dosyasına eklenmemiştir. Kılavuzdaki değerler BERO üzerindeki fiziksel cihazın etiket/revizyon kontrolünün yerine geçmez.

## BERO'daki aktif ana giriş ölçüm cihazı — kullanıcı teyidi

Kullanıcı, 2026-12-16 tarihinde yüklediği `PZEM-004打印说明书(英文版）.doc` belgesinin BERO'da hâlihazırda ölçüm yayınlayan PZEM cihazına ait olduğunu doğruladı.

- **Kullanım yeri:** Ana giriş ölçüm noktası; Home Assistant'a ölçüm verisi yayınlıyor.
- **Kullanıcı tarafından sağlanan kılavuzdaki varyant:** PZEM-004 V3.0, 0–100 A, 22 kW.
- **Ölçüm:** AC gerilim, akım, aktif güç ve enerji; kılavuz ayrıca frekans ve güç faktörü ölçümünü de ürün işlevleri arasında sayar.
- **Arayüz:** TTL seri haberleşme; USB/RS232 için uygun TTL dönüştürücü gerekir.
- **Kullanım planı:** Ana girişte aynı faz iletkenini izleyen SCT013-100A/1V ile akım karşılaştırması yapılması; ileride ev ve atölye kollarının toplamını kontrol etmek için ana referans olarak kullanılması.

**Sınır:** Kılavuz 100 A varyantını tanımlar ve kullanıcı cihazın bu kılavuza ait olduğunu teyit etmiştir. Fiziksel kart etiketi/CT oranı ve mevcut kurulumun elektriksel izolasyon ayrıntıları ayrıca sahada doğrulanmalıdır. Kılavuzdaki doğruluk sınıfı 1.0, BERO'da bağımsız kalibrasyon yapıldığı anlamına gelmez.

