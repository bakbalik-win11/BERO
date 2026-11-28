# MOD2-GRV002 — Kod incelemesi ve uygulama kararları

- **Tarih:** 2026-11-28
- **Görev:** MOD2-GRV002 — PF ve PF etkili akım ölçümü
- **Belge türü:** Yazılım/kod inceleme kaydı
- **Kaynaklar:** Depodaki MOD2-GRV001 V1.6 teşhis YAML'ı ve 2026-11-28 sohbet aktarımında önerilen TEST4 formülleri
- **Durum:** V1.6 kodu tarihsel referans; TEST4 yalnızca incelenmiş adaydır, uygulanmamıştır.

Bu belge, kodun yalnızca ne yaptığını değil; hangi donanımda, hangi bağlantıyla, hangi girdiyi işlediğini, beklenen çıktısını ve kanıt sınırını açıklar. Bu iki kod parçası aynı görev/sürüm gibi değerlendirilmemelidir.

## 1. Referans yazılım — MOD2-GRV001 V1.6-DIAG1

**Depodaki dosya:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/V1.6/V1.6-DIAG1-A0A1-HAM-RMS-IZLEME.yaml`

### 1.1 Amaç

V1.6 akım kalibrasyonunu ve HA'ya akım yayınlama davranışını değiştirmeden, `ct_clamp` katmanının kalibrasyon öncesi RMS gerilim değerini ayrıca yayınlar. Boşta gürültü ile gerçek yük sinyalini ayırmak ve ham RMS–düzeltilmiş akım ilişkisini gözlemek için teşhis sürümüdür.

Buradaki “ham RMS”, ADS1115'in her ADC dönüşümünü ayrı ayrı yayınlayan ham örnek dizisi değildir. `ct_clamp` tarafından 200 ms örnekleme penceresinde hesaplanmış RMS gerilimidir. `on_raw_value` bu RMS değerini `calibrate_linear` ve K(x) işlemlerinden önce yakalar.

### 1.2 Donanım ve bağlantılar

- ESP: ESP32D2.
- ADC: ADS1115 No.10, I²C adresi `0x48`.
- Akım sensörü: SCT013 30 A / 1 V.
- I²C: ESP32 GPIO21 → SDA; GPIO22 → SCL.
- Besleme: ADS1115 VDD → 3.3 V; ADS1115 GND → ESP GND; ADDR → GND (0x48).
- SCT ölçümü: ADS1115 A0–A1 diferansiyel giriş.
- Ölçüm zinciri: SCT013 → ADS1115 A0–A1 → ESP32D2 / ESPHome → Home Assistant.

Bu YAML, ZMPT101B gerilim kanalını içermez. Dolayısıyla bu dosyadaki açıklamalar ZMPT/ADS A3 bağlantısı olarak yorumlanmamalıdır.

### 1.3 Kod akışı ve işlevler

1. **ADS1115 ham kanal tanımı:** A0–A1 diferansiyel giriş, gain 2.048 V ve 860 SPS olarak yapılandırılır. Sensör `internal: true` olduğundan doğrudan HA varlığı oluşturmaz.
2. **Teşhis şablon sensörü:** `BERO SCT Ham RMS Gerilimi`, volt biriminde ve altı ondalık hassasiyetle yayın yapar. `update_interval: never` olduğu için kendi başına periyodik ölçüm başlatmaz; ct_clamp tetiklemesiyle güncellenir.
3. **ct_clamp ölçümü:** 200 ms örnekleme penceresi ve 1 s güncelleme aralığı kullanır. `on_raw_value` içindeki `x), filtrelerden önceki RMS gerilim değeridir ve teşhis sensörüne aktarılır.
4. **Kalibrasyon ve K(x):** Önce 0→0 ve 1→27.59 doğrusal kalibrasyon uygulanır. Ardından mevcut V1.6 tek fonksiyon modeli `K(x)=26.89 + 5.39·exp(-x/0.882)` ile etkin katsayı baz katsayıya oranlanır. Bu akış V1.6 referansının bir parçasıdır; MOD2-GRV002 PF algoritması değildir.
5. **HA akım çıkışı:** NaN veya 0.030 A ve altı değer 0.000 A olarak yayınlanır; eşik üzerindeki değer V1.6 düzeltilmiş akım olarak yayınlanır.
6. **Kayıt davranışı:** Ham RMS teşhis sensörü `force_update: true` kullanır. Bu, aynı değer tekrarlandığında da HA durum olayı üretir; uzun süreli kayıt Recorder/veritabanı yükünü artırabilir.

### 1.4 Beklenen davranış

- Her ct_clamp güncellemesinde kalibrasyon öncesi RMS gerilim, volt cinsinden teşhis varlığına aktarılır.
- Ana akım sensörü V1.6 kalibrasyon/K(x) zinciri ve 30 mA yayın eşiğiyle çalışmaya devam eder.
- Ham RMS küçük sinyalleri 30 mA akım yayın eşiğinden bağımsız gösterebilir.
- 1 s `update_interval`, 200 ms'lik beş pencerenin birleştirilmesi anlamına gelmez.
- HA `last_changed` aynı değerin tekrarlarını ayrı örnek olarak göstermeyebilir; gerçek olay sıklığı için uygun event/last_updated kaydı gerekir.

### 1.5 Kayıtlı test durumu ve sınırlar

YAML başlığında ESPHome 2026.11.0 ile derlendiği, ESP32D2 üzerinde çalıştırıldığı, API ve ADS1115 0x48 taramasının başarılı olduğu belirtilir. history (39)(1).csv üzerinden 13 eşleşmede ham RMS → V1.6 akım matematiğinin kontrol edildiği kaydedilmiştir. Bu, yazılım matematiğinin ve sensör zincirinin çalıştığına dair kayıtlı kanıttır; tek başına SCT'nin mutlak akım doğruluğunu veya PZEM farkının nedenini kanıtlamaz.

**Sürüm kararı:** V1.6-DIAG1, MOD2-GRV001 tarihsel teşhis sürümüdür. GRV001 kapalıdır; ana V1.6 referansı değiştirilmez. Bu YAML'dan yeni PF algoritması türetilmiş veya bu görevde uygulanmış sayılmaz.

## 2. Sohbette önerilen V1.7-ADS-A3-TEST4 formül adayı

**Kaynak durumu:** TEST4 tam YAML önerisi sohbet aktarımında yer almıştır; bu depoda ayrı bir çalışan firmware sürümü olarak bulunmaz. Bu belge formülün ve veri akışının teknik incelemesini kaydeder. Derleme, cihaza yükleme, HA doğrulaması veya fiziksel test yapıldığı iddia edilmez.

### 2.1 Önerilen işlev

Aktarımda iki aşamalı bir hesap önerilmiştir:

- `pf_est = clamp(0.50 + (I_input - 0.030) × (0.50 / 0.220), 0.65, 1.00)`
- `f_PF = clamp(1.4234 × pf_est - 0.4408, 0.45, 1.05)`
- `I_corrected = I_input × f_PF`

Amaç, akım seviyesine göre bir indeks üretmek, bu indeksten düzeltme katsayısı hesaplamak ve mevcut akım değerini düzeltmektir.

### 2.2 Girdi kaynağı ve temel hata

İncelenen YAML akışında `I_input`, `bero_akim_a0_a1_internal` sensörünün state değeridir. Bu değer ham ADC örneği veya ham SCT RMS değildir; önceki `calibrate_linear` ve V1.6 K(x) filtrelerinden geçmiş akım çıktısıdır. Değişkenin `i_raw` olarak adlandırılması onu ham veri yapmaz.

Formül, ZMPT101B/ADS1115 A3 gerilim ölçümünü, zaman eşlemeli gerilim-akım örneklerini veya aktif gücü kullanmaz. Dolayısıyla `pf_est` gerçek ölçülmüş PF değildir. Akım seviyesinden türetilmiş ampirik bir düzeltme indeksidir.

### 2.3 İnceleme girdileri ve hesap kontrolü

Sohbet aktarımındaki değerlerle hesaplanan sonuçlar:

| Çalışma noktası | V1.6 işlenmiş akım girdisi | Aktarılan PZEM PF | Aktarılan PZEM/ESP oranı | Formülün pf_est çıktısı | f_PF | Düzeltilmiş akım |
|---|---:|---:|---:|---:|---:|---:|
| Tek LED | 0.1074 A | 0.660 | 0.4967 | 0.6759 | 0.5213 | 0.0560 A |
| Çift LED | 0.1576 A | 0.729 | 0.5993 | 0.7900 | 0.6837 | 0.1077 A |
| PF≈1 formül noktası | 0.4475 A | 1.000 | 0.9821 | 1.0000 | 0.9826 | 0.4397 A |

PF≈1 satırındaki 0.4475 A, sohbetin son formül özetinde kullanılmıştır. history (49) özetinde verilen 0.464 A ESP medyanıyla aynı pencere/istatistik olduğu doğrulanmamıştır.

Çift LED noktasında formülün ürettiği `pf_est=0.790`, aktarılan PZEM PF medyanı 0.729'dan farklıdır. Bu nedenle formül kendi akım-tabanlı PF indeksini kullanarak gözlenen PZEM/ESP oranını tutarlı biçimde yeniden üretmemektedir. PZEM PF değerleri doğrudan formüle verilirse elde edilebilecek uyum, BERO'nun PZEM olmadan aynı PF'yi ölçebildiğini göstermez.

### 2.4 Donanım, bağlantı ve beklenen davranış değerlendirmesi

- **Hedef platform:** Sohbet aktarımındaki TEST4 taslağı, ESP32D2 / ADS1115 No.10 akım zincirini ve ZMPT101B'nin ADS1115 A3_GND gerilim kanalını aynı yapılandırmada ele almayı hedeflemiştir.
- **Akım yolu:** SCT013 → ADS1115 A0–A1 diferansiyel → ct_clamp RMS → V1.6 kalibrasyon/K(x) → akım state'i.
- **Gerilim yolu:** ZMPT101B çıkışı → ADS1115 A3_GND ölçüm kanalı → gerilim RMS/ölçek. Aktarılan testte K=644.8 kullanılmıştır. ZMPT kartının besleme, OUT, GND ve fiziksel izolasyon bağlantı ayrıntıları bu kod inceleme kaydında bağımsız olarak doğrulanmış değildir; kablo/pin eşlemesi tahmin edilmemelidir.
- **Beklenen yazılım çıktısı:** Taslak, mevcut akıma bir düzeltme çarpanı uygulayıp düzeltilmiş akım yayınlamak ve gerilim kanalını ayrıca göstermek istemektedir.
- **Gerçek davranış sınırı:** PF indeksi gerilim ve faz bilgisini kullanmadığından ZMPT kanalı eklense bile bu formülün PF tahminine katkısı yoktur. Aynı akım büyüklüğündeki iki farklı yük farklı PF'ye sahip olabilir; bu model bu ayrımı yapamaz.

### 2.5 Karar

**TEST4 uygulanmayacak; çalışan/başarılı YAML sürümü olarak arşivlenmeyecek.** Kod fikri reddedilmiş bir deneme/aday olarak bu inceleme belgesinde korunur. Formül ileride yalnızca açıkça “akım seviyesine bağlı ampirik düzeltme” adıyla, ayrı bir deney hipotezi olarak yeniden ele alınabilir. Gerçek PF hesabı olarak sunulamaz.

MOD2-GRV001 V1.6 değiştirilmez. PF araştırması MOD2-GRV002 altında sürer. Yeni bir düzeltme firmware'i için farklı yük ailelerinden veri, eğitimden ayrı doğrulama noktası ve derleme/cihaz test kanıtı gerekir.

## 3. Bir sonraki kodlama için zorunlu açıklama standardı

MOD2-GRV002 altında oluşturulacak her yeni YAML dosyası kendi başlığında en az şunları içermelidir:

1. **Amaç:** Hangi fiziksel soruyu veya yazılım işlevini test ettiği.
2. **Kimlik:** Modül, görev, sürüm, ESP fiziksel envanter kimliği ve ESPHome `name`.
3. **Donanım:** ESP modeli, ADC modeli/numarası/adresi, sensör modeli ve kullanılan kanallar.
4. **Bağlantılar:** GPIO/I²C/UART pinleri, analog kanal eşlemesi, besleme ve ortak GND/izolasyon notları. Bilinmeyen bağlantı açıkça “doğrulanmadı” olarak yazılır.
5. **Veri akışı:** Ham sensör girdisinden filtre/kalibrasyon/fonksiyonlara ve HA çıkışına kadar sıra.
6. **Parametre gerekçesi:** Örnekleme penceresi, update aralığı, gain, katsayı, eşik ve bunların hangi deneyden geldiği.
7. **Beklenen davranış:** Hangi entity'nin hangi birim ve sıklıkta ne yayınlaması gerektiği; sıfır/NaN/limit davranışı.
8. **Test durumu:** YAML sözdizimi, ESPHome derlemesi, cihaza yükleme, HA kontrolü ve fiziksel test ayrı ayrı işaretlenir.
9. **Kanıt bağlantıları:** Ham log/CSV, analiz raporu, sonuç yorumu ve karar bağlantıları.

Bu standart, YAML başlığına açıklama eklemek içindir; tarihsel YAML'lar geriye dönük düzenlenmez. Yeni sürüm oluşturulursa önceki sürüm korunur ve yeni dosya tam YAML olarak kaydedilir.

## 4. İlgili kayıtlar

- [ZMPT/ADS1115 ve LED PF ön sonuçları](DENEYLER/ZMPT-ADS-A3-LED-PF-ARA-SONUC-2026-11-28.md)
- [MOD2-GRV002 görev kaydı](GOREV.md)
- [PF deney planı V1.0](PF-DENEY-PLANI-V1.0.md)
- [MOD2-GRV001 V1.6-DIAG1 YAML](../MOD2-GRV001/V1.6/V1.6-DIAG1-A0A1-HAM-RMS-IZLEME.yaml)
