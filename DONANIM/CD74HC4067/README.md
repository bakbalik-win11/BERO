# CD74HC4067 — 16 kanallı analog/dijital çoklayıcı donanım kaydı

## Kimlik ve envanter

- **Bileşen:** CD74HC4067 tabanlı 16 kanallı analog/dijital multiplexer-demultiplexer breakout/modül.
- **Adet:** 1 adet.
- **Stok durumu:** Mevcut / elde; kullanıcı bildirimi (2026-12-12).
- **Envanter kimliği:** CD74HC4067-01.
- **Kullanım amacı:** BERO prototiplerinde birden fazla analog veya dijital sinyal hattını ortak bir hat üzerinden sırayla seçmek; uygun koşullarda ESP32 ADC girişlerine çoklu sensör bağlantısını değerlendirmek.
- **Kart üreticisi / satıcı / SKU / PCB revizyonu:** Henüz kaydedilmedi.
- **Entegre üzerindeki üretici ve parça işareti:** Fiziksel inceleme bekliyor.

> Bir adet bilgisi kullanıcı bildirimiyle kaydedilmiştir. Breakout kartının gerçek devresi, pin sırası, besleme ve pull-up/koruma elemanları henüz doğrulanmadı.

## İşlev ve temel özellikler

CD74HC4067, 16 adet bağımsız analog/dijital kanal arasından adres hatlarıyla bir kanal seçen çift yönlü analog çoklayıcıdır. Seçilen kanal ortak SIG hattına bağlanır. Dijital mantık seviyesiyle kanal seçilir; bu parça ADC veya DAC değildir ve sinyali yükseltmez.

| Özellik | Entegre düzeyindeki bilgi |
|---|---|
| Kanal sayısı | 16 (C0–C15) |
| Ortak hat | SIG / COM |
| Kanal seçimi | S0, S1, S2, S3 adres girişleri |
| Etkinleştirme | EN; aktif düşük |
| Arayüz | Paralel lojik kontrol |
| Besleme | CD74HC4067 için tipik çalışma aralığı 2–6 V; seçilen üretici veri sayfası doğrulanmalı |
| Sinyal tipi | Besleme rayları içinde kalan analog veya dijital sinyaller |

## BERO için öngörülen bağlantı

Örnek bağlantı topolojisi; kart üzerindeki pin isimleri ve fiziksel sıralama doğrulanmadan kablo bağlantısı yapılmamalıdır:

- ESP32 GPIO'ları → S0, S1, S2, S3 adres girişleri.
- ESP32 GPIO → EN kontrolü (aktif düşük); kullanılmıyorsa veri sayfası ve kart topolojisine uygun sabit lojik seviyeye bağlanmalı.
- Seçilen sensör/sinyal hatları → C0–C15.
- SIG/COM → hedef ESP32 ADC veya dijital giriş devresi.
- VCC → entegre ve breakout kartı için doğrulanmış uygun besleme.
- GND → ESP32 ile ortak referans.

ESP32 GPIO'ları 5 V toleranslı değildir. CD74HC4067 kartı 5 V ile beslendiğinde adres/EN girişlerindeki lojik seviyeler ve kart üzerindeki pull-up bağlantıları ESP32 için güvenli kabul edilmemelidir. ESP32 ile başlangıç denemesinde 3,3 V lojik uyumlu besleme/topoloji tercih edilmeli ve kart üzerindeki gerçek bağlantılar ölçülmelidir.

## Elektriksel sınırlar ve ölçüm etkileri

- Seçilen analog sinyal, entegre besleme raylarının dışına çıkmamalıdır; negatif gerilim veya aşırı gerilim girişleri zarar verebilir.
- Multiplexer kanal direnci, kaçak akım, kanal kapasitansı ve kaynak empedansı ölçümü etkileyebilir.
- Kanal değiştirildikten hemen sonra ADC örneği almak önceki kanalın yükünü/şarjını yansıtabilir. Gerekirse yerleşme süresi beklenmeli ve ilk örnek atılarak sonraki örnek kullanılmalıdır.
- Çok küçük genlikli, yüksek empedanslı veya hassas AC ölçümlerinde mux etkisi deneysel olarak karakterize edilmelidir.
- CD74HC4067, aynı anda 16 kanalı bağımsız ölçmez; seçilen kanal ortak SIG hattına bağlanır.
- Analog ölçümde ortak GND, sinyal kaynaklarının empedansı ve ESP32 ADC giriş aralığı birlikte değerlendirilmelidir.

## Kabul ve test kaydı

| Kimlik | Entegre işareti / PCB kontrolü | Besleme doğrulaması | Kanal taraması | SIG ölçümü | BERO entegrasyonu |
|---|---|---|---|---|---|
| CD74HC4067-01 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |

İlk testte VCC/GND ve EN lojik durumu doğrulanmalı; S0–S3 kombinasyonlarıyla her kanal sırayla seçilmeli; her kanal girişine bilinen güvenli bir gerilim uygulanarak SIG üzerinden ölçüm yapılmalıdır. Kanal geçişi sonrası yerleşme davranışı ve ADC okuma farkları loglanmalıdır.

## Üretici kaynağı ve kayıt sınırı

- [Texas Instruments — CD74HC4067 ürün sayfası ve veri sayfası](https://www.ti.com/product/CD74HC4067)

Teknik özellikler CD74HC4067 entegresi içindir. Breakout kartının üreticisi, pin dizilimi, koruma elemanları ve BERO sistemindeki gerçek ölçüm performansı fiziksel inceleme ve testle doğrulanacaktır. Bu kayıt modülün BERO'da çalıştığını göstermez.