# Modül 2 – Masaüstü Geliştirme Laboratuvarı

## Amaç ve kalıcı rol

Modül 2, BERO için ölçüm altyapısının, sensörlerin, ADC'lerin, veri toplama yöntemlerinin, haberleşme katmanlarının ve cihazlara yönelik algılama çözümlerinin geliştirildiği kalıcı masaüstü laboratuvarıdır. Yalnızca akım ölçümüne ayrılmış değildir. Bir ürün çözümü olgunlaşıp kendi ürün modülüne devredildiğinde Modül 2 yeni hedef ve görevlerle devam eder.

## Şu anki geliştirme kolları

### Çamaşır makinesi – Modül 3 ürün hedefinin geliştirilmesi

Çamaşır makinesi çözümü şu anda Modül 2 masaüstü laboratuvarında geliştirilmektedir. Nihai ürün kimliği **Modül 3 – Çamaşır Makinesi** olarak belirlenmiştir; ancak ürün henüz kabul edilip saha yaşamına açılmamıştır. Geliştirme tamamlandığında Modül 2 kodları, ham verileri, logları, raporları, yorumları ve kararları ayrı bir gelişim raporunda derlenecek; kabul kriterleri/testleriyle Modül 3'e devredilecektir. Eski MOD3-AKM001 kimliği tarihsel olarak korunur.

### Bulaşık makinesi – bağımsız geliştirme kolu

Bulaşık makinesi için ilk araştırma ve altyapı geliştirmeleri Modül 2 altında ayrı çalışma alanında yürütülür. Nihai hedef modül kimliği **Modül 4 – Bulaşık Makinesi** olarak tanımlanmıştır; ancak ürünün teknik kabul koşulları, fiziksel imalatı ve saha görevi henüz başlatılmamıştır. Modül 2'deki ön geliştirme kayıtları Modül 4'e kopyalanmaz; olgunlaşan çözüm kabul ölçütleriyle ayrı bir devir raporunda aktarılır.

### Genel ölçüm ve haberleşme araştırmaları

Modül 2; SCT013, ZMPT101B, ADS1115, diğer sensör/ADC seçenekleri, PF, kalibrasyon, örnekleme, veri zamanlaması, ESP32 haberleşmesi, RS485/Modbus ve yeni ölçüm yöntemlerine açıktır. Her araştırma kendi görev kimliği, sürüm, log, veri ve rapor kayıtlarıyla ayrılır.

## Aktif ve korunmuş görevler

- MOD2-GRV001: Kapalı. V1.6 EXP/K(x) akım modeli ve ilgili YAML/log/raporlar tarihsel referans olarak korunur.
- MOD2-GRV002: PF ölçümü ve PF etkili akım düzeltmesi araştırması. Deney planı ve kanıt durumu görev dosyasında tutulur; fiziksel doğrulama yapılmadan sonuç ilan edilmez.

## Kod ve rapor zorunlulukları

Modül 2'de üretilen her kod/YAML dosyası kendi başlığında şu bilgileri taşır:
- Kodun amacı, kapsamı ve beklenen çıktısı.
- Modül, görev kimliği, kod sürümü ve test durumu.
- Kullanılan ESP/sensör/ADC donanımı ve gerçek bağlantılar (GPIO, I²C/SPI/UART, A/B, besleme, GND vb.).
- Örnekleme, kazanç, pencere, güncelleme, eşik, katsayı ve filtre gibi çalışma parametreleri.
- Bilinen sınırlamalar, güvenlik uyarıları ve doğrulanmamış varsayımlar.

Her test raporu deney amacını, cevaplanacak soruyu, kod sürümünü ve dosyasını, donanım/bağlantıları, test koşullarını, yöntemi, gerçek log/veri kaynaklarını, gözlenen sonuçları, hesaplamaları, yorumları, başarı/başarısızlık/sonuçsuzluk kararını, sınırlamaları ve sonraki adımı içermelidir. Başarılı kodla birlikte temsili gerçek log çıktısı ve satırların yorumu saklanır. Kanıt bulunmuyorsa bu açıkça belirtilir.

## Klasör ve tarihsel kayıt ilkesi

Klasör geçişi 2026-11-28 tarihinde tamamlandı. Önceki MODUL-2-MASAUSTU-GELISTIRME altındaki 89 dosya bu MODUL-2-MASAUSTU-GELISTIRME klasörüne taşındı. Görev kimlikleri, kod sürümleri, tarihsel dosya adları, ham CSV'ler, görseller ve raporlar korundu. Depo içindeki eski klasör yolu referansları yeni konuma güncellendi; göreli bağlantılar ayrıca denetlendi.

## Donanım ve mevcut deney referansları

- Aktif masaüstü düzenek kimliği: MOD2-BENCH-01.
- Mevcut ölçüm hattı: ESP32-D2 + ADS1115 No.10 + SCT013 30 A / 1 V.
- Gerektiğinde Modül 1A bias ünitesi ve Modül 1B PZEM dış karşılaştırma birimi kullanılır.
- PZEM karşılaştırma/etiket kaynağıdır; mutlak ground truth olarak kabul edilmez.
- Donanım bağlantıları ve imalatın gerçekleşmiş durumu ilgili IMALAT/IMALAT.md kaydında tutulur.

## İlgili kaynaklar

- [Modül 2 tarihçesi](TARIHCE.md)
- [MOD2-GRV001 görev geçmişi](GOREVLER/MOD2-GRV001/GOREV.md)
- [MOD2-GRV002 PF görev kaydı](GOREVLER/MOD2-GRV002/GOREV.md)
- [MOD2-GRV002 PF deney planı](GOREVLER/MOD2-GRV002/PF-DENEY-PLANI-V1.0.md)
- [Güncel PREBERO durumu](../DURUM.md)
