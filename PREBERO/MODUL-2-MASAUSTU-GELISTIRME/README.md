# Modül 2 – Masaüstü Geliştirme Laboratuvarı

**Kalıcı rol:** BERO'nun genel amaçlı masaüstü geliştirme ve deney alanı.

Modül 2; sensör, ADC, akım/gerilim ölçümü, PF, ZMPT, örnekleme, ESP32 yazılımı, veri toplama, RS485/Modbus ve cihaz davranışı algılama çalışmalarının geliştirildiği laboratuvardır. Tek bir ürün veya ölçüm türüyle sınırlı değildir. Ürünleşen çözümler kendi ürün modüllerine devredilir; Modül 2 yeni hedeflerle devam eder.

## Aktif geliştirme alanları

- [Çamaşır Makinesi – Modül 3 ürün geliştirmesi](CALISMA-ALANLARI/CAMASIR-MAKINESI/README.md)
- [Bulaşık Makinesi – ön geliştirme alanı](CALISMA-ALANLARI/BULASIK-MAKINESI/README.md)

## Deney arşivi ve görev kayıtları

MOD2-GRV001 ve MOD2-GRV002'nin tüm tarihsel kayıtları, kod sürümleri, YAML dosyaları, logları, CSV verileri, raporları ve tarihçesi bu klasör ağacında korunur:

- [Modül 2 hedefleri ve teknik kapsam](HEDEFLER.md)
- [Modül 2 tarihçesi](TARIHCE.md)
- [MOD2-GRV001](GOREVLER/MOD2-GRV001/GOREV.md)
- [MOD2-GRV002](GOREVLER/MOD2-GRV002/GOREV.md)

- [MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi](GOREVLER/MOD2-GRV003/GOREV.md) — ana görev açık; 5 A / 15 A fiziksel konfigürasyon testleri bekleniyor. **AKIM-KATSAYI-TEST-0.2 bağımsız akım ölçer alt çalışması K=27.0829 A/V ile tamamlandı.** [Kapanış raporu](GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).
- [MOD2-GRV003 — Deney 2: ZMCT103C ham sensör çıkışı](GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-ZMCT103C-HAM-SENSOR-OKUMA-DENEY-2.md) — DMM ve osiloskopla ham analog çıkış gözlemi; ESP32/ADC aşaması henüz yapılmadı.
- [MOD2-GRV003 — Deney 3: FNIRSI SCT / trafo dalga ve yük gözlemleri](GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-FNIRSI-SCT-TRAFO-FAZ-VE-YUK-GOZLEMLERI.md) — iki kanallı ham dalga gözlemi; ADS1115/PF hesabı yapılmadı.
- [PF deney planı](GOREVLER/MOD2-GRV002/PF-DENEY-PLANI-V1.0.md)

**Taşıma kaydı (2026-11-28):** Önceki klasör adındaki 89 dosya bu kalıcı klasöre taşındı. Görev kimlikleri, sürümler, dosya adları, ham CSV'ler, görseller ve tarihsel raporlar korundu. Depo içindeki eski klasör yolu referansları yeni konuma güncellendi.

## Ortak PREBERO şablonları

Modül 2'ye özgü kod ve deney raporu şablonları aşağıdaki `SABLONLAR/` klasöründe korunur. Diğer modüllerle ortak kullanılan görev, imalat, tarihçe ve genel kod başlık şablonları ise [PREBERO ortak şablon merkezindedir](../SABLONLAR/README.md).

## Kod ve rapor zorunluluğu

Modül 2'de her kod/YAML dosyası amacını, kapsamını, görev/sürüm/test kimliğini, donanım ve gerçek bağlantıları, parametreleri, beklenen davranışı ve sınırlamalarını kendi başlığında açıklar.

Her test raporu deney amacını, test edilen kod sürümünü, donanım/bağlantı düzenini, yöntemi, ham veri ve log kaynaklarını, gerçek çıktıyı, çıktının yorumunu, sonucu, sınırlamaları ve alınan kararı içerir. Başarılı kodun temsili gerçek log örneği ve satır yorumları da saklanır. Başarısız ve sonuçsuz denemeler silinmez.


## Dondurulmuş masaüstü referansı — M2-REF-01

- **Adı:** BERO Masaüstü Enerji Ölçüm Modülü.
- **Kimlik:** `M2-REF-01`.
- **Kullanım:** Modül 2 masaüstü testlerinde sabit elektriksel ölçüm referansı olarak kullanılacaktır; yeni sensör ve algoritma deneyleri bununla karşılaştırılır.
- **Durum:** Referans konfigürasyonu donduruldu. Akım/gerilim/güç/PF katsayıları rutin deneyler sırasında değiştirilmez.
- **Kayıt:** [M2-REF-01 teknik tanımı ve YAML](REFERANS/M2-REF-01-BERO-MASAUSTU-ENERJI-OLCUM/README.md).
- **Ürün ayrımı:** Çamaşır makinesi Modül 3, bulaşık makinesi Modül 4 ürün hedefidir. Ses/titreşim geliştirmeleri önce Modül 2'de ayrı deney kollarında yürütülür.


- [MOD2-GRV004 — ESP32-S3 RS485/WLED çok kanallı LED kontrol araştırması](GOREVLER/MOD2-GRV004/GOREV.md) — 2 adet Waveshare ESP32-S3-RS485-WLED kartı, toplam 4 bağımsız LED veri çıkışı hedefi; önce PREBERO'da Wi-Fi'siz RS485/Modbus ve yazılım testleri. Oda LED şeritleri ve saha güç kaynakları BERO aşamasına bırakıldı. Donanım tedariki ve test henüz doğrulanmadı.

- [MOD2-GRV005 — ADS1115 çift kanal / iki ESP32 karşılaştırması](GOREVLER/MOD2-GRV005/GOREV.md) — 5A/1V ve 15A/1V için tek ADS MUX, tek kanal ve iki bağımsız ESP32 düzenleri.
- [MOD2-GRV006 — SCT013 sensör portföyü karşılaştırmaları](GOREVLER/MOD2-GRV006/GOREV.md) — 30A/1V ↔ 15A/1V, 100A sınıfı ↔ 15A/1V ve 100A sınıfı ↔ 30A/1V; 100A çıkış oranı doğrulama bekliyor.


## 2026-12-28 — SCT013 sensör portföyü ilk kullanım standardı

Aynı ESP32 + aynı ADS1115 üzerinde sensörler sırayla test edilerek ham RMS karşılaştırması yapıldı. İlk BERO yerleşim kararı: ana pano 100A/1V; mutfak fırını/yüksek güçlü özel hatlar 30A/1V; standart ev hatları 15A/1V; mevcut 3 adet 5A/1V özel masaüstü/hassas deneyler için korunur. Ölçüm amper katsayısıyla değil ham RMS gerilimiyle karşılaştırıldı. Burden bilgileri ve ölçüm sınırlamaları için [MOD2-GRV006 raporuna](GOREVLER/MOD2-GRV006/RAPOR/2026-12-28-SCT013-AYNI-ESP32-ADS1115-HAM-RMS-PORTFOY-SONUCLARI.md) bakınız.
