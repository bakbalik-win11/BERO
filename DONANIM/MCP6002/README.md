# MCP6002T-I/SN — çift op-amp entegresi donanım kaydı

## Kimlik ve envanter

- **Bileşen:** Microchip MCP6002T-I/SN, çift kanallı operasyonel yükselteç (op-amp).
- **Adet:** 5 adet.
- **Stok durumu:** Mevcut / elde; kullanıcı bildirimi (2026-12-12).
- **Paket:** SOIC-8, SMD.
- **Envanter kimliği:** MCP6002-01 … MCP6002-05.
- **Kullanım amacı:** BERO analog sinyal şartlandırma devrelerinde, uygun geri besleme ağıyla tamponlama, yükseltme ve biaslama katı olarak değerlendirmek.
- **Üretici / sipariş kodu:** Microchip MCP6002T-I/SN olarak kullanıcı tarafından bildirildi; fiziksel üst baskı ve ambalaj etiketi henüz kontrol edilmedi.

> Beş adet bilgisi kullanıcı bildirimiyle kaydedilmiştir. Entegrelerin fiziksel işaretlemesi, lot bilgisi ve orijinalliği ayrıca doğrulanmalıdır.

## Entegre işlevi ve temel özellikler

MCP6002, tek pakette iki bağımsız düşük güç operasyonel yükselteç içerir. Düşük gerilimli tek beslemeli analog devrelerde kullanılmak üzere tasarlanmıştır. Giriş ve çıkış katları rail-to-rail çalışmayı destekler; bu ifade çıkışın her yükte besleme raylarına kusursuz ulaşacağı veya girişlerin mutlak maksimum sınırlarının aşılabileceği anlamına gelmez.

| Özellik | MCP6002 ailesi için temel bilgi |
|---|---|
| Kanal | 2 bağımsız op-amp |
| Besleme gerilimi | 1,8–6,0 V tek besleme veya eşdeğer çift besleme |
| Giriş/çıkış | Rail-to-rail giriş ve çıkış |
| Kazanç bant genişliği | Tipik 1 MHz sınıfı |
| Besleme akımı | Düşük güç; kesin tasarım değeri veri sayfasındaki koşullara göre alınmalı |
| Paket | SOIC-8 (SN) |
| Sıcaklık sınıfı | Sipariş kodundaki -I endüstriyel sıcaklık sınıfı; sınırlar veri sayfasından teyit edilmeli |

## BERO için olası kullanım

Bu bölüm kullanım önerisidir; devre tasarımı veya fiziksel bağlantı henüz yapılmış değildir.

- SCT/analog sensör sinyalini ADC giriş aralığına uygun seviyeye taşımak için yükselteç katı olarak değerlendirilebilir.
- ADC öncesinde yüksek giriş empedanslı tampon (voltage follower) olarak kullanılabilir.
- Tek beslemeli devrede AC sinyal işlemek için uygun bir sanal referans/bias noktası oluşturulup sinyal bu noktanın etrafında taşınabilir.
- İki op-amp kanalı; örneğin iki ayrı sinyal şartlandırma aşaması veya tampon + yükselteç düzeninde kullanılabilir.

**Tasarım sınırları:** MCP6002 bir güç yükselteci değildir. Çıkış akımı, çıkış salınımı, yük kapasitansı, kararlılık, giriş ortak-mod aralığı, offset, gürültü ve bant genişliği tasarımda kontrol edilmelidir. Şebeke gerilimine bağlı ölçüm devrelerinde izolasyon, creepage/clearance ve kullanıcı güvenliği ayrıca tasarlanmalıdır; op-amp tek başına galvanik izolasyon sağlamaz.

## SOIC-8 bağlantı ve yerleşim notu

SOIC-8 pin numaraları PCB footprint ve Microchip'in MCP6002 pin konfigürasyon çizimi üzerinden doğrulanmalıdır. Kart üzerindeki yön işareti (pin-1 noktası/çentiği) görülmeden entegre lehimlenmemelidir. Besleme pinlerine veri sayfası önerisine uygun bypass kondansatörü, entegreye mümkün olduğunca yakın yerleştirilmelidir.

ESP32/ADS1115 ile birlikte kullanılacaksa op-amp beslemesi ve ADC giriş gerilim aralığı uyumlu seçilmeli; tüm analog katların GND referansı, bias seviyesi ve sinyal genliği birlikte hesaplanmalıdır. 5 V besleme kullanılan bir op-amp çıkışı ESP32/ADS1115 girişlerine doğrudan bağlanmadan önce maksimum çıkış gerilimi sınırlandırılmalıdır.

## Kabul ve test kaydı

| Kimlik | Üst baskı / lot kontrolü | Besleme testi | Kanal A testi | Kanal B testi | BERO devre testi |
|---|---|---|---|---|---|
| MCP6002-01 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |
| MCP6002-02 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |
| MCP6002-03 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |
| MCP6002-04 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |
| MCP6002-05 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |

İlk testte doğru pin-1 yönü ve besleme pinleri doğrulanmalı; akım sınırlı laboratuvar kaynağıyla besleme uygulanmalı; her iki kanal ayrı ayrı unity-gain tampon veya tanımlı kapalı çevrim kazanç devresinde denenmelidir. Giriş/çıkış DC seviyeleri, salınım, beklenen kazanç ve osiloskopla kararlılık gözlenerek kaydedilmelidir.

## Üretici kaynağı ve kayıt sınırı

- [Microchip — MCP6002 ürün sayfası ve veri sayfası](https://www.microchip.com/en-us/product/MCP6002)

Teknik özellikler MCP6002 entegresi ailesi içindir. Kullanıcı tarafından bildirilen tam sipariş kodu MCP6002T-I/SN'dir; fiziksel işaretleme ve lot kontrolü yapılmamıştır. Bu kayıt, beş entegreyi stokta gösterir; BERO devresinde kullanıldıklarını veya test edildiklerini göstermez.