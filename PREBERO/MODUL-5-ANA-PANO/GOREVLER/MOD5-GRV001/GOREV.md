# MOD5-GRV001 — BERO Enerji Ölçer: ölçüm çekirdeği ve HA veri gözlemi

- **Açılış tarihi:** 2026-11-30
- **Güncel mimari:** [MIMARI-V1.0.md](MIMARI-V1.0.md)
- **Durum (2026-12-02):** DS-0.3B RN-only kodu ESPHome 2026.11.1 ile derlenmiş/yüklenmiş ve ESP32D2 üzerinde runtime üretmiştir. İlk kısa kayıtta 58/58 pencere geçerli, I2C hatası 0'dır. DS-0.3B uzun süreli kabul/kalibrasyon testi değildir. DS-0.3A ayrı kaynak sürümü olarak korunur; bu başarılı runtime kaydı DS-0.3B'ye aittir.
- **Modül:** MODÜL 5 — Ana Pano
- **Ürün:** ESP32-P4 tabanlı bağımsız BERO Enerji Ölçer

## 1. Görev amacı

RN130024 gerilim trafosu ve SCT013 akım sensörü etrafında, ESP32-P4 ile çalışan bağımsız enerji ölçer altyapısını katmanlı biçimde kurmak. İlk geliştirme ekransız P4 kartında yapılır; PREBERO aşamasında Wi-Fi üzerinden Home Assistant'a veri aktarılır. BERO saha mimarisinde haberleşme RS485 olarak ayrıştırılır. 7 inç ekranlı P4 kartı daha sonraki yerel görüntüleme aşamasına ayrılmıştır.

Görev mimarisi ve geliştirme sırası [MIMARI-V1.0.md](MIMARI-V1.0.md) belgesinde tanımlıdır. Bu görev dosyası uygulama durumunu ve geçiş koşullarını takip eder.

## 2. Kapsam ve sınırlar

İlk geliştirme sırası:
1. Donanım envanterini ve mevcut Codex P4 kaynak kodunu incelemek.
2. RN130024 trafo kimliği, veri sayfası, primer/sekonder pinleri ve gerçek VA değerini doğrulamak.
3. RN sekonderi için güvenli analog ön uç ve ADC yolunu tasarlamak.
4. Gerilim kanalında Vrms ve ölçüm kalite istatistiklerini üretmek.
5. Wi-Fi üzerinden PREBERO/Home Assistant gözlemini kurmak.
6. Daha sonra SCT013 akım kanalını, Irms ölçümünü ve zaman eşlemeli örnekleme yeterliliğini ele almak.
7. Aktif güç/enerji, RS485 ve yerel ekranı kendi geçiş kapılarında geliştirmek.

**İlk aşamada yapılmayacaklar:**
- Osiloskop verisini ilk Vrms firmware yolunun zorunlu girdisi yapmak.
- İki ZMPT101B ile iki kanal veya iki P4 kartı karşılaştırması.
- PF, cosφ, faz düzeltmesi veya PF kalibrasyonu.
- 7 inç ekran firmware'i.
- Saha RS485 uygulaması.

ZMPT101B mevcut MOD2-GRV002 deneyinde korunur. MOD5 ilk gerilim yolunda RN130024'ü birincil aday olarak ele alır; ZMPT101B ileride ayrı karar ile alternatif/karşılaştırma seçeneği olabilir. MOD2-GRV002 kodu, sonuçları ve açık işleri bu görev kapsamında değiştirilmez.

## 3. Mimari ilkeler

- RN130024'ün VA değeri ve pinleri fiziksel ürün/datasheet doğrulaması olmadan varsayılmaz. Fiziksel etiket fotoğrafı 2 VA / 0–12 VAC bilgisini doğruladı; ürün sayfası kod farkı not edildi. Pin eşlemesi ayrıca doğrulanacak.
- Trafo sekonderi ADC'ye doğrudan bağlanmaz; koruma, ölçekleme, bias ve filtreleme seçilen ADC'nin gerçek sınırlarına göre tasarlanır.
- ESP32-P4 işlemci kartı, ADC ölçüm yeterliliğinin kanıtı değildir. ADC modeli, giriş aralığı, gürültü ve örnekleme özellikleri ayrıca doğrulanır.
- İleride aktif güç hesaplanacaksa gerilim ve akım örneklerinin zaman eşlemesi gerekir. ADS1115 çoklayıcılı girişleri eşzamanlı örnekleme sayılmaz.
- Ölçüm çekirdeği; Wi-Fi, RS485 ve ekran katmanlarından bağımsız kalır.
- PZEM-004T karşılaştırma referansıdır; mutlak doğru veya ürünün zorunlu bileşeni değildir.
- Ölçüm doğruluğu, donanım bağlantısı, katsayı ve test sonucu kanıtlanmadan iddia edilmez.

## 4. İlk uygulama için gerekli girdiler

- Ekransız ESP32-P4 kartının tam model/revizyonu.
- RN130024 fiziksel etiketi, üretici veri sayfası, VA değeri ve pin eşlemesi.
- Kullanılacak ADC'nin tam modeli/kartı.
- Codex tarafından oluşturulan mevcut P4 kaynak kodu.
- Güvenli düşük gerilimli test düzeneği ve kullanılacak referans ölçüm cihazları.

Bu girdiler geldikten sonra önce mevcut kodun dosya/fonksiyon bazında veri akışı çıkarılır; kod baştan yazılmaz. Pin ve devre değerleri gerçek donanım doğrulanmadan verilmez.

## 5. Başarı ve geçiş ölçütleri

| Aşama | Tamamlanma kanıtı |
|---|---|
| Envanter/kod inceleme | Kart ve ADC kimliği, trafo datasheet/pinleri, kaynak kod veri akış haritası |
| RN gerilim yolu | Güvenli ve hesaplanmış analog ön uç; bağlantı kaydı |
| Vrms | Zaman penceresi, örnek sayısı ve kalite istatistikleriyle gerçek ölçüm logu |
| HA | Vrms ve kalite alanlarının zaman damgalı biçimde HA'da gözlenmesi |
| Akım | SCT013 analog ön uç ve Irms için ayrı test/rapor |
| Aktif güç/enerji | Zaman eşlemeli edinim yeterliliği ve karşılaştırmalı test kanıtı |
| RS485 / ekran | Ayrı saha haberleşme ve yerel UI test kayıtları |

DS-0.2 kapsamında ESP32D2 + ADS1115 iki-kanal runtime döngüsü çalıştırılmış ve ayrı log/raporla kaydedilmiştir; bu, ölçüm doğruluğu, kalibrasyon veya ürün kabulü değildir. DS-0.3A henüz derlenmemiş/yüklenmemiştir. Bu görevde her deney basamağı kendi logu ve yorumlu raporuyla doğrulanır; tasarım/plan kaydı çalışma sonucu veya başarı iddiası sayılmaz.

## 6. Ek deney kolu — FNIRSI iki kanallı osiloskop

Kullanıcı, trafo sekonderindeki gerilim dalgasını ve SCT013 akım sinyalini FNIRSI 2D15P üzerinde iki kanalda aynı anda görerek osiloskop kullanımını öğrenmek, yük dalga biçimlerini ve faz ilişkisini incelemek istiyor. Bu çalışma ayrı deney planında yürütülür: [DENEY-PLANI-OSILOSKOP-V1.0.md](DENEY-PLANI-OSILOSKOP-V1.0.md).

Sıra: (A) yalnız trafo gerilim kanalı ve trigger/ölçek ayarları; (B) yalnız SCT013 çıkışı ve sinyal kararlılığı; (C) güvenli bağlantı doğrulandıktan sonra iki kanal birlikte. İlk hedef PF hesaplamak değil, iki sinyalin güvenilir ve tekrarlanabilir gözlemidir. Osiloskopta faz farkı gözlemi gerçek PF ile eşitlenmez; bozulmuş dalgalarda True PF için zaman eşlemeli sayısal örneklerden P, Vrms ve Irms gerekir.

FNIRSI'nin bataryalı olması kanal girişlerinin galvanik izolasyonunu kanıtlamaz. Kanal ground topolojisi, prob ve sensör referansları doğrulanmadan CH1/CH2 birlikte bağlanmaz; şebeke primeri doğrudan osiloskopa bağlanmaz.

## 7. Kayıt düzeni

Görev altında aşağıdaki kayıtlar sürüm ve deneme bazında tutulur:
- `KOD/`: incelenen ve geliştirilen P4 kaynak sürümleri.
- `LOG/`: derleme, seri port, cihaz ve HA logları.
- `VERI/`: ham örnekler ve ölçüm CSV dosyaları.
- `RAPOR/`: test yöntemi, sonuç, grafik, yorum, sınırlama ve karar.

Başarılı, başarısız ve sonuçsuz denemeler korunur. Her rapor gerçek donanım modelini, bağlantıları, kod sürümünü ve beklenen davranışı belirtir.

## 8. ZMPT101B'nin ilk gerilim yolunda kullanılmaması — 2026-11-30

MOD5-GRV001'in ilk gerilim ölçüm yolunda ZMPT101B hazır modülü kullanılmayacaktır. Bunun nedeni modülün arızalı olduğunun kanıtlanması değil, 2026-11-30 osiloskop gözlemlerinde çıkışın güvenilir ve tekrarlanabilir biçimde karakterize edilememesidir: yaklaşık 1,83–2,00 Vpp göstergeleri, sinüs üzerinde tekrarlayan dar pozitif darbeler ve farklı yakalamalarda 26,095–66,560 Hz arasında değişen otomatik frekans okumaları görüldü. Bu frekans göstergeleri 50 Hz'i doğrulamamaktadır; ölçüm/trigger etkisi ile gerçek sinyal davranışı henüz ayrıştırılmamıştır. RMS göstergeleri de kalibrasyonlu ve izlenebilir bir sonuç olarak kabul edilmemiştir.

İlk MOD5 Vrms aşamasında daha yalın ve kontrol edilebilir bir yol tercih edilir: fiziksel etiketi **EL-KOM RN130024, 2 VA, 230 VAC / 0–12 VAC** olarak okunan trafonun sekonderi karakterize edilir; analog ölçekleme, koruma ve mevcut breadboard bias yapısı kullanılarak ADC girişine uygun sinyal hazırlanır. Mevcut bias yeniden tasarlanmayacaktır; seviyesi ve bağlantısı doğrulanacaktır. Trafo sekonderi ADS1115'e doğrudan bağlanmaz. Gerçek boşta/yük altı sekonder gerilimi ölçülmeden direnç bölücü değeri kesinleştirilmez.

Bu karar yalnız MOD5'in ilk gerilim yoluna aittir. ZMPT101B'nin MOD2-GRV002 içindeki deney geçmişi ve açık işleri korunur; MOD2 görevi kapatılmaz veya bu kayıtla değiştirilmez. Ayrıntılı gözlem, sayısal ekran okumaları, güvenlik sınırları ve sonraki deney adımları: [ZMPT101B çıkış gözlemi ve RN gerilim yolu kararı](DENEYLER/2026-11-30-ZMPT101B-CIKIS-GOZLEMI-VE-RN-GERILIM-YOLU-KARARI.md).

**Durum:** RN tabanlı analog ön uç tasarım/deney aşamasına geçilecek; henüz devre kurulmuş, ADS1115'te ölçülmüş veya Vrms doğrulanmış değildir.


## 9. ZMPT101B yük altında osiloskop gözlemi — 2026-12-01

2026-12-01 oturumunda kullanıcı, sensörün osiloskopa doğrudan bağlı olduğunu ve arada formül/katsayı bulunmadığını belirtti. FNIRSI 2D15P ekranlarında yük altında yaklaşık 50 Hz sinüzoidal bileşen gözlendi. Fotoğraflardan okunan örnekler: 57 W notlu yakalamalarda yaklaşık 28–28.7 mVpp / 9.7–10.0 mVrms; 157 W notlu yakalamalarda yaklaşık 76–76.7 mVpp / 27.3 mVrms; boşta yaklaşık 6.33 mVpp / 0.47 mVrms. 100 W notlu yakalamada frekans ekranı 50.226 Hz gösterdi ve kullanıcı bu yükün altında otomatik frekans göstergesinin daha oynak olduğunu belirtti. Bazı periyot geçişlerinde dar sivri izler görüldü. Değerler fotoğraf okumasıdır; prob/kanal ayarları ve yük koşulları her görüntü için bağımsız doğrulanmadığından kalibrasyon eğrisi sayılmaz.

Bu yeni gözlem, önceki “ZMPT çıkışı güvenilir karakterize edilemedi” değerlendirmesini günceller: yük altında yaklaşık 50 Hz dalga artık gözlenmiştir. Bununla birlikte ZMPT'nin MOD5 ilk gerilim yolunda kullanılmaması yönündeki geçici mimari karar henüz değiştirilmemiştir. ZMPT arızalı ilan edilmemiştir. ADS1115/MCP ADC denemelerindeki başarısızlığın frekans kararsızlığından kaynaklandığı kanıtlanmamıştır; örnekleme hızı/zamanlaması, giriş aralığı, bias, referans, MUX ve RMS algoritması ayrı test edilmelidir.

Ayrıntılı ekran okumaları, hipotez, sınırlamalar ve kontrollü tekrar adımları: [2026-12-01 ZMPT101B yük altında frekans ve çıkış gözlemi](DENEYLER/2026-12-01-ZMPT101B-YUK-ALTINDA-FREKANS-VE-CIKIS-GOZLEMI.md).

**Durum:** Ön gözlem kaydedildi. ADC doğrulaması, kalibrasyon ve MOD5 mimari kararının değiştirilmesi bekliyor.


## 10. RN130024 analog ön uç breadboard ve bias gözlemi — 2026-12-01

R1=100 kΩ ve R2=5,6 kΩ ile kurulan bölücüde, C1 ve bias bağlı değilken osiloskopta yaklaşık 1,01–1,02 Vrms, 2,62–2,77 Vpp ve 49,985–49,996 Hz ekran okumaları görüldü. Kullanıcı sekonderde 18,3 VAC yüksüz ölçüm bildirdi; bu gerilimle ideal bölücü hesabı yaklaşık 0,97 Vrms verir. Hesap/ölçüm farkı açıklanmış değildir. Bias orta noktası multimetrede 1,65 V DC olarak bildirildi; ayrı bir biaslı yakalamada yaklaşık 200 mVpp AC salınım gözlendi. Farklı bağlantı durumlarına ait ekran değerleri birbiriyle birleştirilmemelidir.

10 µF/50 V C1 eklendiğinde sinyal bozulduğu bildirildi; C1'in breadboard üzerindeki iki düğümü, DC polaritesi ve osiloskop referansı henüz kesin doğrulanmadı. C1'li düzen ADC'ye hazır değildir. İki ayrı ADS1115 kullanarak RN gerilim ve SCT013 akım kanallarını ayırma fikri yalnızca sonraki oturum planıdır; bağlantı/örnekleme testi yapılmadı. Ayrıntılı sayısal kayıt, yorum ve sonraki adımlar: [RN130024 analog ön uç breadboard ve bias gözlemi](DENEYLER/2026-12-01-RN130024-ON-UC-BREADBOARD-VE-BIAS-GOZLEMI.md).

**Durum:** Ön karakterizasyon kısmen gözlendi. C1 bağlantısı, güvenli analog ön uç ve ADC giriş uygunluğu doğrulanmadan ADS1115 bağlantısı veya Vrms doğrulaması yapılmış sayılmaz.


## 11. C1 sonrası sinyal düzeltmesi — 2026-12-01

İlk C1 bağlantı denemesinde sinyal bozulması görülmüştü. Sonraki düzeltmeden sonra kullanıcının paylaştığı net FNIRSI osiloskop görüntüsünde dalga biçimi düzgün; önceki bozulma giderilmiş durumdadır. Bu artık açık sorun olarak takip edilmeyecektir. Osiloskopta düzgün sinyal görülmesi ADC giriş aralığı, DC ofset, koruma, örnekleme veya Vrms doğrulamasının tamamlandığı anlamına gelmez. Ayrıntı: [RN130024 analog ön uç breadboard ve bias gözlemi](DENEYLER/2026-12-01-RN130024-ON-UC-BREADBOARD-VE-BIAS-GOZLEMI.md).


## 12. Direnç genliği optimizasyonu ve tek ADS1115 yönü — 2026-12-01 akşam

Kullanıcı, son biaslı osiloskop görüntüsündeki sinyal genliğini mevcut 100 kΩ seri dirençten daha düşük değer seçerek artırmayı değerlendirdi. Mevcut direnç düzeni R1=100 kΩ seri, R2=5,6 kΩ olarak ele alınıyor. Henüz direnç değiştirilmedi; 33 kΩ ilk deney adayı, ölçüm sonucuna göre 22 kΩ veya eldeki başka bir değer denenebilir. Değer teorik hesapla kesinleştirilmeyecek; her denemede yalnız R1 değiştirilecek ve osiloskop ölçümüyle karar verilecek. Başlangıç referansı son görüntü: Vrms=1,69 V (DC bias dâhil), Avg=1,700 V, Vpp=200,00 mV, Vmax=1,78 V, Vmin=1,58 V. Ekranda frekansın sayısal değeri görünmüyor. Zaman tabanı 50 ms/div, örnekleme göstergesi 312,5 kSa/s.

**Bir sonraki oturumun ilk işi:** Mevcut 100 kΩ R1 yerine 33 kΩ tak; R2=5,6 kΩ, C1 ve mevcut bias yapısını değiştirmeden aynı ölçüm noktasında Vpp, Vmax, Vmin, Avg ve Vrms değerlerini kaydet. Sonuca göre 22 kΩ veya başka direnç değeri dene. Amaç en yüksek genliği körlemesine elde etmek değil, ADS1115 için uygun ve kırpılmayan sinyali ölçerek seçmektir.

**ADC mimarisi kararı:** İki ADS1115 planı şimdilik bırakıldı; önce tek ADS1115 ile çözüm aranacak. Gerilim için A2–GND girişi değerlendiriliyor. A2'ye bağlanacak nokta yalnız 1,65 V DC bias değil, bias üzerine AC sinyalin bindirildiği birleşik çıkış noktasıdır. ADS1115 GND'nin ESP32 GND'ye bağlı olduğu, bias devresi GND'sinin de ESP32 GND'ye bağlanacağı kullanıcı tarafından belirtildi. Bağlantı henüz yapılmadı. Tek ADS1115'in MUX kanalları eşzamanlı örneklemediği için ileride V-I zaman eşlemesi gerekecektir.

**Kanıt sınırı:** Osiloskopta düzgün dalga ve 0–3,3 V aralığında görünen tepe değerleri olumlu ön gözlemdir; ADS1115 girişinin gerçek ham ölçümü, PGA seçimi, Vrms hesabı ve doğruluğu henüz test edilmemiştir. Codex kodundaki MUX/kanal yapılandırması kontrol edilmeden A2 fiziksel bağlantısı yapılmayacaktır.


## 13. R1=33 kΩ denemesi sonucu — 2026-12-02

R1=33 kΩ ile FNIRSI 2D15P ekranından okunan sonuç: Vrms=1,71 V (DC bias dâhil), Avg=1,73 V, Vpp=566,67 mV, Vmax=1,97 V, Vmin=1,40 V. Frekans alanında sayısal değer görünmüyor. Önceki R1=100 kΩ ölçümündeki 200,00 mVpp değerine göre genlik yaklaşık 2,83 kat artmıştır. Ekranda gözlenen tepe değerleri 0–3,3 V aralığında ve belirgin kırpılma görünmüyor; bu, ADC giriş/örnekleme doğrulaması değildir. 22 kΩ henüz denenmedi. Bir sonraki direnç kararı ölçerek verilecek. Ayrıntılı ekran okuması deney raporunun §10 bölümündedir.


## 14. ESP32D2 + ADS1115 RN/SCT DS-0.2 runtime testi — 2026-12-02

- **Kod:** [DS-0.2 YAML](KOD/DS-0.2/esp32d2.yaml).
- **Log örneği:** [2026-12-02 runtime kesiti](LOG/DS-0.2/2026-12-02-ESP32D2-RN-SCT-RUNTIME-ORNEGI.txt).
- **Yorumlu rapor:** [DS-0.2 runtime değerlendirmesi](RAPOR/DS-0.2/2026-12-02-ESP32D2-RN-SCT-ILK-CALISMA-RAPORU.md).
- 238 pencere: 237 geçerli, bir geçersiz pencere. Yüksüz başlangıçta 155 pencerede SCT ham RMS sıfır; sabit yük eklendikten sonra 45 pencerede ortalama 0.016958 V / 0.510 A ve ikinci yük seviyesinde 37 pencerede 0.026554 V / 0.776 A gözlendi. Bu akımlar mevcut V1.6 yazılım çıkışıdır; PZEM'e göre kalibre değildir.
- Bir pencerede 3 I2C hatası oluştu; sonraki pencerede okuma yeniden geçerli oldu.
- Kanal başına yaklaşık 212–244 SPS, tipik yaklaşık 47 örnek/200 ms ve 50 Hz için yaklaşık 4.7 örnek/periyot gözlendi.
- Kullanıcı tarafından iletilen 229 eşleşmeli gerilim analizi: BERO ortalaması 234.77 V, PZEM 234.67 V; BERO 200 ms pencerelerinin std değeri 2.33 V, PZEM'in daha seyrek/ortalama yayın std değeri 0.34 V, eşleştirilmiş fark std yaklaşık 2.31 V. Örnekleme ve ortalama pencereleri farklı olduğundan bu doğrudan kararsızlık kanıtı değildir; BERO'nun anlık pencere RMS değeri PZEM'in yumuşatılmış ortalamasıyla aynı metrik değildir.
- Kod incelemesinde hazır dönüşüm yolunda tek interval callback'i içinde önce status/config register sonra conversion register okunabildiği görüldü. Bu, “her 1 ms adımında en fazla bir I2C işlemi” yorumuyla uyuşmuyor.
- **Sonraki adım:** DS-0.3A RN-only örnekleme kapasitesi testi; SCT taraması geçici kapatılacak, aynı ADS1115 A2-GND ve aynı koşullarda tek kanal örnek hızı ölçülecek. Amaç gerilim kararlılığı kanıtlamak değil, daha yüksek örnekleme hızının mümkün olup olmadığını ve RMS sonucuna etkisini görmek.
- **Açık:** Akım kalibrasyonu için aynı sabit yük zamanına ait PZEM akım kaydı gerekli. Yüklenen `history (76).csv` içindeki PZEM akım/güç/PF yalnızca sıfır başlangıç kaydı içeriyor; DS-0.2 yük platosuyla eşleşmiyor. PF/aktif güç henüz hesaplanmıyor.


- **DS-0.3A kodu eklendi (2026-12-02):** [RN-only continuous ADS1115 firmware](KOD/DS-0.3A/esp32d2.yaml). ADS1115 A2-GND continuous mode 860 SPS bir kez yapilandirilir; nominal 2 ms scheduler adiminda conversion register tek I2C read ile okunur. Olcum penceresi 200 ms, pencere baslangic hedef araligi da 200 ms'dir. Gercek register okuma dt/READ_SPS ve gercek pencere baslangic araligi START_DT olculur. 200 ms filtresiz RMS korunur; son 5 pencere yaklasik 1 saniye, son 25 pencere yaklasik 5 saniye kapsayan medyan/MAD istatistigini ayri yayinlar. Bu surum henuz derlenmedi/yuklenmedi.


## 15. DS-0.3A — RN-only örnekleme ve gerilim değerlendirme basamağı

**Neden:** DS-0.2 runtime kaydında iki kanallı ADS1115 taraması sırasında kanal başına yaklaşık 212–244 SPS ve 200 ms pencerede yaklaşık 47 örnek görülmüştür. Bu yoğunluğun RN gerilim RMS sonucuna etkisini, SCT/MUX taramasını ayırarak incelemek gerekir. BERO'nun 200 ms pencereleri ile PZEM'in daha seyrek/yumuşatılmış yayınları aynı zaman metriği olmadığından, mevcut fark tek başına donanım kararsızlığı kanıtı değildir.

**Amaç:** Yalnız ADS1115 A2-GND RN kanalında daha yüksek register-okuma hızı elde edilip edilmediğini gerçek `dt` ve `READ_SPS` ile ölçmek; filtresiz 200 ms RMS verisini koruyarak son 5 pencere (~1 s) ve son 25 pencere (~5 s) medyan/MAD istatistiklerini ayrıca değerlendirmek.

**Kod:** [DS-0.3A YAML](KOD/DS-0.3A/esp32d2.yaml). **Deney basamakları ve kabul kapıları:** [DS-0.3A RN-only deney planı](RAPOR/DS-0.3A/2026-12-02-DS-0.3A-RN-ONLY-DENEY-PLANI.md).

Uygulama sırası:
1. Kaynak/cihaz kimliğini ve A2-GND ayarını kontrol et; DS-0.2 arşivini değiştirme.
2. ESPHome derlemesini yap ve tam derleme logunu sakla.
3. ESP32D2'ye yükle; ADS1115 0x48 iletişimini ve continuous-mode konfigürasyonunu doğrula.
4. SCT kapalıyken RN-only temel koşulda en az 120 pencere kaydet.
5. Aynı bağlantı/firmware ile tek sabit yük koşulunda en az 120 pencere kaydet; yük geçişlerini kararlı veriden ayır.
6. N, gerçek read-to-read dt/READ_SPS, gerçek pencere başlangıç aralığı START_DT, I2C hata, clipping, ham 200 ms RMS ve rolling medyan/MAD verisini DS-0.2 ile karşılaştır; PZEM eşleştirmesinde yayın zamanı/filtresini dikkate al.

**Zamanlama kararı:** `WINDOW_US=200000` ve `WINDOW_PERIOD_US=200000` olarak ayarlanmıştır. Ölçüm penceresi 200 ms sürer ve yeni pencere nominal olarak her 200 ms'de başlatılır. Gerçek başlangıçtan başlangıca süre `START_DT` alanında ölçülür; scheduler gecikmesi nedeniyle tam 200 ms varsayılmaz. Son 5 pencere yaklaşık 1 s, son 25 pencere yaklaşık 5 s kapsar.

**Teknik sınır:** ADS1115'in 860 SPS data-rate ayarı, yazılımın gerçek okuma hızı değildir. Kod 2 ms nominal scheduler ile conversion register okur; `READ_SPS` ESP32'nin başarılı register okuma hızını `micros()` zaman damgalarından hesaplar. Nominal 2 ms scheduler yaklaşık 500 register okuma/saniyelik teorik çağrı tavanı getirir; 860 SPS yazılım okuma hızı diye raporlanmaz.

**Bu basamakta kapsam dışı:** SCT/Irms kalibrasyonu, VA, aktif/reaktif güç, PF ve faz düzeltmesi. Bunlar ancak RN-only sonucu değerlendirildikten ve V-I zaman eşleme yeterliliği ayrıca ele alındıktan sonra yeni bir geçiş kapısına alınır.

**Mevcut durum:** Plan depoya eklendi; DS-0.3A kaynak kodu henüz derlenmedi, cihaza yüklenmedi ve runtime sonucu bulunmuyor.


### 15.1 İlk derleme denemesi ve kaynak düzeltmesi — 2026-12-02

Kullanıcının ESPHome 2026.11.1 / ESP-IDF 5.5.6 derleme çıktısında C++ lambda içinde global `isfinite()` sembolü bulunamadı; derleyici `std::isfinite` önerdi. Hata `main.cpp.obj` derleme aşamasında oluştu; firmware yükleme veya runtime başlamadı.

- **Düzeltme:** DS-0.3A kaynak kodundaki sekiz `isfinite()` çağrısı `std::isfinite()` olarak nitelendirildi.
- **Kaynak kontrolü:** Dosya GitHub'dan tekrar alındı; 8 adet `std::isfinite()`, 0 adet niteliksiz `isfinite()` kaldığı doğrulandı.
- **Zamanlama:** 200 ms ölçüm penceresi ve 200 ms nominal pencere başlangıç hedefi korundu. Son 5/25 pencere yaklaşık 1/5 saniyeyi kapsar. `READ_SPS` ESP32'nin başarılı conversion-register okuma hızıdır; ADS1115'in iç 860 SPS dönüşüm hızı değildir. `START_DT` gerçek pencere başlangıç aralığını ölçer.
- **Kanıt sınırı:** Kaynak düzeltmesi doğrulandı; düzeltilmiş sürümün ESPHome derlemesi henüz çalıştırılmadı veya başarılı olduğu görülmedi.
- **İlgili kayıtlar:** [Düzeltilmiş DS-0.3A YAML](KOD/DS-0.3A/esp32d2.yaml); [ilk derleme hata logu ve düzeltme kaydı](LOG/DS-0.3A/2026-12-02-DS-0.3A-COMPILE-FAIL-ISFINITE.txt); [DS-0.3A deney planı](RAPOR/DS-0.3A/2026-12-02-DS-0.3A-RN-ONLY-DENEY-PLANI.md).


## 15.2 DS-0.3B ilk başarılı derleme/yükleme ve RN-only runtime — 2026-12-02

Kullanıcı, DS-0.3B YAML'ını derleyip ESP32D2'ye yüklediğini ve çalıştığını bildirdi. Sağlanan cihaz logunda ESPHome 2026.11.1 firmware derleme zamanı 2026-12-02 05:15:45 +0300; aynı cihaz kimliği `esp32d2` için API bağlantısı ve başarılı handshake 05:16:30 civarında görünür. Ardından `bero_rn` modülü ölçüm pencereleri üretmiştir.

- **Kaynak:** [DS-0.3B `esp32d2.yaml`](KOD/DS-0.3B/esp32d2.yaml). DS-0.2 ve DS-0.3A dosyalarına dokunulmadı. ESPHome `name: esp32d2`, `friendly_name: ESP32D2`, `name_add_mac_suffix: false` kimliği korundu.
- **Log:** [DS-0.3B OTA/runtime logu](LOG/DS-0.3B/2026-12-02-ESP32D2-DS-0.3B-RN-ONLY-RUNTIME-OTA.txt).
- **Rapor:** [DS-0.3B ilk runtime raporu](RAPOR/DS-0.3B/2026-12-02-DS-0.3B-RN-ONLY-RUNTIME-RAPORU.md).
- **Özet:** 58 ölçüm penceresi; 58/58 `VALID=1`; tüm pencerelerde `I2C_ERR=0`; N=68–73 (ortalama 71.07); efektif conversion-register okuma hızı 340.0–361.7 read/s (ortalama 354.58); WINDOW=0.200–0.202 s; RN_RMS=0.163093–0.167214 V; GRID_RAW=231.7–237.5 V.
- **Yorum:** DS-0.2'ye göre daha yüksek efektif register-okuma yoğunluğu gözlendi. Bu artış ADC iç 860 SPS hızına ulaşıldığını veya ölçüm doğruluğunun arttığını kanıtlamaz. K_RN kalibrasyonu PZEM/DMM ile bu oturumda yeniden doğrulanmadı.
- **Sınır:** Log yaklaşık 11.7 saniye/58 pencere sürer; planlanan 120 pencere/24 saniye taban testi değildir. DS-0.3B'de `START_DT` telemetrisi yoktur. Pencere süresi 200–202 ms gözlenmiş olsa da başlangıçtan başlangıca aralık ayrı bir alanla ölçülmemiştir. SCT, aktif güç ve PF kapsam dışıdır.
- **Derleme kaydı notu:** Çalışan firmware'in ESPHome sürüm/tarih ve OTA/API runtime kaydı kanıttır; tam derleme terminal konsol çıktısı bu dosyada bulunmaz. Açılıştaki `flash_chip`, `minimum_chip_revision` ve `sram1_as_iram` mesajları optimizasyon önerisi uyarılarıdır; ölçüm döngüsünü durduran hata görülmemiştir.

**Durum:** DS-0.3B ilk runtime smoke test başarılı. Uzun süreli sabit koşul testi, PZEM karşılaştırması ve kalibrasyon açık.


## 15.3 history (78).csv — DS-0.2 / DS-0.3B saniyelik karşılaştırma — 2026-12-02

Kullanıcının sağladığı HA geçmişi CSV'si, geçişi DS-0.3B'nin ilk yeni BERO değerinin geldiği **05:16:30.041 yerel saat** olarak belirleyerek incelendi. BERO verisi saniye başına gruplanıp aynı saniyedeki ölçümlerin ortalaması alındı. DS-0.2 dönemi yaklaşık 1 örnek/s; DS-0.3B dönemi yaklaşık 4–6 örnek/s içerir.

- BERO 1 s özet std sapması: **2.097 V → 0.662 V** (yaklaşık %68.4 azalma / 3.17 kat daha düşük saçılma).
- BERO 1 s özet ortalaması: **234.686 V → 234.271 V**.
- PZEM ortalaması: **234.613 V → 234.217 V**.
- Efektif register okuma hızı medyanı: **238.05 → 354.57 read/s**; pencere başına örnek sayısı medyanı **48 → 71**.
- DS-0.3B dönemindeki 5 pencere medyan serisinin std sapması 0.702 V, 25 pencere medyan serisinin std sapması 0.328 V'tur. Ortalama değerler sırasıyla 234.280 V ve 234.294 V; PZEM ortalaması 234.217 V'tur.
- En uzun tek pencere okuma aralığı **47 ms** (05:17:18.421). Bu nedenle her register okumasının yeni ADC dönüşümü olduğu doğrulanmış değildir.
- PZEM state aralığı yeni dönemde median 5.001 s; bazı aralıklar 10 s. Bu state update ritmidir; PZEM'in iç ortalama penceresi olarak yorumlanmaz.

**Yorum:** DS-0.3B, 1 saniyelik BERO ortalama serisinin saçılması ve efektif register-okuma yoğunluğu bakımından DS-0.2'ye göre belirgin iyileşme göstermiştir. Bu sonuç mutlak gerilim doğruluğu/kalibrasyon iyileşmesi olarak ifade edilmez. Son 5/25 median, ham değer ve PZEM zaman ekseninde birlikte izlenecektir.

Ayrıntılı yöntem ve sınırlar: [history (78) analiz raporu](RAPOR/DS-0.3B/2026-12-02-HISTORY-78-1S-ONCESI-SONRASI-ANALIZI.md). Ham CSV depoya taşınmamış; yalnız türetilmiş özet kaydedilmiştir.
