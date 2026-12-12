# MCP4725 — I²C DAC modülü donanım kaydı

## Kimlik ve envanter

- **Bileşen:** MCP4725 tabanlı tek kanallı 12 bit dijital-analog dönüştürücü (DAC) breakout/modül.
- **Adet:** 1 adet.
- **Stok durumu:** Mevcut / elde; kullanıcı bildirimi (2026-12-12).
- **Kullanım amacı:** BERO geliştirme ve testlerinde ESP32 üzerinden yazılımla ayarlanabilir analog gerilim üretmek; analog giriş zincirlerini, ADC davranışını ve kontrol devrelerini kontrollü gerilim referanslarıyla sınamak.
- **Modül kimliği:** MCP4725-01 (envanter takip etiketi; üretici seri numarası değildir).
- **Kart üreticisi / satıcı / SKU:** Henüz kaydedilmedi.
- **PCB revizyonu, entegre işaretlemesi, adres jumper/pad durumu ve kart üzeri pull-up değerleri:** Fiziksel inceleme bekliyor.

> Adet bilgisi kullanıcı bildirimiyle 1 modül olarak kaydedilmiştir. Kartın fiziksel revizyonu, üzerindeki entegre ve elektriksel özellikleri henüz fotoğraf veya ölçümle doğrulanmadı.

## Üretici entegresi — MCP4725

MCP4725, Microchip üretimi, I²C arayüzlü, tek kanallı 12 bit DAC'tır. EEPROM içerir; istenen DAC ayarı kalıcı belleğe yazılabilir. Breakout kartının çevre devresi, besleme ve lojik seviyeleri ayrıca kontrol edilmelidir.

| Özellik | Entegre düzeyindeki bilgi |
|---|---|
| Çözünürlük | 12 bit (0–4095 kod) |
| Kanal sayısı | 1 |
| Arayüz | I²C |
| Besleme aralığı | 2,7–5,5 V |
| I²C adresi | A0 donanım bağlantısına bağlı; yaygın 7 bit adresler 0x60–0x67 aralığındadır |
| Kalıcı bellek | DAC ayarını saklamak için EEPROM |
| Çıkış | Besleme rayları arasında analog gerilim; gerçek kullanılabilir aralık yük ve devre koşullarına bağlıdır |

**Çözünürlük hesabı:** İdeal 12 bit kod aralığı 0–4095'tir. İdeal gerilim adımı yaklaşık olarak VDD / 4096 olur. Gerçek çıkış doğruluğu, ofset/kazanç hatası, yük ve besleme koşulları veri sayfasına ve kart devresine bağlıdır.

## BERO için öngörülen bağlantı

Bu bölüm önerilen başlangıç topolojisidir; fiziksel bağlantının yapıldığını veya test edildiğini göstermez.

- ESP32 3V3 → MCP4725 VCC (kartın besleme gereksinimi ve pin etiketi doğrulandıktan sonra).
- ESP32 GND → MCP4725 GND.
- ESP32 SDA → MCP4725 SDA.
- ESP32 SCL → MCP4725 SCL.
- MCP4725 VOUT → test edilecek analog devre/ADC girişine; giriş gerilim sınırları ve ortak GND doğrulandıktan sonra.

ESP32 ile kullanımda I²C pull-up geriliminin 3,3 V lojik seviyesine uygun olduğu ölçülmelidir. Kart üzerinde 5 V'a bağlı pull-up varsa doğrudan ESP32 GPIO hattına bağlanmamalıdır. Pin sırası ve kart üzerindeki regülatör/pull-up yapısı üretici veya satıcı fotoğrafından varsayılmamalı, fiziksel kart üzerinden doğrulanmalıdır.

## BERO kullanım ve güvenlik notları

- DAC çıkışı bir gerilim sinyalidir; güç kaynağı veya yük sürücüsü değildir. Motor, röle, lamba veya düşük empedanslı yük doğrudan VOUT üzerinden beslenmemelidir.
- VOUT'a bağlanacak ADC/analog devrenin giriş aralığı, MCP4725 beslemesi ve ortak GND koşulları önceden kontrol edilmelidir.
- DAC'ın EEPROM'una yazma işlemi kalıcı bellek yazma çevrimidir; gereksiz tekrarlarla EEPROM ömrü tüketilmemelidir. Normal deney akışında mümkünse volatile DAC yazma komutu kullanılmalı, kalıcı kayıt yalnızca gerektiğinde yapılmalıdır.
- I²C adresi taramayla doğrulanmalı; kartın A0 bağlantısı ve aynı adreste başka cihaz bulunup bulunmadığı kaydedilmelidir.
- Çıkışın gerçek gerilimi multimetreyle birkaç kod seviyesinde ölçülmeden kalibrasyon referansı olarak kabul edilmemelidir.
- MCP4725 çıkışı, doğrulanmış tampon/sürücü katı olmadan hassas veya yük altında kararlı analog referans olarak varsayılmamalıdır.

## Modül kabul ve karakterizasyon kaydı

| Kimlik | Fiziksel kart / entegre kontrolü | I²C adresi | I²C haberleşmesi | Çıkış gerilim testi | BERO entegrasyonu |
|---|---|---|---|---|---|
| MCP4725-01 | Bekliyor | Bekliyor | Bekliyor | Yapılmadı | Yapılmadı |

İlk kabul testinde kartın pinleri ve besleme/pull-up topolojisi belirlenmeli; I²C taraması yapılmalı; en az düşük, orta ve yüksek DAC kodlarında VOUT multimetreyle ölçülmelidir. Kod, beklenen ideal gerilim ve ölçülen gerilim birlikte kaydedilmelidir. Bu ölçümler yapılmadan modülün BERO'da çalıştığı veya kalibre edildiği kabul edilmez.

## Üretici kaynağı

- [Microchip — MCP4725 ürün sayfası ve veri sayfası](https://www.microchip.com/en-us/product/MCP4725)

**Kayıt sınırı:** Teknik bilgiler MCP4725 entegresi içindir. Envanterdeki breakout kartının üreticisi, PCB tasarımı, pin sırası, I²C pull-up gerilimi ve gerçek analog çıkış performansı fiziksel inceleme ve test ile doğrulanacaktır. Bu kayıt, modülün BERO sistemine bağlandığını veya test edildiğini göstermez.