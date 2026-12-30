# MOD6-GRV004 — Ekran ve terminal konum/amaç/rol planı

- **Durum:** AÇIK / plan
- **Kapsam:** Kullanıcının elindeki ekranlı ESP32 kartları ve M5Stack Dial; fiziksel konum, kullanım amacı ve BERO mimarisindeki rolün birbirinden ayrılarak kayıt altına alınması.

## Envanterdeki ekran/terminal platformları

Aşağıdaki varlıklar kullanıcı tarafından daha önce bildirilen envantere dayanır. Her cihazın tam varyantı, seri numarası, fiziksel teslimi ve çalışan durumu gerektiğinde tekrar teyit edilecektir.

| Donanım | Planlanan konum | Birincil amaç | Mimari rol / durum |
|---|---|---|---|
| Waveshare ESP32-S3-Touch-LCD-4.3 | Mutfak | Mutfak durum/komut paneli | Bölgesel HMI adayı; pin ve varyant teyidi bekliyor |
| Waveshare ESP32-S3-Touch-LCD-4.3B-BOX | Yatak odası / yatak başı | Saat, oda durumu, hızlı kontrol | Bölgesel HMI adayı; varyant ve montaj teyidi bekliyor |
| Waveshare ESP32-S3-Touch-LCD-7 | Oturma odası | Ana oda paneli, enerji/iklim/aydınlatma görünümü | Bölgesel HMI adayı; donanım/ses/pin teyidi bekliyor |
| Waveshare ESP32-P4-WIFI6-Touch-LCD-7B | Laboratuvar / geliştirme masası; ileride ana pano adayı | Geliştirme, sistem izleme ve makro HMI denemeleri | P4 platformu; satın alınmış bildirildi, çalıştırılmadı; mevcut P4 tek-master mimarisiyle ilişkisi ayrıca karara bağlanacak |
| M5Stack Dial v1.1 | Kullanıcının yanında taşınabilir terminal | Hızlı durum, rotary kontrol ve kişisel kumanda | Taşınabilir HMI adayı; mikrofon/hoparlör yok |
| Raspberry Pi 4 2 GB orijinal ekranlı kasa | Laboratuvar/kurulum masası | HA kurulum ve RS485 test ekranı | Sunucu/test istasyonu; kalıcı oda HMI'si olarak kararlaştırılmadı |

## Yerleşim ilkeleri

- Mutfak, yatak başı ve oturma odası terminalleri yerel bölge arayüzleri olarak düşünülür; hepsi aynı dashboard'u göstermek zorunda değildir.
- Ekranların konum ve amacı donanım kaydına yazılır; ekranın kesin montaj noktası kullanıcı tarafından teyit edilene kadar “planlanan” olarak kalır.
- P4 7B, ESP32-S3 ekranlardan ayrı mimari sınıftadır; P4 ana pano/master rolü mevcut mimari belgesine göre ayrıca doğrulanacaktır.
- M5Stack Dial kişisel/taşınabilir kontrol cihazıdır; sesli asistan olarak tanımlanmaz. Harici mikrofon/hoparlör entegrasyonu ayrı donanım ve pin doğrulaması gerektirir.
- HA dashboard/Assist kullanılabilir; ancak BERO'nun HA'dan bağımsızlık hedefi korunur. Her ekranın HA'ya doğrudan bağımlı olması zorunlu değildir.

## Açık işler

1. Her ekranın kutu/PCB etiketi ve tam varyantını teyit et.
2. Fiziksel oda konumlarını ve montaj biçimini kullanıcıyla kesinleştir.
3. Ekran çözünürlüğü, dokunmatik, güç, ağ ve ses donanımını varyant bazında doğrula.
4. P4 7B'nin RS485 master/gateway rolünü mevcut P4 tek-master mimarisiyle uyumlu hale getir.
5. Ekranların BERO Core, P4 ve HA ile veri/komut akışını blok diyagramında tanımla.
6. Her ekran için ayrı UI gereksinimi ve kabul testi oluştur.

Bu görev yalnız rol/yerleşim planını açar; hiçbir ekranın fiziksel montajı veya yazılım entegrasyonu tamamlanmış değildir.
