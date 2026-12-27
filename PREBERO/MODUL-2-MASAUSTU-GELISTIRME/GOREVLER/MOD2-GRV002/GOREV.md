# MOD2-GRV002 – BERO bağımsız PF ve PF etkili akım ölçümü

- **Açılış tarihi:** 2026-11-24
- **Durum:** AÇIK — 2026-12-02'de RN-SCT-VI-PF-0.3 sabit 50 Hz sinüs-fit sürümü ESP32D2 üzerinde runtime telemetrisi üretti. history (82) ile sabit 100 W ampul yükünde yaklaşık 6 dk uzun sonrası kaydı analiz edildi. RN gerilim eşleşmesi iyi; aktif güç/PF ciddi hatalı ve doğrulanmamış. ZMPT101B ana deney planı açık kalır.
- **İlgili donanım:** SCT013 akım ölçüm zinciri; satın alınmış ZMPT101B hazır modül; mevcut ESP32/ADS1115 deney altyapısı; FNIRSI 2D15P osiloskop.
- **Referans:** MOD2-GRV001 V1.6 akım ölçüm modeli. V1.6 dosyaları değiştirilmez.

> **Ana uygulama planı:** [PF-DENEY-PLANI-V1.0.md](PF-DENEY-PLANI-V1.0.md) MOD2-GRV002'nin güncel ve tek uygulama sırasıdır. Bu görev dosyasındaki sonraki bölümler önceki görüşmeleri, teknik gerekçeleri ve deney kayıt kurallarını korur. Uygulama sırası konusunda ana plan esas alınır.

## 1. Amaç – BERO için pratik ölçüm

BERO'nun hedefi ticari/laboratuvar sınıfı bir multimetre üretmek değildir. Hedef, evin her hattına ayrı PZEM takmayı gerektirmeyen, BERO'ya özel bir ölçüm yolu geliştirmektir:

- SCT013 tabanlı akım ölçümünün yük değişimlerine hızlı tepki vermesi.
- Akım değerinin deneylerde PZEM referansına mümkün olduğunca yakın olması.
- Gerçek PF'nin BERO'nun kendi gerilim ve akım ölçüm zinciriyle hesaplanabilmesi.
- Çalışma sırasında PZEM'e ihtiyaç duymadan akım ve PF bilgisinin üretilebilmesi.

PZEM yalnızca deney, karşılaştırma ve eğitim/referans verisi toplama aşamasında kullanılacaktır. Nihai BERO hattında PZEM bulunması zorunlu değildir. PZEM'in ölçüm/yayın gecikmesi ve ortalama davranışı da göz önünde tutulacak; BERO'nun hızlı tepki hedefi PZEM'in yayın hızına bağlanmayacaktır.

Bu hedef hobi/prototip ölçeğindedir. Sonuçlar BERO'nun belirlenen sensör, yük ve çalışma aralığı için değerlendirilir; evrensel ölçüm doğruluğu iddia edilmez.

## 2. Korunacak mevcut temel

- MOD2-GRV001 V1.6 referans akım yolu ve EXP/K(x) modeli korunacaktır.
- Mevcut model: `K(x)=26.89+5.39×exp(-x/0.882)`; baz ölçek K=27.59.
- PF araştırması V1.6 YAML'ına veya mevcut katsayısına doğrudan ek yapılması anlamına gelmez.
- Yeni bir düzeltme bulunursa ayrı deney sonucu ve ayrı model/sürüm olarak tutulur.
- PZEM karşılaştırma referansıdır; mutlak ground truth kabul edilmez.

## 2.1. Deney düzeneği ve cihaz kimlikleri

- **Ölçüm düzeneği:** MOD2-BENCH-01 — ESP32-D2 + ADS1115 No.10 + SCT013 30 A / 1 V. Bu, eski imha edilmiş üç kanallı fiziksel Modül 2 değildir; aktif masaüstü deney aracıdır.
- **PZEM referans yayımlayıcı:** PZEM-REF-WROOM-01 — kullanıcının mevcut olduğunu bildirdiği ESP32-WROOM + PZEM-004T V3.0. Arşiv ESPHome adı `bero-modul3-wroom`; UART TX GPIO19 / RX GPIO18, 9600 baud, 8N1 ve 5 saniyelik yayın. Eski firmware adı fiziksel BERO Modül 3 kimliği olarak kullanılmaz.
- **Yeni PF algılayıcı adayı:** ZMPT101B, MOD2-BENCH-01'e eklenecek; sensör kartı, pinler, sinyal seviyesi ve güvenlik uygunluğu fiziksel olarak kontrol edilmeden bağlanmış sayılmaz.
- **Mevcut referans kod:** MOD2-GRV001 V1.6 EXP/K(x) korunur; PF deneyi için kopya/ayrı model kullanılır. PZEM yayımlayıcıyı veya mevcut V1.6 YAML'i değiştirmek bu görevin parçası değildir.

## 3. Güncel uygulama planı — PF-DENEY-PLANI-V1.0

Uygulama sırası ve deney kapsamı tek belgede birleştirildi:

**[MOD2-GRV002 — BERO PF Deney Planı V1.0](PF-DENEY-PLANI-V1.0.md)**

Bu planın kısa sırası:
1. ZMPT101B kartı ve kapalı/güvenli düzenin ön kontrolü; SCT çıkışının kısa doğrudan DMM ön gözlemi.
2. Sabit dirençli yükte ZMPT101B gerilim RMS ölçeğini PZEM'e yaklaştır ve trimpot ayarını sabitle.
3. Daha önce PF≈1 koşulunda başarılmış SCT akım kalibrasyonunu koru; yeni PF deneyleri için katsayıyı baştan ayarlama.
4. Gerçek yüklerle 1 → 2 → 3 LED; ardından vantilatör; telefon şarjı; en son ayrı kontrollü grup olarak 100 W dimmerli akkor.
5. Her yük değişiminde settling/steady/dynamic/invalid pencerelerini ayır; PZEM yayınları kararlı hale gelmeden ölçüm noktası oluşturma.
6. Mevcut RMS kayıtlarıyla PZEM PF etiketli akım sapması analizini yap. BERO'nun bağımsız PF hesabı için ham, zaman eşlemeli gerilim-akım örneklerinin ve ADC yeterliliğinin ayrıca doğrulanması gerekir.
7. Yeterli ve tekrarlanabilir veri varsa, test edilen yük/akım/PF aralığıyla sınırlı ayrı bir düzeltme modeli araştır; MOD2-GRV001 V1.6'yı değiştirme.

## 4. Deney adımları ve ilerleme

| Adım | İş | Durum |
|---|---|---|
| 0 | MOD2-GRV001 V1.6'yı ve PF≈1 SCT akım kalibrasyonunu koruma | TAMAMLANDI — değiştirilmeyecek |
| 0A | SCT013-030 çıkışını DMM ile kısa ve doğrudan ön gözlem | PLANLANDI — doğruluk sertifikasyonu değil |
| 0B | UT61E+ teslimi sonrası bağımsız düşük AC mV kontrolü | SİPARİŞ EDİLDİ — teslim/cihaz kontrolü bekleniyor |
| 1 | ZMPT101B kart kimliği, bağlantı ve güvenlik ön kontrolü | BEKLİYOR |
| 2 | Sabit dirençli yükte ZMPT gerilim RMS değerini PZEM'e yaklaştırma | BEKLİYOR |
| 3 | 1 / 2 / 3 LED gerçek yük basamakları | BEKLİYOR |
| 4 | Vantilatör sabit hız kademeleri | BEKLİYOR |
| 5 | Telefon şarjı: kısa steady pencereler ve dynamic kayıt | BEKLİYOR |
| 6 | 100 W dimmerli akkor kontrollü karşılaştırması | BEKLİYOR |
| 7 | Ham zaman eşlemeli v[n]/i[n] ve ADC yeterlilik kontrolüyle BERO PF hesabı | KOŞULLU — ham örnekleme yolu gerekir |
| 8 | Ayrı PF/akım düzeltme adayı ve bağımsız doğrulama | BEKLİYOR |
| 9 | Çamaşır/bulaşık makinesi evreleriyle saha doğrulaması | SONRAKİ AŞAMA |

Bu tablo uygulama takibidir; fiziksel deney ve yeni PF algoritması henüz tamamlanmış değildir. Her adımın ayrıntılı bağlantı, veri, güvenlik ve başarı kapıları ana PF Deney Planı V1.0 içindedir.

## 5. Veri toplama ve karşılaştırma kuralları

- PZEM ve EXP ölçümleri aynı zaman penceresiyle eşleştirilmelidir. Farklı yayın periyotları varsa pencere bazında özetleme yöntemi açıkça kaydedilir.
- Yalnızca en yakın zaman damgasını seçmek, zaman farkı büyükse geçerli eşleşme sayılmaz.
- Ham veri değiştirilmez; temizlenmiş/eşleştirilmiş veri ayrı çıktı olarak tutulur.
- Her kayıtta yük türü/çalışma modu ve kararlı pencere notu tutulur.
- PF ile akım seviyesi ve yük türü birlikte değişebileceğinden, korelasyon tek başına PF'nin nedensel etkisi sayılmaz.
- Mümkün olduğunda benzer akım seviyelerinde farklı PF koşulları ve benzer PF koşullarında farklı yükler karşılaştırılır.
- Eğitimde kullanılan veri ile doğrulama verisi ayrılır.
- PZEM verisi BERO'yu PZEM'e göre kalibre eder; PZEM'in kendi algoritmasından bağımsız mutlak doğruluğu kanıtlamaz.

Önerilen CSV alanları:
`timestamp,window_id,load_state,dimmer_setting,V_pzem,I_pzem,P_pzem,PF_pzem,zmpt_raw,zmpt_v_rms,sct_raw,sct_i_rms,P_bero,PF_bero,phase_correction,I_v1_6,error_A,ratio,sample_timing,notes`

Kullanılmayan/elde olmayan alanlar uydurulmaz; boş bırakılır.

## 6. İlk mevcut veri kaynakları

- Çamaşır makinesi uzun pamuklu saha kaydı ve raporu: `PREBERO/MODUL-3-CAMASIR-MAKINESI/GOREVLER/MOD3-AKM001/RAPOR/MOD3-AKM001-V1.6-UZUN-PAMUKLU-SAHA-TESTI-2026-11-22.md`
- PF saha gözlemleri, 100 W dimmer ve 8.5 W LED kayıtlarının değerlendirmesi: `DONANIM/ZMPT101B/PF-ARASTIRMA-GUNCEL-DURUM-2026-11-22.md`
- V1.6 kalibrasyon referansı: `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/V1.6/RAPOR/V1.6-TAM-ARALIK-TEK-FONKSIYON-DOGRULAMA-2026-11-22.md`

Bu kaynaklar ilk grafik için adaydır; ham CSV dosyalarının erişilebilirliği ayrıca kontrol edilir. Raporlarda özetlenen değerler ham veri yerine geçirilmez.

## 7. Donanım ve güvenlik sınırları

- ZMPT101B hazır modülün PCB revizyonu, pin sırası, besleme ve OUT davranışı fiziksel kart üzerinde doğrulanmadan kesin kabul edilmez.
- İlk analog testler yalnızca güvenli, galvanik olarak izole düşük gerilimli AC kaynakla yapılır.
- FNIRSI 2D15P'nin pil ile çalışması, girişlerinin galvanik olarak izole olduğunu kanıtlamaz. Osiloskop ground klipsleri şebeke fazına/nötrüne bağlanmaz. Ototransformatör izolasyon sağlamaz.
- Şebeke bağlantısı ve ölçüm güvenliği ayrı tasarım/uygulama kapısıdır; açık breadboard üzerinde şebeke deneyi yapılmaz.
- ADS1115 kanalları eşzamanlı örneklemez. Mevcut ADC'nin PF için yeterli olduğu varsayılmaz; gerçek zamanlama ve hata deneyle görülür. Bu görev başında yeni ADC satın alma kararı yoktur.
- PZEM'in ortalama/yayın gecikmesi, BERO'nun tepki performansının ölçüsü olarak kullanılmaz. Tepki süresi BERO'nun kendi ham/işlenmiş örnekleriyle ayrıca ölçülür.

## 8. Başarı değerlendirmesi

Başarı tek bir mükemmel doğruluk sayısına indirgenmez. Raporlarda ayrı ayrı değerlendirilir:
1. Akım değeri: PZEM referansına göre hata ve tekrarlanabilirlik.
2. Tepki: yük değişimine BERO'nun yanıt süresi ve pencere gecikmesi.
3. PF: BERO PF değerinin PZEM karşılaştırması ve farklı yüklerde tutarlılığı.
4. Bağımsız çalışma: normal ölçüm sırasında PZEM olmadan akım ve PF üretilebilmesi.
5. Sınırlar: hangi yük/akım/PF aralıklarında güvenilir olduğu ve nerede belirsiz kaldığı.

Bu plan için henüz fiziksel test, PF katsayısı veya firmware doğrulaması yapılmamıştır. İlk iş ZMPT101B kartını tanımak ve güvenli ön kontrolü tamamlamaktır.


## 9. Önceki pratik SCT–ZMPT faz deneyi tartışması – 2026-11-25

Bu bölüm, 2026-11-25 tarihli beyin fırtınasında netleşen deney yaklaşımını kaydeder. Henüz fiziksel deney yapılmamış, katsayı bulunmamış ve yazılım doğrulanmamıştır.

### Hedef

SCT013 akım ölçümü ile ZMPT101B gerilim ölçümünü birlikte kullanarak PF hesabını iyileştirmek; bunu ilk aşamada osiloskopta dalga inceleme ve karmaşık faz çıkarma döngülerine girmeden, basit bir hesaplama formülü ve ayarlanabilir düzeltme parametresiyle denemek.

- PZEM'in PF değeri deney sırasında referans/karşılaştırma değeri olacaktır.
- SCT ve ZMPT sinyallerinden elde edilen BERO PF çıktısı PZEM PF ile karşılaştırılacaktır.
- Yazılımda başlangıçta tek bir `PHASE_CORRECTION` parametresi denenebilir.
- Tek parametre farklı yüklerde yeterli olmazsa, ölçüm sonuçlarına göre bu parametreyi kullanan basit bir `PHASE_CORRECTION(PF/çalışma noktası)` fonksiyonu değerlendirilebilir.
- Fonksiyonun biçimi ve katsayıları önceden belirlenmeyecek; deneyle bulunacak.
- Kullanıcıya yayınlanacak çıktı düzeltme katsayısı değil, BERO'nun hesapladığı PF değeridir. Düzeltme parametresi hesaplamanın içinde kalır.
- Bu yaklaşımın farklı yüklerde işe yaradığı henüz kanıtlanmış değildir. PZEM'e tek bir noktada eşitlemek başarı sayılmaz; başka yüklerde de kontrol gerekir.

### Basit deney düzeni ve yükler

1. **İlk küçük deney:** Yarın mevcut donanımla yapılabilecek, bağlantıları ve sinyal seviyeleri önceden kontrol edilmiş kısa bir deneme. İlk hedef sistemi çalıştırmak ve PZEM ile aynı koşuldaki PF değerlerini karşılaştırmaktır.
2. **Dirençli yük:** PF≈1 başlangıç kontrolü ve ölçüm zincirinin temel referansı.
3. **Potansiyometreli trimmer/dimmer yükü:** Ayar değiştikçe PZEM PF ve BERO PF davranışını karşılaştırma. PF'nin sabit olduğu varsayılmayacak; her ayarda PZEM değeri kaydedilecek.
4. **8.5 W LED:** Düşük akım sınırını ayrıca gözlemleme. Önceki deneyde SCT akımı düşük bölgede güvenilirlik sorunu gösterdiğinden bu yük faz kalibrasyonunun ana referansı yapılmayacak.
5. **Çamaşır makinesi kaydı:** Farklı çalışma evreleri ve değişken PF koşullarında sonradan doğrulama kaynağı. Değişken yük olduğu için ilk katsayı ayarının tek kaynağı olmayacak.

### Uygulama yaklaşımı

- İlk adımda hazır/temel SCT–ZMPT PF hesaplama yaklaşımı kullanılacak; gereksiz algoritma geliştirme yapılmayacak.
- Gerilim ve akım ölçek katsayıları ile faz düzeltme parametresi birbirinden ayrı tutulacak. Böylece genlik kalibrasyonu faz düzeltmesiyle karıştırılmayacak.
- PZEM PF referansı, aynı yük ve mümkün olduğunca aynı zaman penceresindeki BERO PF çıktısıyla karşılaştırılacak.
- Önce sabit `PHASE_CORRECTION` değeri elle değiştirilerek sonuç gözlenecek. Gerekirse basit bir fonksiyona geçilecek.
- Osiloskop ilk küçük deney için zorunlu araç değildir. Gerekli görülürse yalnızca güvenli ve uygunluğu doğrulanmış düşük gerilimli sinyallerin incelenmesinde yardımcı araç olarak kullanılabilir.
- 8.5 W LED'deki düşük SCT akım performansı, faz düzeltme başarısızlığıyla karıştırılmayacak.
- PZEM'in yayın/ortalama gecikmesi dikkate alınacak; karşılaştırma eş zamanlı olmayan tekil örnekler üzerinden yapılmayacak.

### Güvenlik ve doğrulama sınırı

Kullanıcı nihai sensör kalibrasyonunu 220–230 V AC çalışma koşuluna göre planlamak istemektedir. Ancak fotoğraftaki hazır modülün giriş dirençleri, PCB yalıtım mesafeleri ve şebeke tarafı güvenliği henüz fiziksel olarak doğrulanmamıştır. Bu nedenle 220–230 V AC bağlantısına yalnızca kart ve kapalı/korumalı test düzeneği uygunluğu önceden gözden geçirildikten sonra geçilir. Modülün OUT tarafının düşük gerilimli olması tek başına bütün kartın/ölçüm düzeninin güvenli olduğunu kanıtlamaz. Osiloskop şebeke girişine bağlanmayacaktır; osiloskopun izolasyonu varsayılmayacaktır.

RN130424 12 V / 2 VA transformatör mevcut deney donanımıdır; ancak primeri 230 V AC ile beslendiğinden primer tarafı şebeke güvenliği gerektirir. Bu transformatörün varlığı tek başına güvenli test düzeneği oluşturmaz.

### Başarı ölçütü

- BERO PF çıktısının PZEM PF referansına yakınlaşması.
- Aynı ayarların tekrarlandığında benzer sonuç vermesi.
- Bulunan düzeltmenin yalnızca tek yükte değil, farklı yüklerde de makul davranması.
- Düzeltme parametresinin kullanıcıya PF çıktısı olarak sunulmaması; son çıktının BERO PF olması.

Bu bölüm bir deney kararıdır; deney sonucu, doğrulanmış katsayı, güvenli şebeke bağlantısı veya tamamlanmış PF algoritması anlamına gelmez.


## 10. Kullanıcı kararı — pratik ilk yöntem, 2026-11-27

- İlk hedef, ZMPT101B hazır kartının gerilim okumasını PZEM'e yaklaştırmaktır; fiziksel trimpot çıkış genliğini ayarlamak için kullanılacaktır.
- Ardından SCT013 ve ZMPT101B ile faz/PF ilişkisi pratik biçimde denenir. PZEM aynı pencere için karşılaştırma referansıdır.
- Sabit ampul ve dimmer ayarları farklı yük koşulları sağlar. Her ayarda gerçek PZEM PF ölçülür; nominal PF varsayılmaz.
- Ölçülen gerilim genliği ayarı, PHASE_CORRECTION ve PF'ye bağlı akım düzeltmesi ayrı tutulur.
- BERO PF'si akım düzeltme adayına girdi olabilir. Yeni aday MOD2-GRV002 kapsamında değerlendirilir; V1.6 korunur.
- Beş yapay zekâ yanıtının önceki teknik sentezi ve kapsamlı ADS1115 test önerileri başvuru notudur; mevcut pratik ilk yöntemin zorunlu ön koşulu değildir.
- Bu bir deney planı kararıdır. Donanım testi, katsayı, güvenli şebeke bağlantısı veya başarılı PF sonucu değildir.


## 11. Kullanıcı yönlendirmesi — önce kolay deney, 2026-11-28

- Çamaşır makinesi saha kaydının sonraki değerlendirmesinde PF koşullarının akım sapmasıyla ilişkisi teyit edilmiştir; ayrıntılı sayı ve grafikler kaynak raporlardadır.
- Bu bir hobi projesidir; önce kolay, pratik ve sabit yükle tekrarlanabilir deneme yapılır.
- Sabit lamba yükünde ZMPT101B trimpotu PZEM gerilim okumasına göre ayarlanır. PF farklı noktaları için lamba dimmeri değiştirilir; trimpot ve dimmer görevleri karıştırılmaz.
- Yeni ZMPT101B + SCT013 zincirinin PF okuması ve PZEM referanslı akım farkı birlikte kaydedilir; EXP/K(x) yöntemine benzer biçimde PF girdili yeni bir f(X) adayına bakılır.
- Kolay deney işe yaramaz veya tekrarlanmazsa daha ayrıntılı faz/zamanlama araştırması açılır. Akademik ayrıntı başlangıç şartı değildir.
- Bu öncelik önceki ayrıntılı pratik faz planını silmez; onu yedek/başvuru yaklaşımı olarak konumlandırır.


## 12. Sensör çıkışını bağımsız DMM ile tanıma — 2026-11-28

Kullanıcı, ADC/ESP32/ADS1115/MCP3208 katmanlarına geçmeden önce sensörün kendi elektriksel tepkisini doğrudan görmek istedi. Bu nedenle PF/ZMPT deneylerinden önce kısa bir ön karakterizasyon deneyi planlandı.

- **Cihaz:** FNIRSI 2D15P'nin DMM modu.
- **Sensör:** SCT013-030, 30 A / 1 V.
- **Deney hedefi:** 0,05 A RMS primer akımına karşılık gelen yaklaşık 1,67 mV RMS AC çıkışın DMM ekranında ayırt edilebilir ve tekrarlanabilir olup olmadığını görmek.
- **Teorik oran:** 1 V / 30 A = 33,333 mV/A; 0,05 A × 33,333 mV/A ≈ 1,667 mV RMS.
- **Öncelik:** Bu deney, ZMPT101B kartı ve PF deneyine geçmeden önce yapılacak ilk kısa kontrol olarak belirlendi.
- **Sınır:** 2D15P üretici teknik bilgisinde en düşük ACV aralığı 1,9999 V ve gösterge 19.999 count olarak listelenir; teorik ekran basamağı 0,1 mV'dir. Düşük mV bölgesindeki AC doğruluğu ve minimum güvenilir giriş seviyesi açıkça verilmediğinden yalnızca ekran çözünürlüğünden ölçüm doğruluğu sonucu çıkarılmaz.
- **Bağlantı:** Sensörün 1 V gerilim çıkışı DMM'nin VΩ-COM girişleriyle ölçülür. DMM akım girişi kullanılmaz; bias, harici burden, amplifikatör ve ADC eklenmez.
- **Güvenlik:** Kelepçe tek yalıtılmış primer iletkeni kavrar. DMM yalnızca sensör çıkışına bağlanır. Şebeke yükü kullanılacaksa kapalı/korumalı düzen gerekir; osiloskop girişleri ve ground klipsleri şebekeye bağlanmaz.
- **Kanıt durumu:** Deney henüz yapılmadı; ölçüm, log, ekran görüntüsü veya sonuç yoktur.

Ayrıntılı deney planı: [FNIRSI 2D15P DMM – SCT013-030 – 0,05 A testi](DENEYLER/FNIRSI-2D15P-DMM-SCT013-030-005A-2026-11-28.md).

Bu ön test sensör çıkışının gözlenebilirliğini değerlendirir; SCT013-030'un 0,05 A seviyesindeki mutlak doğruluğunu kanıtlamaz.


## 14. Analog ölçü aletleri için mevcut kaynaklarla test planı — 2026-11-28

Kullanıcı envanterinde FNIRSI SG-002 ve FNIRSI 2D15P bulunduğu doğrulandı. Yeni bir küçük DDS modülü satın almadan önce mevcut cihazların yetenekleri kullanılacak:

1. **Gerçek sensör ön testi:** SCT013-030 30 A / 1 V çıkışı, FNIRSI 2D15P DMM modunda doğrudan ölçülecek. 0,05 A karşılığı 1,67 mV RMS hedefi görünürlük/kararlılık testidir; sensör doğruluğu iddiası değildir.
2. **Düşük AC seviyede DMM karakterizasyonu:** 2D15P DDS 50 Hz sinüs çıkışının 0,1 Vpp minimum seviyesi, 20 kΩ seri / 1 kΩ şönt direnç ile nominal 1/21 oranında zayıflatılabilir. 100 mVpp kaynak yaklaşık 1,68 mV RMS; 0,2/0,5/1,0 Vpp kaynak ayarları yaklaşık 3,37/8,42/16,84 mV RMS üretir. Bu yardımcı test gerçek CT davranışını simüle etmez ve kalibrasyon standardı değildir.
3. **Eşzamanlılık sınırı:** 2D15P'nin DDS ve DMM işlevlerinin aynı anda çalıştığı belgelenmemiştir. Aynı cihazın kendi DDS çıkışını DMM ile aynı anda ölçtüğü varsayılmaz. İki cihazın aynı sinyalle eşzamanlı karşılaştırılması gerekiyorsa mevcut SANEC jeneratörünün modeli/çıkışı önce tanımlanır.
4. **DC testleri:** FNIRSI SG-002, 0–10 V sınıfı DC gerilim ve 4–20 mA dahil DC akım döngüsü için kullanılır. Kılavuzdaki 50HZ ibaresi ekran gösterim modudur; AC sinüs üretim modu değildir.
5. **Alternatif jeneratörler:** FYE050, AD9833 ve XR2206 şimdilik satın alma listesine alınmaz. Mevcut kaynaklarla deney yapılamadığı veya otomatik frekans taraması gerektiği kanıtlanırsa yeniden değerlendirilir.

Ayrıntılı kayıtlar:
- [2D15P DMM / SCT013-030 / DDS yardımcı deneyi](DENEYLER/FNIRSI-2D15P-DMM-SCT013-030-005A-2026-11-28.md)
- [SG-002 DC analog gerilim ve akım döngüsü testi](DENEYLER/FNIRSI-SG002-DC-ANALOG-SIMULATOR-TESTI-2026-11-28.md)

Bu ekler plan kaydıdır; henüz fiziksel test, ölçüm logu veya doğrulanmış sonuç yoktur.


## 15. Ölçüm altyapısı çalışma kuralı — 2026-11-28

MOD2-GRV002 deneyleri ve devam eden BERO analog sensör çalışmaları, [Ölçüm Altyapısı ve Sensör Doğrulama Stratejisi V1.0](../../../OLCUM-ALTYAPISI/OLCUM-STRATEJISI-V1.0.md) sırasına göre yürütülür:

**Sensörün ham çıkışı → bağımsız DMM → osiloskopla dalga biçimi → analog ön uç → ADC ham kodu → yazılım hesabı → kalibrasyon.**

- Sensörün kendi çıkışı bağımsız olarak anlaşılmadan ADC/ESP32 ölçümü sensörün gerçek davranışı diye yorumlanmaz.
- Mevcut 2D15P, SG-002, SANEC sinyal jeneratörü ve lojik analizör öncelikle kullanılacaktır.
- Tek planlanan yeni cihaz UT61E+'tır. Başka DDS/jeneratör satın alımı mevcut altyapının somut bir test gereksinimini karşılayamadığı gösterilmeden açılmaz.
- Kaynak ayarı, bağımsız ölçüm, dalga biçimi, ADC ham kodu ve PZEM karşılaştırması ayrı kanıt sınıflarıdır.
- Bu kural MOD2-GRV001 V1.6 dosyalarını değiştirmez; yeni deneyler kendi dosyalarında tutulur.


## 16. PF hesabında SCT akım genlik hatasının etkisi ve pratik deney sırası — 2026-11-28

Bu bölüm, kullanıcıyla yapılan görüşmede netleşen hesaplama yaklaşımını ve deney kararını kaydeder. **Henüz fiziksel deney yapılmış, PF sonucu alınmış veya yeni düzeltme fonksiyonu doğrulanmış değildir.**

### 16.1 Temel ayrım: gerilim ölçeği, akım ölçeği ve PF

- **ZMPT101B trimpotu:** Gerilim kanalının çıkış genliğini/ölçeğini ayarlamak içindir. BERO'nun hesapladığı gerilim RMS değeri, aynı çalışma koşulunda PZEM gerilim RMS değerine yaklaştırılır. Trimpot PF ayarı yapmaz ve tek başına faz hatasını düzeltmez.
- **Dimmer:** 100 W akkor lamba deneyinde farklı yük/dalga biçimi ve PF çalışma noktalarını oluşturmak için kullanılır. Örneğin hedef PF≈0,50 noktası dimmerle seçilir; o noktadaki gerçek PF PZEM'den okunur ve ayar sabitlenir. PF değeri ZMPT trimpotuyla ayarlanmaz.
- **SCT013 akım ölçeği:** Kullanıcının teyidine göre PF≈1 koşulundaki akım kalibrasyonu daha önce başarılmıştır. Bu mevcut kalibrasyon ve MOD2-GRV001 V1.6 referansı korunur; PF<1 deneyine geçerken SCT katsayısı baştan ayarlanmaz.

### 16.2 Akım genlik hatası PF hesabını zorunlu olarak bozmaz

BERO PF hesabı yalnızca (V_{RMS}) ve (I_{RMS}) değerlerinden çıkarılamaz. Aynı zaman penceresine ait gerilim ve akım örnekleriyle gerçek güç de hesaplanmalıdır:

- (V_{RMS}=\sqrt{\operatorname{mean}(v[n]^2)})
- (I_{RMS}=\sqrt{\operatorname{mean}(i[n]^2)})
- (P=\operatorname{mean}(v[n]\,i[n]))
- (PF=P/(V_{RMS}\,I_{RMS})) (yük yönü/işaret kuralı tutarlı uygulanır; tüketim PF'si raporlanırken gerekiyorsa mutlak değer kullanılır).

Bu örnek-çarpım yöntemi sinüs varsayımıyla yalnızca \(\cos(\varphi)\) hesaplamaktan farklıdır; dalga biçimi bozulmasının etkisini de toplam gerçek PF içinde tutar.

**Ölçek hatasının sade matematiksel sonucu:** SCT örnekleri gerçek akım dalgasının yalnızca sabit ve doğrusal bir katsayıyla ölçeklenmiş hali ise, yani (i_{ölçüm}[n]=k_i\,i_{gerçek}[n]), aynı örneklerden hesaplanan aktif güç de (k_i) ile, RMS akım da |(k_i)| ile ölçeklenir. Pozitif bir sabit kazanç hatasında bu katsayı PF oranında sadeleşir. Dolayısıyla SCT'nin amper cinsinden ölçeği PZEM ile henüz eşleşmiyor olsa bile, dalga biçimi ve zaman ilişkisi korunuyorsa PF hesaplanabilir.

Bu sonuç **her SCT hatası için geçerli değildir**. Aşağıdaki durumlarda hata PF'ye de taşınabilir ve genlik katsayısı sadeleşmesi yeterli olmaz:

- SCT/analog ön ucun faz veya frekans cevabı nedeniyle dalga biçimini zamana göre kaydırması,
- dalga biçiminin bozulması, kırpılması, doyum veya doğrusal olmayan davranış,
- gürültü ve ofsetin yeterince giderilmemesi,
- gerilim ve akım örneklerinin aynı zaman penceresine ait olmaması,
- ADC kanallarının ardışık örneklenmesinden kaynaklanan ve hesaba katılmayan kanal zaman farkı.

Bu nedenle “SCT akımı fazla gösteriyor” gözlemi tek başına PF'nin de yanlış olduğunu kanıtlamaz; aynı şekilde PF'nin doğru çıkacağı da deney öncesinde garanti edilemez.

### 16.3 MOD2-GRV002 için güncel pratik sıra

1. Güvenlik ve kart bağlantı ön kontrolünü tamamla.
2. Sabit besleme koşulunda ZMPT101B gerilim RMS değerini trimpotla PZEM gerilim RMS değerine yaklaştır; bu ayarın gerilim ölçeği ayarı olduğunu kaydet.
3. 100 W akkor lamba ve dimmerle hedef çalışma noktası oluştur. Örneğin PZEM PF≈0,50 gösterdiğinde dimmer konumunu sabitle. PZEM'in ölçtüğü PF'yi kaydet; nominal değer varsayma.
4. Daha önce PF≈1 için elde edilen SCT akım kalibrasyon katsayısını değiştirmeden, SCT ve ZMPT kanallarından aynı pencereye ait ham örnekleri al.
5. Ofsetleri gidererek (V_{RMS}), (I_{RMS}), (P=\operatorname{mean}(v[n]i[n])) ve BERO PF değerini hesapla. Kanal örnek zaman farkı bilinmiyorsa sonucu doğrulanmış PF olarak etiketleme.
6. BERO PF'yi aynı kararlı pencerenin PZEM PF değeriyle karşılaştır. Aynı kayıtta BERO akımını PZEM akımıyla da karşılaştır.
7. Birden fazla PF ve yük noktasında veri biriktir. PF'ye bağlı akım düzeltme fonksiyonu ancak tekrarlanabilir hata eğilimi görülürse ve ayrı verilerle doğrulanırsa aday kabul edilir.

### 16.4 Korunacak kararlar ve kanıt durumu

- PF hesabı için SCT'nin amper ölçeğini önce PZEM'e eşitlemek zorunlu ön koşul değildir; sabit genlik kazancı PF oranında sadeleşebilir.
- Gerilim/akım RMS değerlerini bilmek tek başına PF hesabına yetmez; örnek bazında eşzamanlı gerçek güç hesabı gerekir.
- Gerilim trimpot ayarı, SCT akım kalibrasyonu, PF hesabı ve PF'ye bağlı akım düzeltme modeli birbirinden ayrı tutulur.
- MOD2-GRV001 V1.6 ve PF≈1 akım kalibrasyonu korunur. Yeni PF/akım düzeltme adayı yalnız MOD2-GRV002 altında geliştirilir.
- İlk aşamada ayrıntılı osiloskop faz açısı analizi zorunlu değildir. Pratik deney ve PZEM karşılaştırması sonuç vermezse faz/zamanlama incelemesi yedek yöntem olarak açılır.
- **Kanıt durumu:** Bu bölüm matematiksel gerekçe ve deney planıdır. ZMPT101B trimpot ayarı, PF≈0,50 deneyi, ADC zaman eşlemesi ve PF hesabı henüz fiziksel olarak doğrulanmamıştır.


## 17. PF düzeltmesinde çok değişkenli deney matrisi ve zaman penceresi — 2026-11-28

Bu bölüm, kullanıcının önerdiği üç ayrımı deney protokolüne dönüştürür. Amaç PF ile SCT/PZEM sapması arasındaki ilişkiyi tek değişkenliymiş gibi yorumlamamak; akım seviyesi, dalga biçimi, yük türü ve örnekleme zamanlamasını ayrı izlemektir. **Bu kayıt deney tasarımıdır; yeni ölçüm veya doğrulanmış fonksiyon sonucu değildir.**

### 17.1 Aynı PF, farklı fiziksel akım dalgaları

Aynı gerçek PF değerine farklı yükler ve dalga biçimleriyle ulaşılabilir. Örnekler:
- Faz kesmeli dimmerle çalışan akkor lamba: kesilmiş/darbeli akım ve artmış harmonik içerik ihtimali.
- LED sürücüsü: doğrultucu/kondansatör giriş yapısına bağlı darbe karakterli akım ihtimali.
- Motor/indüktif yük: farklı faz, akım seviyesi ve geçiş davranışı.

Bu yüzden tek bir PF sütunu SCT hata davranışını açıklamak için yeterli değildir. Her çalışma noktasında mümkün olduğunca şu bağımsız değişkenler kaydedilir:

| Değişken | Kayıt / amaç |
|---|---|
| Yük etiketi ve yük tipi | 100 W akkor, dimmerli akkor, LED sürücü, motor vb.; fiziksel yük sınıfını ayırır |
| Dimmer/ayar konumu | Deney tekrarında aynı koşulu kurmak için; mümkünse işaretli konum veya yüzde |
| PZEM PF | Kararlı çalışma noktasının karşılaştırma etiketi |
| PZEM V_RMS, I_RMS, P | Gerilim, akım ve aktif güç bağlamı |
| BERO V_RMS, I_RMS | Kendi ölçüm zincirinin büyüklükleri |
| Akım tepe değeri I_peak | Ham örnekleme yeterliyse tepe davranışı |
| Crest factor | I_peak / I_RMS; tepe karakterini akım seviyesinden bağımsız karşılaştırmaya yardımcı olur |
| Dalga biçimi notu | Osiloskop/gözlem; sinüzoidal, faz kesilmiş, darbe karakterli, kırpılmış vb. |
| Örnekleme ve kalibrasyon kimliği | ADC kimliği, MUX, SPS, PGA, YAML, akım modeli/katsayısı, kayıt sürümü |

Harmonik/THD sütunu yalnızca örnekleme bant genişliği ve analog zincir bu ölçümü destekliyorsa doldurulur. Yeterli örnekleme olmadan harmonik veya crest factor kesin ölçülmüş gibi raporlanmaz.

**Mevcut kayıtların söylediği ve söylemediği:**
- 2026-11-21 tarihli 100 W dimmer denemesinde PZEM PF 1,00'dan 0,61'e inerken SCT/PZEM akım oranı 0,921'den 1,507'ye çıktı. Ancak PZEM akımı da yaklaşık 0,463 A'dan 0,338 A'ya değişti; ham dalga biçimi/harmonik kaydı bulunmadığından PF, akım seviyesi ve dimmer dalga biçimi etkileri tek başına ayrıştırılamaz. Ayrıntı: PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/RAPOR/DIMMER-100W-PF-ETKISI-2026-11-21.md.
- 8,5 W LED tekrarında iki çevrimde PZEM PF 0,66–0,67, PZEM akımı 0,052–0,053 A, SCT akımı 0,095–0,096 A görüldü; SCT/PZEM oranı 1,811–1,827 idi. Bu düşük akım + LED sürücüsü + düşük PF koşulunun birlikte bulunduğu bir gözlemdir; tek başına nüve doğrusal olmaması veya PF nedenselliği kanıtı değildir. Ayrıntı: PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/DENEYLER/8_5W-LED-DUSUK-PF-TEKRAR-2026-11-21.md.
- Bu iki deney birbirinin yerine geçmez; ayrı yük/akım/dalga biçimi koşulları olarak tutulur.

**Katsayı adlandırma notu:** K=27.59, ADS1115 No.10 / SCT013 30A-1V için eski V1.1 zincirinde kullanılan baz ölçek katsayısıdır; tek başına “güncel alt bant katsayısı” diye adlandırılmaz. Aktif V1.6 referans modeli K(x)=26.89+5.39e^(-x/0.882) biçimindedir. PF araştırması V1.6 modelini değiştirmez; yeni model ayrı görev/sürümde tutulur.

### 17.2 PZEM kararlılığı ve BERO örneklerinin zaman penceresi

- Yük veya dimmer ayarı değiştirildiğinde geçiş/settling bölgesi analiz penceresine alınmaz.
- PZEM-REF-WROOM-01 arşiv yapılandırmasında değerleri 5 saniyede bir yayınlar. Bu nedenle kararlılık kararı tek PZEM örneğine göre verilmez; ardışık yayınlarda V/I/P/PF değerlerinin seçilen tolerans içinde plato oluşturması beklenir. Tolerans ve minimum kararlı örnek sayısı her test protokolünde önceden belirtilir.
- Kararlı pencere belirlendikten sonra PZEM ve BERO verileri aynı yerel başlangıç/bitiş zamanlarıyla eşleştirilir. PZEM örnekleri seyrek olduğundan PZEM serisine sahte ara örnek üretmek için interpolasyon yapılmaz; PZEM pencere özeti/örnek sayısı karşılaştırma etiketi olarak saklanır.
- BERO'nun ham gerilim ve akım örnekleri gerçekten zaman damgalıysa, ADC kanalları arasındaki ölçülmüş dönüşüm farkı Δt kaydedilir. Gerekli olduğunda iki ADC serisi ortak zaman ızgarasına enterpole edilebilir. Bu yalnızca bilinen küçük zaman kaymasını azaltır; kayıp harmonikleri, yetersiz örnek sayısını veya aliasing'i geri getirmez.
- Her pencere için başlangıç/bitiş, PZEM örnek sayısı, BERO örnek sayısı, ortalama/medyan, standart sapma ve dışlanan geçişlerin nedeni kaydedilir. Yetersiz PZEM örneği olan pencereler düşük güvenli olarak işaretlenir.

### 17.3 ADS1115 ham örneklemenin mevcut sınırı

Mevcut MOD2-GRV001 YAML kayıtlarında ADS1115 No.10 için 860 SPS, ct_clamp için 200 ms sample_duration ve 1 s update_interval kullanılmıştır. Bu yapı Home Assistant'a RMS akım sonuçları yayımlar; mevcut CSV/HA akım varlıkları tek başına gerilim ve akımın ham dalga örneklerini vermez. Gerçek v[n] ve i[n] kaydı için ayrıca ham örnek toplama/yazma yolu gerekir.

ADS1115 tek ADC ve paylaşılan giriş MUX'u kullanır; kanal dönüşümleri eşzamanlı değildir. İki analog kanal sırayla okunursa 860 SPS toplam dönüşüm hızının teorik olarak kanal başına yaklaşık 430 SPS'ye bölünmesi beklenir; gerçek hız ve zaman farkı donanım/yazılım üzerinden ölçülerek kaydedilmelidir. 430 örnek/s, 50 Hz'de kanal başına yaklaşık 8,6 örnek/periyot eder. Bu hız temel dalga hakkında ilk gözlem sağlayabilir; faz kesmeli akımdaki yüksek harmonikleri ve tepe değerini güvenilir biçimde karakterize etmek için yeterli kabul edilmez.

Bu nedenle:
- Önce gerçek ham örnek zaman damgalarını ve efektif örnek hızını ölç.
- Gerilim ve akım kanallarının MUX sırasını ve Δt'yi kaydet.
- Enterpolasyonu yalnızca ölçülmüş zaman farkı düzeltmesi olarak kullan; örnekleme yetersizliğinin çözümü sayma.
- Eğer amaç gerçek PF'yi bozulmuş dalga biçiminde hesaplamaksa, ADC'nin bant genişliği/örnekleme yeterliliği ayrıca geçiş kapısıdır. ADS1115 verisi bu koşulu sağlayamazsa daha hızlı eşzamanlı/çok kanallı bir örnekleme yolu ayrı değerlendirilir.
- Mevcut ct_clamp RMS sensörleriyle elde edilen değerlerden akım sapması korelasyonu kurulabilir; fakat bunlar tek başına P=mean(v[n]i[n]) gerçek güç hesabının veya PF_BERO ham dalga hesabının yerine geçmez.

### 17.4 Ampirik düzeltmenin geçerlilik alanı

- Yeni ampirik fonksiyon yalnızca ölçülmüş ve etiketlenmiş yük tipi, akım aralığı, PF ve dalga biçimi alanında geçerli aday sayılır.
- PF, akım seviyesi ve yük tipi etkileri mümkün olduğunca çapraz noktalarla ayrılır: benzer I_RMS seviyesinde farklı PF; benzer PF seviyesinde farklı I_RMS; aynı PF/akım civarında farklı yük tipi.
- Fonksiyonun kurulduğu verilerden ayrı doğrulama kayıtları tutulur.
- Motor kalkışı, çamaşır makinesi evre geçişi veya yeni bir sürücü/dalga biçimi, modelin otomatik olarak kapsadığı kabul edilmez; ayrı doğrulama gerektirir.
- PZEM karşılaştırma/etiketleme aracıdır; mutlak ground truth olarak sunulmaz.

### 17.5 Her deney noktasında tutulacak kayıt paketi

Her sabit çalışma noktası için tek kimlikli veri bloğu oluştur:
- Deney ID, tarih, yük etiketi/türü, dimmer konumu ve kararlı pencere başlangıç/bitişi.
- PZEM V/I/P/PF örnekleri, yayın zamanları, örnek sayısı ve pencere istatistikleri.
- BERO ham ADS1115 gerilim ve akım dizileri, her örneğin zaman damgası, MUX, PGA, SPS ve ADC kimliği.
- Kullanılan YAML/firmware sürümü, SCT kimliği ve kalibrasyon modeli/katsayısı.
- BERO V_RMS, I_RMS, aktif güç, PF, I_peak ve crest factor; örnekleme yetersizse ilgili alan “hesaplanmadı/güvenilmez” olarak işaretlenir.
- PZEM-BERO farkı, SCT/PZEM oranı, veri kalitesi ve teknik yorum.
- Ham CSV/LOG dosyası ile analiz raporu ayrı saklanır; yalnızca özet tablo ham verinin yerine geçmez.

**Kanıt durumu:** Önceki 100 W dimmer ve 8,5 W LED verileri bu çok değişkenli tasarımın gerekçesidir. Ham gerilim/akım dalga dizileri, zaman eşlemesi ve ADS1115'in PF için yeterliliği henüz doğrulanmadı.


### 17.6 Yarınki kayıt için pratik etiketler ve ölçüm penceresi alanları — 2026-11-28

Her log satırı veya kararlı pencere bloğu bir durum etiketi taşımalıdır:

- `settling`: Yük/dimmer ayarı yeni değişti; PZEM'in yeni yayını ve kararlı plato koşulu henüz oluşmadı. Analiz ve fonksiyon eğitimi için kullanılmaz.
- `steady`: Önceden belirlenmiş kararlılık şartı sağlandı; bu satır/blok kararlı pencere analizine alınabilir.
- Gerekirse `invalid`: veri boşluğu, geçersiz/NaN okuma, bağlantı kesilmesi veya pencere bozulması var; hesaplamaya alınmaz.

PZEM-REF-WROOM-01'in 5 saniyelik değeri yayınlama aralığı, PZEM'in kendi iç ölçüm/ortalama algoritmasının tam süresiyle aynı şey olarak kabul edilmez. Ayar değişiminden sonra en az bir tam 5 saniyelik yayın aralığı geçmesini bekle; ardından ardışık PZEM yayınlarının önceden belirlenmiş toleranslarda kararlı kaldığını görmeden pencereyi `steady` olarak işaretleme. Kararlılık toleransı ve gereken ardışık yayın sayısı deney başlamadan tanımlanır. Geçişe ait tüm satırlar `settling` olarak saklanır; silinmez, fakat kararlı analizden dışlanır.

#### 200 ms örnekleme penceresi ile 1 s yayın aralığını ayır

Mevcut ESPHome `ct_clamp` davranışında:
- `sample_duration: 200ms`: Her `ct_clamp` ölçüm güncellemesinde örneklerin toplandığı tek ölçüm penceresinin süresidir.
- `update_interval: 1s`: Yeni ölçüm/örnekleme çevriminin başlatılma aralığıdır.
- Bu iki değer, saniyede beş adet 200 ms pencerenin biriktirildiği anlamına gelmez. Mevcut yapı için her güncellemenin kendi 200 ms örnekleme fazı ve ayrı 1 s güncelleme ritmi vardır.
- ESPHome `ct_clamp` debug çıktısı, 200 ms fazında alınan gerçek kaynak örnek sayısını (`num_samples`) ve buradan hesaplanan efektif SPS değerini yazabilir. Bu sayı gerçek logdan alınmalı; ADC ayarındaki 860 SPS değeri doğrudan gerçek örnek sayısı kabul edilmemelidir.

Her ölçüm bloğunda şu zaman alanlarını ayrı tut:
- `load_change_timestamp`: yük/dimmer değişiminin zamanı.
- `pzem_publish_timestamp`: PZEM değerinin WROOM/HA tarafında yayınlandığı zaman.
- `measurement_window_start` ve `measurement_window_end`: BERO'nun gerçek örnekleme penceresinin başlangıç/bitişi; zaman damgası alınamıyorsa `estimated` diye işaretle.
- `measurement_window_duration_ms`: gerçekleşen ölçüm penceresi süresi.
- `ct_clamp_sample_duration_ms`: yapılandırılmış değer (mevcut referans YAML'de 200 ms).
- `ct_clamp_update_interval_ms`: yapılandırılmış değer (mevcut referans YAML'de 1000 ms).
- `source_sample_count`: 200 ms sırasında gerçekten okunan ADC kaynak örnek sayısı; debug/ham logdan alınamıyorsa boş bırak.
- `effective_sample_rate_sps`: gerçek örnek sayısı / gerçek pencere süresi ile hesaplanır.
- `window_status`: `settling`, `steady` veya `invalid`.

**Uygulama sınırı:** Mevcut Home Assistant `ct_clamp` RMS varlığı tek başına örnek başına zaman damgası, kaynak örnek sayısı veya ham dalga örneklerini taşımaz. Bu alanları doldurmak için debug log veya ayrı zaman damgalı ham veri kaydı gerekir. Alanları elde etmeden tahmini değer yazılmaz. Deneyin kısa veri kaydı için bu metadata ayrı bir CSV/JSON yan dosyasında tutulabilir ve özet satırındaki `window_id` ile birleştirilebilir.


### 17.7 Veri şemasının analizde sağlayacağı işlev ve ham veri ilkesi — 2026-11-28

Bu şema yalnızca veri düzeni değildir; kararlı/kararsız ölçümleri, sensör davranışını ve örnekleme kaynaklı sapmaları sonradan birbirinden ayırabilmek için deney kanıt zinciridir.

1. **Durum etiketleri:** `window_status` alanı `settling`, `steady` ve `invalid` kayıtlarını ayırır. Yük/dimmer değişiminden sonraki geçiş kayıtları silinmez; `settling` olarak saklanır ve kararlı pencere istatistiklerine katılmaz. Eksik/bozuk okumalar `invalid` olur. Yalnızca tanımlanmış kararlılık koşulunu sağlayan kayıtlar `steady` analiz kümesine girer.
2. **Zaman ilişkisi:** `load_change_timestamp`, `pzem_publish_timestamp`, `measurement_window_start/end` ve `measurement_window_duration_ms` alanları PZEM'in yayın zamanı ile BERO'nun gerçek 200 ms örnekleme penceresinin örtüşme/gecikme ilişkisini sonradan incelemeyi sağlar. Bu damgalar PZEM'in kendi iç ölçüm veya ortalama penceresini tek başına kanıtlamaz; o davranış ayrıca belgelenmedikçe bilinmiyor olarak kalır.
3. **Gerçek örnekleme kanıtı:** `source_sample_count` ve `effective_sample_rate_sps` yalnızca debug/ham kayıttan elde edilmişse yazılır. ADC konfigürasyonundaki teorik SPS değeri gerçek örnek sayısının yerine geçmez. Pencere süresi ve sayaç bilgisi yoksa alanlar boş/unknown kalır; tahmin üretilmez.
4. **200 ms / 1 s ayrımı:** `ct_clamp_sample_duration_ms=200` her RMS ölçüm çevriminin örnek toplama penceresini, `ct_clamp_update_interval_ms=1000` yeni ölçüm çevriminin güncelleme aralığını gösterir. Bu iki değer birleştirilmiş beş adet 200 ms pencere olarak yorumlanmaz.
5. **Ham veri ve analiz yorumu ayrımı:** Orijinal ADS1115 örnekleri, zaman damgaları ve PZEM yayınları değiştirilmeyen ham kayıt olarak saklanır. Pencere seçimi, dışlama, filtreleme, birim dönüşümü, katsayı hesabı ve grafikler ayrı analiz çıktısı/raporu olur. Her analiz kaydı kullandığı ham veri dosyasını, yazılım/yöntem sürümünü ve parametreleri referans verir. Aynı ham veri daha sonra farklı hipotezlerle tekrar değerlendirilebilir.
6. **Modelin korunması:** Ham kayıtların sonradan farklı yöntemlerle analiz edilmesi MOD2-GRV001 V1.6 modelini otomatik olarak değiştirmez. V1.6'nın (K(x)=26.89+5.39e^{-x/0.882}) fonksiyonu korunur; PF/dalga biçimi kaynaklı yeni bir düzeltme ayrı model/sürüm ve bağımsız doğrulama ister.

**Kanıt durumu:** Bu maddeler veri yönetimi ve deney metodolojisi kararıdır. PZEM/BERO pencere çakışması, gerçek örnek sayısı ve ham çift kanal veri yolu yarınki testte mevcut log imkânlarıyla doğrulanacaktır.


### 17.8 Gerçek hayat yükleriyle PF doğrulaması — 2026-11-28

PF deneyi yalnızca ZMPT101B trimpotunun veya dimmerin dalga üzerindeki etkisine indirgenmeyecektir. Amaç, evde gerçekten karşılaşılan farklı yük tiplerinde SCT013 ölçüm sapmasının PF, akım büyüklüğü ve dalga biçimiyle nasıl değiştiğini görmektir. Dimmerli akkor deneyleri kontrollü karşılaştırma grubu olarak tutulur; gerçek hayat yüklerinin yerine geçmez.

#### Öncelikli LED ampul serisi: 1 / 2 / 3 ampul

Kullanıcının elinde üç adede kadar LED ampul bulunduğu bildirildi. Bu, aynı yük ailesinde toplam akım seviyesini basamaklandırmak için ilk tercih edilecek gerçek hayat deneyidir:

1. Tek LED ampul ile kararlı çalışma noktası kaydedilir.
2. İki LED ampul birlikte çalıştırılır; yeni çalışma noktası için PZEM kararlılığı yeniden beklenir ve kayıt alınır.
3. Üç LED ampul birlikte çalıştırılır; aynı kararlılık ve kayıt adımları tekrarlanır.

Bu seri, özellikle aynı marka/model/watt değerindeki ampullerle yapılırsa LED yük ailesini mümkün olduğunca sabit tutarak toplam akımın etkisini incelemeye yardım eder. Ampuller aynı değilse her ampulün marka/modeli ve nominal gücü ayrı yazılır; kombinasyonlar açıkça etiketlenir ve aynı yük tipi/aynı dalga biçimi kabul edilmez. PF'nin üç ampul sayısında aynı kalacağı varsayılmaz; her noktadaki PZEM PF, V, I ve P ayrı kaydedilir. Birden fazla anahtarlamalı sürücünün birlikte çalışması toplam akım dalga biçimini değiştirebilir.

#### Diğer gerçek hayat yükleri

| Yük | Deney amacı | Kayıt / dikkat |
|---|---|---|
| Vantilatör | Motorlu yükte akım dalgası ve PF davranışını gözlemek | Sabit hız kademesinde çalıştır; her hız kademesi ayrı çalışma noktasıdır. İlk kalkış geçişi ayrı tutulur. Hız kontrol tipini biliniyorsa kaydet; bilinmiyorsa varsayma. |
| Telefon şarjı | Anahtarlamalı adaptör ve değişen şarj talebini gerçek kullanımda gözlemek | Adaptör modeli, telefonun yaklaşık şarj durumu ve kullanım durumu kaydedilebiliyorsa yaz. Uzun süre kararlı kalması beklenmez; kısa kararlı segmentler aranır, kalan zaman serisi dinamik veri olarak saklanır. |
| Daha güçlü LED aydınlatma | LED sürücü davranışının daha yüksek toplam akımda sürüp sürmediğini görmek | Ampul adedi, tekil nominal güç ve model bilgisi kaydedilir. |
| Dimmerli 100 W akkor | Kontrollü faz kesme/dalga biçimi karşılaştırması | Gerçek hayat yükleriyle aynı veri sınıfına konmaz; ayrı kontrollü deney grubu olarak tutulur. |

Yüklerin akım seviyesi ve PF'si önceden varsayılmaz. Vantilatörün belirli bir PF veya akım değerinde olacağı kabul edilmez; gerçek PZEM ve BERO ölçümleri kaydedilir.

#### Kararlı ve dinamik yükleri ayır

Deney kayıt durumları şu şekilde kullanılır:

- settling: Açma/kapama, dimmer/hız ayarı veya belirgin yük değişiminden sonraki bekleme bölümü.
- steady: PZEM'in ardışık yayınları ve BERO ölçümü önceden belirlenmiş toleranslarda kararlı plato oluşturmuştur.
- dynamic: Veri geçerlidir fakat akım/güç/PF zaman içinde değişmektedir. Telefon şarjı gibi yüklerde bu veri silinmez veya invalid sayılmaz; kararlı nokta kalibrasyonuna katılmadan ayrı dinamik analiz olarak saklanır.
- invalid: Veri boşluğu, bozuk/NaN değer, bağlantı/ölçüm hatası veya güvenilir zaman damgası kaybı vardır.

Dinamik yükte kısa bir aralık gerçekten kararlı hale gelirse o alt aralık ayrı steady pencere kimliği alabilir. Aksi durumda seri dynamic olarak korunur. Böylece telefon şarjının uzun süre sabit kalması beklenmez.

#### Deney önceliği

1. Tek LED, iki LED, üç LED serisi (ampul kimlikleri ve güçleri kaydedilerek).
2. Vantilatörün sabit hız kademeleri.
3. Telefon şarjı; kısa steady aralıklar bulunursa ayrı pencereler, bulunamazsa dynamic kayıt.
4. Dimmerli akkor; kontrollü dalga biçimi karşılaştırması olarak ayrı grup.

Her yükte PZEM kararlı yayınları beklenir; geçiş satırları silinmez, settling/dynamic olarak etiketlenir. Yalnızca steady pencereler kararlı nokta katsayısı üretiminde kullanılır. Dynamic kayıtlar kendi zaman bağlamında analiz edilir.

**Kapsam sınırı:** Bulunan ampirik ilişki yalnızca test edilmiş yük, akım, PF, dalga biçimi ve çalışma aralığında geçerli adaydır. Motor kalkışı, çamaşır makinesi veya yeni yük evresi ayrıca doğrulanmalıdır. Bu bölüm deney planıdır; LED ampuller, vantilatör veya şarj cihazıyla yeni fiziksel test yapılmış sonucu değildir.


### 17.9 1 → 2 → 3 LED basamaklarının pratik uygulaması — 2026-11-28

Aynı marka/model ve aynı nominal güçteki LED ampullerle 1, 2 ve 3 ampul grupları, aynı LED sürücü ailesini koruyarak toplam akım seviyesini basamaklandırmak için kullanılacaktır. Bu, ilk gerçek hayat deney serisidir.

**Deney adımları:**
1. Tek LED'i çalıştır; yük değişim zamanını (`load_change_timestamp`) kaydet. PZEM yayınlarını izle. Geçiş boyunca `settling` kullan; PZEM değerleri ve BERO ölçümü kararlı koşulu sağlayınca yeni `window_id` ile `steady` veri penceresi aç.
2. İkinci LED'i ekle; yeni yük değişim zamanını kaydet. Önceki pencereyi kapat. PZEM'in yeni çalışma noktasına oturmasını bekle ve aynı kayıt adımlarını tekrarla.
3. Üçüncü LED'i ekle; aynı geçiş ve kararlılık protokolünü yeniden uygula.
4. Her kademede PZEM V/I/P/PF, BERO akımı ve mevcutsa ham dalga/örnek bilgileri ayrı kaydedilir. Ampul adedi tek başına yük kimliği değildir; ampullerin model ve nominal güçleri de yazılır.

**Bu serinin bilimsel/teknik yorumu:**
- Aynı model ampuller kullanıldığında sürücü ailesi büyük ölçüde sabit tutulurken toplam akım artar; bu, SCT ölçüm sapmasının sinyal genliğiyle değişip değişmediğini incelemek için yararlı bir başlangıçtır.
- PF'nin, crest factor'ün ve dalga biçiminin 1/2/3 ampul adımında aynı kalacağı varsayılmaz. Her basamakta PZEM PF ölçülür; (I_{RMS}), (I_{peak}) ve crest factor yalnız ham veri yeterliyse hesaplanır.
- Aynı model ampullerin paralel toplamı yaklaşık aynı biçimde ölçeklense bile sürücü toleransı, açılış davranışı ve akım darbelerinin faz/zaman ayrıntısı nedeniyle dalga biçimleri kusursuz özdeş kabul edilmez.
- PF ve crest factor benzer kalırken SCT/PZEM oranı akımla değişirse genlik/düşük seviye etkisi için kanıt güçlenir. PF veya crest factor de değişirse sonuç çok değişkenli olarak yorumlanır; yalnız akım genliğine bağlanmaz.
- Ampuller farklı marka/model/güçteyse tekli ve çoklu kombinasyonlar ayrı `load_id` ile tutulur; “aynı sürücü karakteri” varsayımı yapılmaz.

**Zamanlama notu:** `load_change_timestamp` yük ekleme anını, `pzem_publish_timestamp` ise yeni PZEM değerinin yayınlandığı anı kaydeder. İki damga arasındaki fark tek başına PZEM'in iç ölçüm gecikmesi değildir; sadece olay ile yayın arasındaki gözlenen süreyi verir. Geçiş örnekleri silinmez, `settling` olarak saklanır. `steady` sınıfı, önceden tanımlanmış ardışık PZEM kararlılığı ve BERO kararlılığı sağlandıktan sonra başlar.

**Kanıt durumu (2026-11-28 güncellemesi):** Tek LED ve çift LED için kullanıcı tarafından aktarılmış history (51) özetleri artık mevcuttur. Ham CSV bu aktarımda bulunmadığından bağımsız yeniden hesaplama yapılmamıştır. Sonuçlar ve sınırlamalar için [ZMPT/ADS1115 ve LED PF ön sonuçları](DENEYLER/ZMPT-ADS-A3-LED-PF-ARA-SONUC-2026-11-28.md) raporuna bakın. Üçüncü LED basamağı ve diğer yük aileleri henüz beklemektedir.


---

## 18. ZMPT/ADS1115 ve tek/çift LED ön sonuçları — 2026-11-28

Kullanıcının sohbet aktarımında history (43), (47), (48), (49), (50) ve (51) kayıtlarına ait sayısal özetler ile ilk ESP32 dahili ADC logu yer almaktadır. Bu özetler ayrı bir deney raporunda saklandı:

[ZMPT/ADS1115 ve LED PF ön sonuçları — 2026-11-28](DENEYLER/ZMPT-ADS-A3-LED-PF-ARA-SONUC-2026-11-28.md)

### 18.1 Güncellenen bulgular

- ZMPT101B + ADS1115 No.10 A3_GND, K=644.8 zincirinin yüksüz (yük akımı 0 A, şebeke mevcut) ve PF≈1 / ~109 W yük özetlerinde PZEM gerilimine yakın sonuç verdiği bildirilmiştir.
- history (50) tek 8.5 W LED özetinde PZEM PF≈0.66 iken PZEM/ESP SCT akım oranı yaklaşık 0.496 olarak aktarılmıştır.
- history (51) tek LED → çift LED geçişinde PF medyanı 0.660 → 0.730, PZEM/ESP akım oranı 0.4959 → 0.5990 olarak aktarılmıştır.
- Bu iki LED noktası PF ile birlikte değişen bir akım düzeltme oranı hipotezini destekler; PF'nin tek başına neden olduğunu kanıtlamaz.
- history (49) için aktarılan 0.474/0.464 A medyanları ile son formül özetindeki 0.4395/0.4475 A noktaları aynı istatistik/pencere olarak doğrulanmamıştır.

### 18.2 TEST4 kod önerisi kararı

Sohbetin sonunda önerilen V1.7-ADS-A3-TEST4 kodu yüklenmiş, derlenmiş veya donanımda denenmiş değildir. Kodun pf_est değişkeni ZMPT gerilim-akım örneklerinden değil, yalnızca akım seviyesinden türetilmektedir; bu nedenle gerçek PF ölçümü değildir. Önerilen akımdan pf_est eşlemesi çift LED noktasında 0.79 üretirken aktarılan PZEM PF medyanı 0.729'dur. Bu haliyle kod, gözlenen oranı kendi iç hesabıyla yeniden üretememektedir.

**Karar:** TEST4 çalışan sürüm olarak kabul edilmez ve MOD2-GRV001 içine eklenmez. PF/akım düzeltme araştırması MOD2-GRV002 altında sürer. Yeni bir basit ampirik aday, farklı yüklerden veri ve eğitim noktalarından ayrı doğrulama olmadan uygulanmayacaktır.

### 18.3 Kanıt ve devam

Ham history CSV dosyaları sohbet aktarımında ekli değildir. Bu nedenle rapor ikincil kaynak statüsündedir; bağımsız CSV analizi değildir. Ham CSV'ler sağlandığında pencere seçimleri, istatistikler ve PF=1 karşılaştırma noktası yeniden hesaplanmalıdır. Sonraki deneyler: üçüncü LED, vantilatörün sabit hız kademeleri ve telefon şarjı. MOD2-GRV001 V1.6 korunur.


---

## 19. V1.6 zamanlama teşhisi — history (70), 2026-11-29

01:04 Türkiye saati yeni kod başlangıcı kabul edilerek `history (70).csv` ham CSV üzerinden analiz edildi. Bu çalışma V1.6'yı yalnızca zamanlama teşhis sürümü olarak ele alır; V1.5'in V-I eşlemesi ve filtreleri korunmuştur. V1.6 doğrusal enterpolasyon yapmaz. Zaman damgası ADC'nin gerçek örnekleme anı değil, dönüşüm sonucunun I²C üzerinden okunduğu andır.

- 192 ölçüm penceresinde süre medyanı 201.12 ms; eşleşmiş örnek hızı medyanı 462.14 SPS; akım örnek aralığı medyanı 2163.52 µs bulundu.
- V-I eşleme oranı medyanı 0.50099; orta nokta sapması medyanı 2.17 µs olarak kaydedildi. Bunlar dönüşüm sonucu okuma zamanlarından türetilen teşhislerdir, gerçek ADC aperture zamanını doğrudan göstermez.
- Ham Vrms 208.63–227.14 V, Irms 0.1548–0.1952 A aralığında değişmeye devam etti. Bu kayıt RMS değişiminin nedenini belirlememektedir.
- PZEM karşılaştırma alanlarının kayıt sayıları farklı ve sınırlıdır; doğrudan aynı pencere kalibrasyonu olarak yorumlanmaz.
- PF doğruluğunda iyileşme kanıtlanmamıştır. Analog giriş, bias, MUX/yerleşme ve hesaplama etkileri mevcut CSV ile ayrıştırılamaz.

Tam istatistikler, veri sayıları, sınırlamalar ve karar: [V1.6 zamanlama teşhisi / history (70) — 2026-11-29](DENEYLER/V1-6-ZAMANLAMA-TESHISI-HISTORY-70-2026-11-29.md).

**Karar:** V1.6 değiştirilmez; yalnız zamanlama teşhis deneyi olarak korunur. Katsayı, filtre veya PF formülü değiştirilmez. Bir sonraki teknik inceleme analog giriş davranışına yönelir. Ham CSV kaynak dosyası değiştirilmemiştir; rapor analiz çıktısıdır.


## 2026-12-02 — RN-SCT-VI-PF-0.2 ayrı deney kolu

MOD2-GRV002 kapsamında, ana ZMPT101B deney planını değiştirmeden RN130024 + SCT013 tabanlı ayrı bir kod kolu çalıştırıldı. Codex tarafından sağlanan `RN-SCT-VI-PF-0.2` YAML ve ESP32D2 runtime logu sürüm bazında depolandı.

- **Kod:** [RN-SCT-VI-PF-0.2 esp32d2.yaml](KOD/RN-SCT-VI-PF-0.2/esp32d2.yaml)
- **Ham log:** [2026-12-02 runtime logu](LOG/RN-SCT-VI-PF-0.2/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.2-RUNTIME.txt)
- **Yorumlu rapor:** [RN-SCT-VI-PF-0.2 runtime ve öncesi/sonrası analizi](RAPOR/RN-SCT-VI-PF-0.2/2026-12-02-RN-SCT-VI-PF-0.2-RUNTIME-ANALIZI.md)

### Sonuç özeti

- Vrms için ham A2 örnekleri kullanıldı; enterpolasyonlu V dizisi yalnız V-I güç hesabında tutuldu.
- Runtime logunda 38 pencere; ortalama Vrms 233.684 V, Irms 0.5105 A, aktif güç 18.108 W, görünür güç 119.295 VA ve PF 0.1519.
- Tüm 38 pencerede I2C hata ve dönüşüm timeout sayısı 0; `VALID`, `I_VALID`, `PF_VALID` alanları 1. Bunlar yazılım kalite/eşik kontrolleridir, ölçüm doğruluğu kanıtı değildir.
- Kullanıcının history (80) öncesi/sonrası özetinde Vrms 185.95 V → 233.53 V oldu; PZEM geçiş boyunca 233.57 → 233.43 V aralığında kaldı. Ham RN RMS 0.13092 → 0.16441 V oldu. Gerilim düzeltmesi başarılı kabul edildi.
- Akım 0.512 A'da değişmedi. Aktif güç 17.03 → 18.60 W ve PF 0.179 → 0.155 kaldı; PZEM yaklaşık 110.5 W ve PF 1.00 gösterdi. Güç/PF sorunu çözülmedi.
- Eşleşmiş hız log ortalaması 261.61 çift/s; 50 Hz'de yaklaşık 5.2 çift/çevrim. Ortalama çift aralığı yaklaşık 3.82 ms / 68.7° temel frekans fazı. Zaman damgası dönüşüm register okuması sonuna ait olduğundan gerçek ADC aperture zamanı değildir.

**Karar:** `K_RN=1420.4` veya MOD2-GRV001 V1.6 akım modeli değiştirilmez. Aktif güç/PF çıktısı geçerli kabul edilmez. V-I zaman eşleme, örnekleme yoğunluğu/aliasing ve SCT analog faz davranışı ayrı incelenecek. `history (80).csv` ham dosyası bu oturumda yüklenmediği için yalnız kullanıcının sağladığı özet tablo kaydedildi; ham CSV'den bağımsız yeniden hesaplama yapılmadı.

Bu RN kolu, MOD2-GRV002'nin ZMPT101B ana planını tamamlamaz, iptal etmez veya onun yerine geçmez.


## 2026-12-02 — RN-SCT-VI-PF-0.3 sabit 50 Hz sinüs-fit ön runtime

RN-SCT-VI-PF-0.2 sonrasında ham RN gerilim örneklerine sabit 50 Hz sinüs modeli uyduran ayrı bir sürüm derlenip ESP32D2 üzerinde çalıştırıldı.

- **Kod:** [RN-SCT-VI-PF-0.3 esp32d2.yaml](KOD/RN-SCT-VI-PF-0.3/esp32d2.yaml)
- **Ön runtime log:** [ESP32D2 RN-SCT-VI-PF-0.3 ön logu](LOG/RN-SCT-VI-PF-0.3/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.3-ON-RUNTIME.txt)
- **Rapor:** [Sinüs-fit ön runtime analizi](RAPOR/RN-SCT-VI-PF-0.3/2026-12-02-RN-SCT-VI-PF-0.3-SINUS-FIT-ON-RUNTIME-ANALIZI.md)

### Runtime özeti

- ESPHome 2026.11.1 firmware build zamanı 05:51:26 +0300; ESP32D2 API bağlantısı ve handshake başarılı; ilk ölçüm 05:53:04.465.
- 33 pencere; ortalama Vrms 234.012 V, Irms 0.5108 A, P 21.08 W, S 119.55 VA, PF 0.1763.
- Eşleşmiş V-I hızı 266.87 çift/s; N_V ortalama 54.94, N_I ortalama 53.94; pencere ortalama 202 ms.
- 33/33 pencerede I2C_ERR=0, TIMEOUT=0, VALID=1, I_VALID=1, PF_VALID=1.
- Vraw ortalaması 0.1647465 V, Vfit ortalaması 0.1647560 V; aralarındaki fark yalnız %0.0058. Ortalama FIT_ERR 0.002774 V; maksimum 0.009697 V.

**Yorum:** 50 Hz fit ve hata tanısı çalışmıştır; ancak ortalama Vfit, Vraw değerinden anlamlı derecede farklı değildir. Gerilim sinüs-fit yöntemi bu ön logda gerilim genliğini artıran bir iyileşme göstermemiştir. P ve PF, 0.2 runtime ortalamasına göre daha yüksek görünse de aynı PZEM/yük koşulunda eşzamanlı A/B deneyi kanıtı yoktur. Bu nedenle PF doğruluğu veya iyileşmesi kabul edilmez.

**Sınırlamalar:** 50 Hz sabit varsayılır; fit gerilimin yalnız temel bileşenini temsil eder. Akım eşleşme hızı yaklaşık 267 çift/s (~5.3 çift/50 Hz çevrimi, yaklaşık 133 Hz Nyquist); harmonikli akımı temsil etmeye yetmez. `sample_time_us` dönüşüm register okuması sonudur, gerçek ADC aperture merkezi değildir. MUX kanalları eşzamanlı değildir. `PF_VALID=1` yazılım kontrol bayrağıdır, fiziksel PF doğrulaması değildir.

**Karar:** 0.3 sürümü ve ön runtime logu arşivlenir; `K_RN=1420.4` ve MOD2-GRV001 V1.6 akım modeli değiştirilmez. Aktif güç/PF başarısız veya doğrulanmamış kalır. ZMPT101B ana deney planı açık kalır. 05:40–05:45 aralıklı kullanıcı grafiği 0.2 geçişini gösterir; 0.3 ön logu 05:53'te başladığı için bu grafik 0.3 kanıtı değildir.


## 2026-12-02 — history (82): sabit 100 W ampul yükünde 0.2 / 0.3 uzun karşılaştırması

Kullanıcı, 06:00 yerel saatte deney boyunca yükün **sabit 100 W ampul** olduğunu doğruladı. Böylece 05:53:03.649 civarındaki 0.2 → 0.3 geçişi aynı yük altında yazılım önce/sonra karşılaştırması olarak ele alındı.

- **Ham CSV:** [history (82) — sabit 100 W yük](LOG/RN-SCT-VI-PF-0.3/2026-12-02-HISTORY-82-100W-SABIT-YUK.csv)
- **Birleştirilmiş Codex + teknik değerlendirme:** [history (82) uzun önce/sonra raporu](RAPOR/RN-SCT-VI-PF-0.3/2026-12-02-HISTORY-82-SABIT-100W-ONCESI-SONRASI-ANALIZI.md)
- **0.3 kod:** [RN-SCT-VI-PF-0.3 esp32d2.yaml](KOD/RN-SCT-VI-PF-0.3/esp32d2.yaml)
- **Ön runtime logu:** [0.3 ESP32D2 ön logu](LOG/RN-SCT-VI-PF-0.3/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.3-ON-RUNTIME.txt)

### Ham CSV'den yeniden hesaplanan medyanlar

| Ölçüm | 0.2 öncesi | 0.3 sonrası |
|---|---:|---:|
| BERO Vrms | 234.0089 V | 233.8685 V |
| PZEM Vrms | 233.8500 V | 233.7000 V |
| BERO Irms | 0.512136 A | 0.511373 A |
| PZEM akım | 0.4740 A | 0.4735 A |
| BERO aktif güç | 18.7819 W | 21.3024 W |
| PZEM aktif güç | 110.8000 W | 110.7000 W |
| BERO görünür güç | 119.8254 VA | 119.6338 VA |
| BERO PF | 0.157145 | 0.178060 |

- PZEM aktif güç medyanı yalnız 0.10 W azaldı; PZEM gerilim 0.15 V, akım medyanı 0.0005 A azaldı. Bu, sabit yük beyanını destekler.
- BERO gerilim, akım ve görünür güç medyanları da neredeyse sabit kaldı. BERO aktif güç %13.42 ve PF 0.0209 mutlak yükseldi. Bu artış yük değişiminden değil, 0.3'te değişen fit-temelli güç hesap yolundan kaynaklanan algoritmik etki olarak değerlendirilmelidir; ancak doğru sonuca yaklaştırdığı kanıtlanmamıştır.
- BERO aktif gücü PZEM'in yalnız %19.24'üdür; fark 89.40 W / yaklaşık %80.76 düşük. Akımın PZEM'den yaklaşık %8 yüksek olması bu büyüklükte güç farkını açıklamaz.
- Vraw ve Vfit medyanları 0.1646473 / 0.1646498 V; fark yalnız yaklaşık %0.0015. Fit RMS artık medyanı 0.0024285 V. 50 Hz fit çalışıyor, ancak ham RMS'e anlamlı genlik düzeltmesi getirmiyor.
- Sonraki örnekleme hızı medyanı 267.1 çift/s, pencere medyanı 202.2 ms; 50 Hz'de yaklaşık 5.34 çift/çevrim ve 133.5 Hz Nyquist. 150 Hz üçüncü harmonik doğrudan temsil edilemez.
- PZEM akım state kayıtları öncesi 5 / sonrası 4, PZEM PF state kaydı CSV'de yalnız bir adettir. Bu sayılar gerçek poll sayısı değildir; `last_changed` aynı değer yayınlarını göstermeyebilir. PZEM aktif güç ve gerilim medyanları çok daha sık kaydedilmiştir.

**Birleştirilmiş sonuç:** Codex'in “gerilim iyi, akım yaklaşık +%8, aktif güç/PF sınırlı iyileşti ama hâlâ yanlış” yorumu ham CSV ile desteklenir. Ek teknik değerlendirme: BERO'nun V/I/S büyüklükleri sabit kalırken P artmıştır; bu, faz/zaman eşlemesi ve örnekleme yolunun ana araştırma alanı olduğunu güçlendirir. 0.178 PF sinüzoidal varsayımında yaklaşık 79.7° eşdeğer açıya denk gelir; bu ölçülmüş faz değildir ve bozulmuş dalga şekillerinde `acos(PF)` gerçek fazı vermez.

**Karar:** 0.3 fit kodu çalışmaktadır fakat aktif güç/PF kabul edilmez. `K_RN=1420.4`, MOD2-GRV001 V1.6 K(x) modeli ve PF trimsiz yaklaşım korunur. Akım kalibrasyonu veya PF katsayısı bu CSV'ye bakarak değiştirilmez. Gerçek V-I örnekleme zaman merkezi, MUX yerleşmesi ve SCT analog faz cevabı güvenli düşük gerilim düzeneğinde ayrıştırılmalıdır. ZMPT101B ana deney planı açık kalır.


### Ek kullanıcı teyidi — 100 W akkor ampul ve PF≈1

Kullanıcı, deney yükünün 100 W akkor ampul olduğunu ve bu yükte PF'nin yaklaşık 1 olması gerektiğini teyit etti. Akkor flamanlı ampul dirençsel yük olduğundan bu fiziksel beklenti uygundur; PF'nin tam 1.000 olması şart değildir ancak 0.178 kabul edilemez. 0.3 sonrası PZEM 233.70 V / 0.4735 A / 110.70 W ile yaklaşık birim PF büyüklükleri gösterirken BERO 233.8685 V / 0.511373 A / 21.3024 W / 119.6338 VA / PF 0.17806 üretmiştir. PZEM PF entity'si CSV'de tek state kayıtlıdır; uzun dönem PZEM PF trendi kanıtı olarak sunulmaz. Buna rağmen yükün dirençsel niteliği PF≈1 için fiziksel referanstır.

**Öncelik:** (1) SCT analog faz gecikmesi/polaritesi, (2) ADS1115 MUX ve gerçek conversion/aperture zamanı, (3) V-I zaman eşlemesi/interpolasyon, (4) akım genlik kalibrasyonu. PF trim veya ampirik çarpan eklenmeyecek; önce ham zaman damgalı V-I örnekleri incelenecek. Güvenli izole düşük gerilim test düzeneği kullanılacak.

## Adımlı kod deney serisi — 2026-12-02

MOD2-GRV002 kapsamında RN-SCT-VI-PF-0.3 tabanından ayrı kod deney serisi açıldı. STEP-01 iki VI eşleştirme yolunu aynı pencerede çalıştırdı ve history (83) ile sonuçlandı. 160 BERO penceresinde 50 Hz-fit medyanı 24,73 W / PF 0,209; komşu örnek medyanı 20,51 W / PF 0,173'tür. Aynı damgalı ilk PZEM referansı 110,6 W / 0,474 A / PF 1,00'dır; PZEM V ve frekans unavailable'dır. İki BERO yolu da aktif güç/PF doğrulamasını geçmedi. Komşu örnek yöntemi varsayılan yapılmaz; katsayı veya PF trim değiştirilmez.

- [Kod deney serisi ana sayfası](KOD-DENEY-SERISI/README.md)
- [STEP-01 sonuç raporu](KOD-DENEY-SERISI/STEP-01-AYNI-PENCERE-Iki-HESAP.md)
- [STEP-01 YAML](KOD-DENEY-SERISI/STEP-01-AYNI-PENCERE-Iki-HESAP.yaml)
- [STEP-02 PZEM kayıt kontrolü](KOD-DENEY-SERISI/STEP-02-PZEM-REFERANS-KAYIT-KAPSAMI.md)

**Güncel devam noktası:** Önce STEP-02 ile PZEM V/I/P/PF telemetrisinin birkaç dakika HA history'ye tekrar eden kayıtlar olarak alındığını doğrula. Ardından STEP-03'te ADS1115 V/I dönüşüm zamanları tanılanacak. STEP-01 YAML kullanıcı bildirimiyle ESPHome'da derlenip OTA ile çalıştırılmıştır; doğruluk doğrulanmamıştır.



## 2026-12-27 — Yeni sabit akkor test yükü: E14 / 7 W nominal

Kullanıcının 27.12.2026 tarihli Home Assistant history CSV'si ve ürün bilgisiyle yeni bir sabit akkor yük test envanterine eklendi. Bu yük, daha önce kayıtlarda bulunan 42 W, 57 W ve 100 W (ayrıca MOD2-GRV001 geçmişinde 150 W) akkor/rezistif yük noktalarından ayrı bir düşük güç noktasıdır.

### Donanım kimliği ve ürün bilgisi
- **Test yükü kimliği:** `BERO-HW-LOAD-INC-007`
- **Ürün:** tek-iş Tuz Lambası Ampulü, şeffaf
- **Tip:** akkor flamanlı ampul; E14 duy; C9 1/2 şekil
- **Nominal etiket gücü:** 7 W
- **Satın alınan miktar:** 2 adet
- **Testteki rolü:** düşük güçlü, sabit ve tekrarlanabilir akkor referans yükü
- **Ölçüm düzeneği:** MOD2-BENCH-01 / ESP32D2 BERO ölçümü; PZEM-REF-WROOM-01 karşılaştırma referansı

### 27.12.2026 gerçek ölçüm özeti
Kaynak dosya: kullanıcı tarafından sağlanan `history - 2026-12-27T202027.487.csv` (1.780 satır; entity_id, state, last_changed). Sıfır olmayan ve yükün kararlı olduğu bölümdeki önceki CSV değerlendirmesi:

| Ölçüm | Ortalama |
|---|---:|
| PZEM aktif güç | 9.657 W |
| BERO ESP32D2 aktif güç | 9.542 W |
| PZEM akım | 43.5 mA |
| BERO akım | 42.5 mA |
| PZEM gerilim | 224.56 V |
| PZEM PF | 0.981 |
| BERO PF | 0.9966 |

BERO aktif güç ortalaması PZEM'den 0.115 W (yaklaşık %1.19) düşüktür. Bu sonuç yalnızca bu yükte ve bu kayıt penceresinde iki ölçüm yolunun yakınlığını gösterir; sensörün tüm aralıkta kalibrasyonını veya PZEM'in mutlak doğruluğunu kanıtlamaz.

### Mevcut akkor yük noktalarıyla ilişki

| Yük noktası | Kayıt durumu / kullanım |
|---|---|
| 7 W nominal E14 akkor | Yeni düşük güç sabit yük; 27.12.2026 HA verisi mevcut |
| 42 W | Önceki Modül 2 deneylerinde kayıtlı |
| 57 W | Önceki Modül 2 deneylerinde kayıtlı |
| 100 W | Önceki sabit/dimmerli akkor deneylerinde kayıtlı; deney koşulları birbirinden ayrı tutulur |
| 150 W | MOD2-GRV001 tarihsel deney noktasında kayıtlı |

Nominal ürün gücü ile ölçülen elektriksel aktif güç birbirinin yerine kullanılmaz. Yeni ampul 7 W nominal olarak envantere girer; bu kayıtta ölçülen çalışma gücü yaklaşık 9.5–9.7 W bandındadır. Fark, tekrar ölçüm ve fiziksel çalışma koşulları incelenmeden kalibrasyon hatası veya ürün arızası olarak sınıflandırılmaz.

**Kanıt ve sınır:** Ürün ekran görüntüsü ürün tipini/nominal etiketi destekler; HA CSV ölçüm kanıtıdır. Ham CSV, [2026-12-27 Home Assistant history — 7 W E14 sabit akkor yük](LOG/AKKOR-SABIT-YUK/2026-12-27-HISTORY-7W-E14.csv) adıyla depoya arşivlendi (1.781 satır). Gerçek ESPHome runtime logu ayrıca sağlanmadığı için log örneği uydurulmamıştır. Bu kayıt bir test yükü envanter güncellemesidir; yeni sensör katsayısı, PF algoritması veya firmware değişikliği değildir.


## 2026-12-27 — Yeni yüksek akım sabit test yükü: 1500 W rezistif cihaz

Kullanıcının ürün açıklaması ve 27.12.2026 Home Assistant history kaydıyla yeni yük envantere eklendi.

### Donanım kimliği ve sınıfı
- **Test yükü kimliği:** `BERO-HW-LOAD-INC-008`
- **Nominal sınıf:** 1500 W
- **Yük tipi:** Doğrudan rezistif; elektronik kontrol/devre bulunmuyor.
- **Kullanıcı bildirimi:** Yaklaşık 7 A çalışma akımı.
- **Test rolü:** Yüksek akımda sabit/kararlı dirençli yük noktası.
- **Karşılaştırma:** ESP32D2 BERO akım ölçümü ve ZMCT206-1500 ölçümü; PZEM-REF-WROOM-01 referans.

### 27.12.2026 ölçüm özeti
Kaynak CSV: `history - 2026-12-27T203946.754.csv` (1.087 satır). Yük geçişleri dışarıda bırakılarak 23:15:36–23:16:06 yerel zamanındaki kararlı yüksek akım penceresi değerlendirildi.

| Ölçüm | Ortalama |
|---|---:|
| PZEM gerilim | 226,08 V |
| PZEM akım | 6,9854 A |
| BERO ESP32D2 akım | 6,9486 A |
| ZMCT206-1500 akım | 7,1137 A |
| PZEM aktif güç | 1.579,3 W |
| BERO ESP32D2 aktif güç | 1.566,7 W |

Ürün nominal 1500 W sınıfındadır; ölçülen aktif güç yaklaşık 1.579 W'tır. Nominal değer ölçülen değer olarak kullanılmaz.

### Ölçüm aralığına ilişkin gözlem

Bu deneyde yeni bir katsayı veya denklem türetilmemiştir. Mevcut BERO kodu ve mevcut ölçüm denklemi değiştirilmeden, daha önceki düşük akım testiyle birlikte yaklaşık **0,04 A–6,95 A** aralığında tutarlı ölçüm alınabildiği gözlenmiştir. 7 W sınıfı akkor yük düşük akım ucunu, bu 1500 W rezistif yük ise yüksek akım ucunu temsil eder.

Bu sonuç, iki farklı yük seviyesinde mevcut ölçüm zincirinin çalıştığını gösteren deney gözlemidir; tek başına aralıktaki her noktada doğruluk/lineerlik sertifikasyonu değildir. Firmware, katsayılar ve denklem aynen korunmuştur.


### 5 A sınıfı sensörle yaklaşık 7 A okuma gözlemi

Kullanıcı, 1500 W doğrudan rezistif yük deneyinde yaklaşık **6,95–7 A** akımın mevcut **5 A sınıfı sensör** ile de başarıyla okunduğunu bildirdi. Bu, mevcut kod/denklemle elde edilmiş bir deney gözlemidir; sensörün 7 A sürekli çalışmaya uygun olduğunu, bu akımda doğruluğunu koruduğunu veya aşırı akım güvenlik payı bulunduğunu göstermez. Sensörün üretici aşırı akım sınırı, analog ön uç doyumu ve termal davranışı ayrıca doğrulanmadan daha yüksek güçlü yük testine geçilmez.

Bu nedenle kayıt, “5 A sınıfı sensörle yaklaşık 7 A okuma gözlendi” şeklinde tutulur; sensörün nominal 5 A sınıfı değiştirilmez ve bu gözlem bir güvenli çalışma derecesi olarak yorumlanmaz.


Ham CSV bu commit kapsamında GitHub'a yüklenmedi; raporda kaynak dosya adı ve türetilmiş kararlı pencere değerleri saklandı.
