# M2-REF-01 — BERO Masaüstü Enerji Ölçüm Referansı

**Modül:** 2 — Masaüstü Geliştirme Laboratuvarı  
**Referans adı:** BERO Masaüstü Enerji Ölçüm Modülü  
**Kimlik:** `M2-REF-01`  
**Durum:** DONDURULDU — masaüstü deneylerinde kullanılacak referans düzen  
**Kaynak görev:** `MOD2-GRV003`

## Amaç

Bu modül, BERO laboratuvarında akım, gerilim, aktif güç, görünür güç ve güç faktörü ölçümlerini bir arada değerlendirmek için oluşturulmuş masaüstü referans ölçüm düzeneğidir. Yeni sensör, ADC, ESP32 yazılımı ve ölçüm algoritması deneylerinde karşılaştırma/başlangıç platformu olarak kullanılacaktır.

Bu bir çamaşır veya bulaşık makinesi nihai ürünü değildir. Modül 2'nin kalıcı laboratuvar referansıdır.

## Kilitlenen kapsam

- SCT akım ölçümü ve `K=27.0829 A/V` katsayısı.
- RN gerilim ölçümü ve `1420.4` başlangıç ölçeği.
- `+78.96°` deneysel faz düzeltmesi.
- 200 ms ölçüm penceresi ve yaklaşık 1 saniyelik ana çevrim.
- Boşta davranışı ve PF geçerlilik bayrağı mevcut kaynak sürümünün uyguladığı şekilde korunur.
- PZEM yalnızca harici karşılaştırma referansıdır; firmware tarafından okunmaz.

**Karar:** Bu parametreler sırf PZEM'e her noktada yüzde yüz eşitlik sağlamak amacıyla yeniden ayarlanmayacaktır. Ölçüm sistemi test edilen yüklerde yeterince yakın ve tekrarlanabilir sonuç vermiştir. Yeni deneyler önce bu referansla karşılaştırılacaktır.

## Donanım ve bağlantı özeti

- ESP32D2; ESPHome cihaz adı: `esp32d2`.
- I²C: GPIO21 SDA, GPIO22 SCL, 400 kHz.
- Akım ADS1115: `0x48`, A0-A1 diferansiyel, PGA ±2.048 V.
- Gerilim ADS1115: `0x49`, A0-GND, PGA ±2.048 V.
- Her iki ADS1115 aynı I²C hattını paylaşır; dönüşümler eşzamanlı değildir.
- Her iki ADC için 860 SPS single-shot ayarı kullanılır.
- Besleme 3.3 V ve GND ortak referanstır.
- SCT A0/A1 fiziksel polaritesi korunmalıdır. Uçlar yer değiştirilmeden önce mevcut fiziksel bağlantı etiketlenmelidir.
- Gerilim girişine bağlı analog koşullandırma/izole trafo zinciri mevcut fiziksel kurulumdaki haliyle korunur; bu belge şema doğrulaması yerine geçmez.

## Yazılım ve kaynak

- Referans YAML: [esp32d2.yaml](esp32d2.yaml)
- Kaynak sürüm: `AKIM-KATSAYI-TEST-0.3-FINAL-ACIKLAMA-REV1`
- Kaynak görev: [MOD2-GRV003](../../GOREVLER/MOD2-GRV003/GOREV.md)
- Kaynak test raporu: [78.96° final test raporu](../../GOREVLER/MOD2-GRV003/RAPOR/2026-12-06-BERO-FINAL-TEST-78-96-FAZ-SONUCLARI.md)
- Derleme kaydı: [0.3 final derleme kaydı](../../GOREVLER/MOD2-GRV003/RAPOR/2026-12-06-AKIM-KATSAYI-TEST-0.3-FINAL-DERLEME-KAYDI.md)

Bu referans kopyası kaynak YAML'ın hesaplama mantığını değiştirmez; yalnızca dosya başlığında referans kimliği belirtilmiştir. Kaynak kodun eski sürümü ve görev kayıtları korunur.

## Doğrulama kapsamı ve sınırlar

Kaynak sürüm için kullanıcı derleme başarısını teyit etmiştir. Ayrı yük testi raporunda 64 eşleşmiş aktif güç, 71 gerilim, 44 akım ve 18 PF karşılaştırması bulunur. Ev yükü bölümünde aktif güç ortalama biası +%1.12, gerilim ortalama farkı -0.135 V, PF ortalama mutlak farkı 0.0188 olarak raporlanmıştır.

PZEM bu sonuçlarda karşılaştırma referansıdır; mutlak laboratuvar standardı olarak kabul edilmez. BERO'nun her dinamik geçişte PZEM ile aynı anda aynı state'i yayınlaması beklenmez; ölçüm penceresi ve cihazların yayın/ortalama davranışları farklı olabilir.

Bu kayıt, Modül 2 masaüstü referansının dondurulduğunu belirtir. Her yeni donanım veya yazılım değişikliği ayrı deney/sürüm olarak açılır; bu referans dosyası üzerine yazılmaz.

## Ürün modüllerine ayrım

- **Modül 2:** Kalıcı masaüstü geliştirme ve referans laboratuvarı. Genel sensör/ADC/ölçüm denemelerinde M2-REF-01 kullanılabilir.
- **Modül 3:** Çamaşır makinesi ürünü. Ses ve titreşim sensörleri ile makine çalışma evresi algılama geliştirmesi burada ürün hedefine dönüşecektir; ön geliştirme Modül 2'de yürütülür.
- **Modül 4:** Bulaşık makinesi ürünü. Ses ve titreşim sensörleri ile program/çalışma evresi algılama geliştirmesi burada ürün hedefine dönüşecektir; ön geliştirme Modül 2'de yürütülür.

## Beklenen kullanım

Masaüstü testlerinde M2-REF-01 mevcut referans konfigürasyonu olarak çalıştırılır. Yeni sensör/ADC veya algoritma denemeleri aynı koşullarda bu modülle karşılaştırılır. Referansın kendisi değiştirilmez; değişiklik gerekiyorsa yeni referans revizyonu açılır ve eski sürüm saklanır.
