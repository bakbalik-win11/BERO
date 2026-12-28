# Modül 2 – Masaüstü Geliştirme Laboratuvarı – Tarihçe

Bu dosya modülün görevleri boyunca edinilen tecrübeyi ve gelişim sürecini kronolojik olarak kaydeder.

## Kayıt standardı

Her kayıt aşağıdaki bilgileri içermelidir:

- **Tarih:**
- **Görev kimliği:**
- **Çalışma / deneme:**
- **Gözlenen sonuç:**
- **Edinilen tecrübe:**
- **Teknik karar:**
- **İlgili kayıtlar:** YAML sürümü, LOG ve RAPOR yolları

Başarısız, sonuçsuz veya henüz doğrulanmamış çalışmalar da kaydedilir. Sonuçlar olduğundan başarılı veya doğrulanmış gösterilmez. **Tarihçe, test loglarının veya raporların kopyası değildir.** Log ve raporların ne gösterdiğini, bunlardan ne öğrenildiğini ve hangi teknik sonuca/karara ulaşıldığını özetler. Ham loglar ve ayrıntılı raporlar kendi sürüm klasörlerinde korunur; tarihçe ilgili kayıtlara referans verir.

---

## Kronolojik kayıtlar

### 2026-12-05 — MOD2-GRV003 — AKIM-KATSAYI-TEST-0.2 bağımsız akım ölçer kapanışı

- **Çalışma / deneme:** SCT013-030 + ADS1115 + ESP32D2 bağımsız akım kolu, sabit `K=27.0829 A/V` ile farklı yüklerde PZEM akımıyla karşılaştırıldı.
- **Gözlenen sonuç:** Kullanıcının sağladığı akım bandı özetinde 7 bantta toplam 500 eşleşmiş kayıt vardır. Bağıl hatalar sırasıyla -1,88%, +0,94%, -0,96%, +2,25%, -4,78%, +0,95%, -2,75% olarak kaydedildi. LED, vantilatör ve ısı tabancası HA grafiklerinde BERO/PZEM akım eğrileri genel olarak yakın izlendi.
- **PF gözlemi:** Aynı deney için 21:54–22:14 arası PZEM PF basamakları 0,73–1,00 aralığında değişti; düşük akım/boşta bölümünde yaklaşık 0,15 görüldü. PF, bağımsız akım kodunun hesabı değildir ve akım doğruluğu kanıtıyla karıştırılmadı.
- **Edinilen tecrübe:** Sabit katsayı, test edilen yük çeşitleri ve akım aralıklarında proje hedefini karşılayan akım takibi verdi. Tek bir banttaki daha yüksek sapma kullanıcı tarafından kabul edildi; katsayıyı yeniden ayarlamak yerine sabit tutma kararı alındı.
- **Teknik karar:** `Irms = SCT_HAM_RMS × 27.0829` kodu bulundu ve bu alt çalışma tamamlanarak kapatıldı. Kod PF, faz, gerilim veya aktif güç hesabı içermez. MOD2-GRV003 ana görevi 5 A/15 A SCT fiziksel testleri ve ZMCT103C araştırması için açık kalır.
- **Kanıt sınırı:** Akım bant tablosu ve yük/PF zaman çizelgesi kullanıcı tarafından sağlandı; ham CSV bu kapanışta sunulmadı. Bu nedenle rapor tablodaki özet değerleri kaynak beyanı olarak korur; ham CSV'den bağımsız yeniden hesaplama iddiası yoktur. Gerçek derleme/runtime logları önceki rapor bölümlerinde korunmuştur; ekran görüntüleri yeni grafik kanıtıdır.
- **İlgili kayıtlar:** `GOREVLER/MOD2-GRV003/KOD/AKIM-KATSAYI-TEST-0.2/esp32d2.yaml`; `GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md`; `GOREVLER/MOD2-GRV003/GOREV.md`.


### 2026-12-05 — MOD2-GRV003 — Deney 2: ZMCT103C ham sensör çıkışı

- **Çalışma / deneme:** ZMCT103C kartının harici beslemesiz durumda tarif edilen çıkış noktalarından DMM AC mV ve FNIRSI osiloskop ölçümleri kaydedildi.
- **Gözlenen sonuç:** DMM'de orta aralık oranları yaklaşık 97,88–98,35 mV/A; osiloskopta dört noktanın ortalama oranı yaklaşık 98,59 mV/A. 7,80 W ve 10,60 W LED noktaları yaklaşık 94,3 mV/A ile daha düşük çıktı.
- **Edinilen tecrübe:** Sensörün orta aralık ham çıkışı yaklaşık 98 mV/A ölçeğinde tutarlı bir ön davranış gösteriyor. Düşük akım bölgesi ayrı tekrar istiyor.
- **Teknik karar:** Bu veri ham sensör karakterizasyonu olarak saklanacak; ESP32/ADS1115 ham ADC ölçümü yapılmadan yazılım başarısı veya kalibrasyon sonucu ilan edilmeyecek.
- **İlgili kayıtlar:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-ZMCT103C-HAM-SENSOR-OKUMA-DENEY-2.md`; görev `GOREVLER/MOD2-GRV003/GOREV.md`.


### 2026-11-21 – MOD2-GRV001 – Masaüstü donanım düzeninin tanımlanması

- **Çalışma / deneme:** ESP32-D geliştirme kartı ve ESP32 shield üzerine kurulu masaüstü düzenin donanım kapsamı netleştirildi. SCT013 30A/1V akım sensörü ve ADS1115 ara ADC sinyal zincirine dahil edildi.
- **Gözlenen sonuç:** Kullanıcının paylaştığı fotoğrafta ESP32-D kartının shield üzerine takılı olduğu ve ADS1115 modülünün kablolarla düzeneğe bağlandığı görülüyor. SCT013 sensör fotoğrafta görünmüyor.
- **Edinilen tecrübe:** Fiziksel yerleşim fotoğrafla belgelenebilir; ancak fotoğraf tek başına ADS1115 pin eşleşmelerini, besleme değerlerini, analog giriş bağlantısını veya sistemin çalıştığını doğrulamaz.
- **Teknik karar:** Sinyal zinciri SCT013 30A/1V → ADS1115 → ESP32-D olarak kaydedildi. Gerçek pin eşleşmeleri ve elektriksel bağlantılar ayrı ayrı doğrulanmadan şema veya çalışan sistem olarak ilan edilmeyecek.
- **İlgili kayıtlar:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/IMALAT/IMALAT.md`; `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/GOREV.md`.


### 2026-11-21 – MOD2-GRV001 – Osiloskopla yüksüz biaslı SCT ölçümü

- **Çalışma / deneme:** Bias bağlı ve yük kapalı durumdayken osiloskop CH1 üzerinden altı ayrı Single yakalama alındı. Her yakalamanın Vrms değeri kaydedildi.
- **Gözlenen sonuç:** Vrms değerleri sırasıyla 1.60, 5.39, 5.01, 5.07, 1.05 ve 2.29 mV oldu. Altı ölçümün aritmetik ortalaması 3.4017 mV (yaklaşık 3.40 mV), aralık 1.05–5.39 mV olarak hesaplandı.
- **Edinilen tecrübe:** Yüksüz biaslı durumda altı Single yakalamasının Vrms değerleri belirgin saçılım gösterdi. 3.40 mV yalnızca bu altı yakalamanın ortalamasıdır; kalıcı gürültü tabanı veya sıfır düzeltme değeri olarak kabul edilmedi.
- **Teknik karar:** Aynı osiloskop ayarları ve bias bağlantısı korunarak yük kademelerinde de altışar Single ölçüm alınacak. PZEM akımı aynı yük koşulunda kaydedilecek. Akım hesabı, sıfır düzeltmesi veya katsayı kararı bu yüksüz veriyle tek başına verilmeyecek.
- **İlgili kayıtlar:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/TESTLER/OSILOSKOP-YUKSUZ-BIAS-2026-11-21.md`.


### 2026-11-21 – MOD2-GRV001 – Bias bağlı osiloskop yük kademeleri

- **Çalışma / deneme:** Bias bağlantısı korunarak 42 W, 57 W, 100 W ve 150 W yüklerinde altışar Single yakalama alındı. Yüksüz seri ayrı raporda tutuldu.
- **Gözlenen sonuç:** Vrms ortalamaları 42 W için 6.5417 mV, 57 W için 9.2983 mV, 100 W için 16.5700 mV ve 150 W için 22.8383 mV oldu. 100 W ve 150 W kademelerinin beş osiloskop parametresi de tek tek kaydedildi.
- **Edinilen tecrübe:** Vrms yükle düzenli artış gösterdi. 57 W serisinde 9.71 mV tekil okuma diğer beş değerden ayrıştı; ham veri korunmuştur. Nominal güç hesabı ile yapılan karşılaştırma yaklaşık bir ön kontroldür.
- **Teknik karar:** Osiloskop yük kademeleri tamamlandı. Bu sonuçlar ADS1115 başarısını kanıtlamaz ve PZEM ile doğrulanmış kalibrasyon değildir. Sıradaki deney aynı SCT/bias/yük koşullarında ADS1115 No. 1 A0-A1 ham diferansiyel gerilim okumasıdır; ilk aşamada RMS, akım katsayısı, sıfır düzeltmesi ve filtre uygulanmayacaktır.
- **İlgili kayıtlar:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/TESTLER/OSILOSKOP-YUK-KADEMELERI-BIAS-2026-11-21.md`; `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/GOREV.md`.


### 2026-11-21 – MOD2-GRV001 – ADS1115 biaslı/biassız ham okuma deneyi açıldı

- **Çalışma / deneme:** Aynı faz iletkenini aynı yönde ölçecek iki ayrı SCT013 30A/1V sensörüyle, tek ADS1115 No. 1 üzerinde biaslı ve biassız iki diferansiyel kolun ham okuma karşılaştırması için deney açıldı.
- **Gözlenen sonuç:** Henüz ölçüm yapılmadı. Bu kayıt yalnızca deney planının açıldığını gösterir.
- **Edinilen tecrübe:** Önceki konuşmada A2-A3 kolunun tek SCT ile biaslı bağlantı gibi yorumlanması yanlıştı. Depodaki görev tanımı ve güncel karar esas alınarak doğru deney düzeni netleştirildi: SCT No. 1 A0-A1 biaslı; SCT No. 2 A2-A3 biassız. Fark, yalnızca bir kolda SCT dönüş ucunun 1,65 V bias orta noktasına bağlanmasıdır.
- **Teknik karar:** Mevcut çalışan akım ölçüm kodu korunacak. İlk deneyde ham ADS1115 okumaları karşılaştırılacak; RMS/akım dönüşümü, katsayı, sıfır düzeltmesi ve filtre uygulanmayacak. A2/A3 mutlak giriş gerilimleri ve ADS1115 sınırları doğrulanmadan biassız kol bağlanmayacak.
- **İlgili kayıtlar:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/GOREV.md`; `PREBERO/DURUM.md`.


### 2026-11-21 – MOD2-GRV001 – ADS1115 iki kanal denemesi bağlantı sorunu nedeniyle geçersiz

- **Çalışma / deneme:** ADS1115 No.10 üzerinde A0-A1 ve A2-A3 kanallarını iki ayrı `ct_clamp` bileşeniyle okuyan deneme çalıştırıldı; kullanıcı bağlantı sorunu bildirdi.
- **Gözlenen sonuç:** A0-A1 yaklaşık 0.45–0.50 A civarında seyrederken A2-A3 yaklaşık 0.494 A'dan 1.357 A'ya yükseldi. 200 ms pencerede çoğunlukla kanal başına 25 örnek raporlandı.
- **Edinilen tecrübe:** Kayıt geçerli bias/biassız karşılaştırma veya kalibrasyon verisi değildir. Log kök nedeni tek başına açıklamaz.
- **Teknik karar:** Deney baştan kurulacak. Katsayı çıkarılmayacak. Çalışan tek kanallı V1.1 YAML korunacak. İki kanallı denemenin tam YAML kaynak dosyası logda bulunmadığından tahmin edilerek oluşturulmayacak.
- **Donanım kimliği:** Bu kurulum ADS1115 No.10 olarak kaydedilecek; görevdeki eski No.1 atıfları bu denemeye uygulanmayacak.
- **İlgili kayıt:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/DENEYLER/ADS1115-IKILI-OKUMA-BAGLANTI-HATALI-2026-11-21.md`.


### 2026-11-21 – MOD2-GRV001 – Bias katkısını teyit için üçüncü çapraz deney açıldı

- **Çalışma / deneme:** İlk iki bias kanal çaprazlamasının ardından, biaslı kolun ölçüm ortalamasındaki farkı tekrar takip edip etmediğini sınamak üzere üçüncü deney planlandı.
- **Gözlenen sonuç:** Henüz fiziksel ölçüm yapılmadı. İlk iki deneyde biaslı kol sırasıyla A2–A3 ve A0–A1 olduğunda yüksek ortalama da ilgili biaslı kolda görüldü.
- **Edinilen tecrübe:** İki çapraz gözlem biasın ölçüm sonucunu etkilediği hipotezini destekliyor; üçüncü tekrar aynı örüntünün tekrarlanabilirliğini değerlendirecek. Gürültü azalması henüz tutarlı biçimde gösterilmiş değil.
- **Teknik karar:** Üçüncü deneyde A0–A1 biassız, A2–A3 biaslı olacak. Bias beslemesi Modül 1'de kalacak; ESP32'den besleme ayrı deney olacak. Aynı SCT'ler, konum/yön, yük, ESP32D2, ADS1115 No.10, YAML ve K=27.59 korunacak.
- **İlgili kayıtlar:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/DENEYLER/BIAS-KANAL-TEKRAR-CAPRAZ-DENEY-2026-11-21.md`; önceki çapraz deney raporu `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/V1.1/RAPOR/V1.1-BIAS-KANAL-CAPRAZ-2026-11-21.md`.


### 2026-11-21 – MOD2-GRV001 – Bias kanal tekrar çapraz deneyi (3. tekrar)

- **Çalışma / deneme:** İlk iki bias kanal çaprazlamasının ardından üçüncü tekrarın HA geçmiş verisi `history (10).csv` analiz edildi.
- **Gözlenen sonuç:** 199 A0–A1 örneğinin ortalaması 0.459638 A; 199 A2–A3 örneğinin ortalaması 0.472490 A; 15 PZEM akım örneğinin ortalaması 0.469267 A oldu. ±2 saniye zaman eşleştirmesinde MAPE A0–A1 için %2.508, A2–A3 için %1.819 bulundu.
- **Edinilen tecrübe:** Deney planındaki A0–A1 biassız / A2–A3 biaslı eşlemesi doğruysa üçüncü tekrar da biaslı kolda daha yüksek ortalama ve daha düşük PZEM MAPE örüntüsünü göstermektedir. Üç deney birlikte biasın yaklaşık 0.47 A bölgesindeki ölçüm ortalamasına pozitif katkı yaptığı hipotezini güçlendirir. PZEM ground truth değildir.
- **Gürültü yorumu:** Üçüncü deneyde CV A0–A1 için %1.871, A2–A3 için %2.138 oldu. Biaslı kol daha değişkendir; biasın gürültüyü azalttığı sonucu çıkarılamaz.
- **Teknik karar:** K=27.59 korunmuştur; yeni kalibrasyon katsayısı hesaplanmamıştır. Daha geniş akım aralığı için test gereklidir. Üçüncü deneyde fiziksel kablo eşlemesi ayrıca teyit edilmelidir.
- **Kaynak sınırı:** Ham HA CSV arşivlendi; ayrı ESPHome logu bu veri paketinde sunulmadı.
- **İlgili kayıtlar:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/V1.1/LOG/V1.1-BIAS-KANAL-TEKRAR-HA-KAYNAK-2026-11-21.csv`; eşleştirme CSV'si `V1.1/LOG/V1.1-BIAS-KANAL-TEKRAR-PZEM-ESLESTIRME-2026-11-21.csv`; rapor `V1.1/RAPOR/V1.1-BIAS-KANAL-TEKRAR-2026-11-21.md`.


### 2026-11-21 – MOD2-GRV001 – Bias çapraz deney serisi nihai tespit

- **Çalışma / deneme:** Aynı iki SCT013 sensörü ve ADS1115 No.10 üzerinde bias A0–A1 ve A2–A3 kanalları arasında çaprazlanarak üç tekrar değerlendirildi.
- **Gözlenen sonuç:** Üç deneyin tamamında biaslı kanalın ortalaması daha yüksek, PZEM karşılaştırmasına göre MAPE değeri daha düşüktür. Biaslı/biassiz MAPE sırasıyla deney 1: %1.016/%3.262; deney 2: %1.275/%3.168; deney 3: %1.819/%2.508.
- **Edinilen tecrübe:** İlk iki çaprazlamada bias kanalı değiştiğinde yüksek ortalamanın biaslı kanalı takip etmesi, kanal etkisi ile bias etkisini ayırmaya yardımcı oldu. Üçüncü deneyde A0–A1 biassız / A2–A3 biaslı bağlantısı kullanıcı tarafından teyit edildi.
- **Teknik karar:** Yaklaşık 0.47 A çalışma noktasında biasın ölçüm sonucuna pozitif katkısı kabul edildi. PZEM ground truth değildir; mutlak doğruluk iddiası yoktur. Gürültü azalması gösterilmemiştir. K=27.59 korunmuştur.
- **Kapanış:** 100 W bias kanal çapraz deney serisi üç tekrar sonunda tamamlandı ve kapatıldı. ESP32'den bias besleme ve diğer akım bölgeleri ayrı araştırma konularıdır.
- **İlgili kayıtlar:** Üçüncü deney raporu PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/V1.1/RAPOR/V1.1-BIAS-KANAL-TEKRAR-2026-11-21.md; çapraz deney kaydı PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/DENEYLER/BIAS-KANAL-TEKRAR-CAPRAZ-DENEY-2026-11-21.md.


### 2026-11-21 – Biaslı kanal boşta spike gözlemi

- **Kaynak:** Home Assistant zaman grafiği ekran görüntüsü; 21:51–21:59.
- **Yük altında:** Yaklaşık 0.46–0.48 A ve yükün yeniden geldiği yaklaşık 0.19 A bölümünde iki ADS1115 kanalı PZEM'e yakın görünmektedir.
- **Yüksüz durumda:** PZEM sıfıra inerken A0–A1 biassız kanal sıfıra yakın ve daha sakin; A2–A3 biaslı kanalda pozitif spike'lar görülür.
- **Tecrübe:** Biasın yük altındaki olumlu ölçüm katkısı, boşta spike davranışından ayrı değerlendirilmelidir.
- **Sınır:** Görsel nitel kanıttır; ham CSV ile spike sayısı/genliği henüz hesaplanmamıştır.
- **Takip:** Uzun süreli boşta kayıtta spike sıklığı ve genliği iki kanalda karşılaştırılacaktır.

### 2026-11-21 – Kettle 1 / Kettle 2 ve bias kullanım kararı

Kettle 1 sıcaklık koruma modu ve Kettle 2 kaynatma modu ayrı sabit çalışma koşulları olarak değerlendirildi. Kullanıcı daha fazla kettle testine gerek olmadığına ve biasın gerekli olduğuna karar verdi. Biaslı kanalın PZEM'e yakınlığı lehine gözlemler korunurken boşta spike ve 15 W tekil spike bulguları da kararın sınırları olarak kaydedildi. Biasın gürültüyü azalttığı iddia edilmez. K=27.59, çalışan YAML ve 0.020 A eşiğinin uygulanmaması kararı korunur.

### 2026-11-21 – ESP32 kaynaklı bias ve ortak GND deneyi açıldı

Bias ESP32 3.3 V hattından sağlanacak; ESP32 GND, ADS1115 GND ve bias devresi GND ortaklanacak. Önceki Modül 1 bias deneylerinde bu ortak GND koşulu kullanılmamıştı. Bu nedenle yeni deneyde bias kaynağı ve ortak toprak referansı farkı birlikte not edilecek. Direnç değerleri, fiziksel bağlantı ve bias DC seviyesi henüz teyit edilmedi. K=27.59 ve çalışan YAML korunacak. Deney henüz ölçüm aşamasına geçmedi. Ayrıntı: `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/DENEYLER/ESP32-KAYNAKLI-BIAS-ORTAK-GND-2026-11-21.md`.

### 2026-11-22 – İki aşamalı katsayı çarpımı önerisi değerlendirildi ve kapatıldı

- **Çalışma / deneme:** Mevcut kalibrasyon katsayısını iki sabit katsayıya ayırıp çarpmanın bias yerine geçip geçemeyeceği matematiksel olarak değerlendirildi.
- **Gözlenen sonuç:** RMS(ADC) × K1 × K2, K1 × K2 = K ise RMS(ADC) × K ile aynıdır. Katsayının iki parçaya ayrılması tek başına yeni ölçüm bilgisi veya düzeltme sağlamaz.
- **Edinilen tecrübe:** Bias analog sinyalin ADC giriş referansını/çalışma noktasını etkiler; sabit katsayı çarpımı yalnızca sonucu ölçekler. İki katsayı ancak ayrı fiziksel veya kalibrasyon anlamları ve bağımsız belirleme yöntemleri varsa anlamlıdır.
- **Teknik karar:** Öneri, biasın yerine geçen yöntem olarak kabul edilmedi ve bu haliyle kapatıldı. K=27.59, YAML, firmware ve bias bağlantısı değiştirilmedi.
- **Kanıt sınırı:** Fiziksel test yapılmadı; yeni ölçüm, ham log veya kalibrasyon sonucu yoktur. Bu kayıt matematiksel yöntem değerlendirmesidir.
- **İlgili kayıt:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/DENEYLER/KATSAYI-IKI-ASAMALI-CARPIM-DEGERLENDIRMESI-2026-11-22.md`.


### 2026-11-22 – İki bölgeli kalibrasyon ve bias kullanmama kararı

- **Çalışma / karar:** Kullanıcı, 1,5 A altı ve üstü için ayrı kalibrasyon katsayıları çalışılmasını; bias devresinin getirdiği zahmet nedeniyle yeni tasarımda bias tercih edilmemesini kararlaştırdı.
- **Gözlenen sonuç:** Bu aşamada yeni ölçüm yapılmadı. İki katsayının değeri henüz bilinmiyor.
- **Edinilen tecrübe:** Önceki bias deneylerinde bazı çalışma noktalarında ölçüm ortalamasına katkı gözlense de boşta spike ve değişkenlik sorunları da kaydedilmişti. Kullanıcı, bu katkıyı ek devre karmaşıklığına değer bulmadı.
- **Teknik karar:** Sade analog bağlantı ve iki bölgeli kalibrasyon yaklaşımı izlenecek. K=27.59, çalışan YAML ve firmware şimdilik korunacak. Yeni katsayılar yalnızca ölçümle belirlenecek.
- **Açık noktalar:** Tam 1,5 A sınırının hangi bölgeye dahil olacağı, bölge seçiminin nasıl yapılacağı ve geçişte çıktı sürekliliği testle/yazılım tasarımıyla belirlenecek.
- **Kanıt sınırı:** Bu bir tasarım kararıdır; biasın fiziksel olarak söküldüğü veya iki bölgeli kalibrasyonun doğrulandığı anlamına gelmez.
- **İlgili kayıt:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/DENEYLER/IKI-BOLGELI-KALIBRASYON-VE-BIAS-KARARI-2026-11-22.md`.


### 2026-11-22 – MOD2-GRV001 – Birleşik 42/57/100/150 W kararlı kademe analizi

- **Çalışma / deneme:** Kullanıcının sağladığı `150-42-57-100.csv` dosyasında PZEM akımının sıfır olmadığı ve açılış/kapanış geçişleri dışında kalan dört kararlı pencere yeniden hesaplandı.
- **Gözlenen sonuç:** A0–A1 için K değerleri 42 W'da 33.58, 57 W'da 33.30, 100 W'da 30.65 ve 150 W'da 30.00 bulundu. 42/57 W ile 100/150 W grupları arasında belirgin katsayı ayrışması var.
- **Ek gözlem:** 100 W penceresi homojen değil. İlk yaklaşık 230 saniyede A0–A1 ortalaması 0.430886 A (K≈30.13), sonraki bölümde 0.418343 A (K≈30.97); PZEM iki bölümde de yaklaşık 0.470 A. Tüm pencerenin K=30.65 değeri iki alt seviyeyi birleştiriyor.
- **Edinilen tecrübe:** Kararlı PZEM akımı, A0–A1 ölçümünün pencere boyunca sabit kaldığını garanti etmiyor. 100 W içindeki seviye değişimi ayrıca açıklanmadan tek katsayı yorumuna dahil edilmemeli.
- **Teknik karar:** Katsayılar ön sonuç olarak tutuldu. Bias ve YAML sürümü birleşik CSV'den kesin doğrulanamadığı için seri biassız/aynı konfigürasyonla doğrulanmış ilan edilmedi. K=27.59 ve mevcut YAML değişmedi; tek ortak düşük bölge katsayısı seçilmedi.
- **İlgili kayıt:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/DENEYLER/150-42-57-100-BIRLESIK-KADEME-ANALIZI-2026-11-22.md`; katsayı geçmişi `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/RAPORLAR/KATSAYI-RAPORU-ADS1115-NO10-SCT013.md`.


## 2026-11-22 – İleride PF etkisi araştırması: trimpotlu faz kaydırma düzeneği

Kullanıcı, mevcut akım kalibrasyonu ve negatif eğimli K fonksiyonu çalışmasından ayrı olarak, elindeki trimpotlu düzeneği ileride PF etkisini incelemek için kullanma fikrini kaydetti. Mevcut kalibrasyonun başarı ölçütü PZEM karşılaştırmasına göre ±%4 hata zarfıdır; PF düzeltmesi şimdilik fonksiyona eklenmeyecek. Ampul/birleşik ampul ve vantilatör doğrulamaları mevcut çalışma kapsamında kalacak; PF araştırması ayrı deney serisi olacaktır.

Trimpotun gerçek devre topolojisi, oluşturduğu faz kayması ve PF ayar aralığı henüz doğrulanmadı. Gelecekte şema/bağlantı incelenmeli, osiloskopla faz ilişkisi ve dalga şekli gözlenmeli; PZEM gerilim, akım, aktif güç ve PF değerleri SCT/ADS1115 ile birlikte kaydedilmelidir. Faz kaydırma devresi gerçek motorlu yük PF davranışıyla otomatik olarak eşdeğer sayılmayacaktır. Fiziksel deney yapılmadı; sonuç veya PF katsayısı üretilmedi.

Ayrıntılı plan: `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/DENEYLER/ILERIDE-PF-ETKISI-TRIMPOT-DENEY-PLANI.md`.

 
## 2026-11-22 – İki bölgeli/parçalı kalibrasyon yaklaşımı kapatıldı; V1.6 tek fonksiyon referans alındı

Önceki tasarım planında 1,5 A altı ve üstü için ayrı katsayılar ve arada bölge geçişi öngörülmüştü. Bu yaklaşım, V1.6 tam aralık testleri sonrasında **uygulama adayı olmaktan çıkarıldı ve kapatıldı**.

Yerine, aynı ölçüm zincirinde 0,065–17,52 A aralığındaki karma yük verileriyle geliştirilen tek fonksiyon kabul edildi:

`K(x) = 26.89 + 5.39 × exp(-x / 0.882)`

V1.6 YAML bu fonksiyonu parçalı bölge seçimi olmadan uygular; 30 mA ve altını Home Assistant'ta 0.000 A yayımlar. V1.6 doğrulama raporu, seçilmiş kademe sonuçları, 23 kademelik genel grafik ve 1:1 karşılaştırma grafiği için esas kayıttır:
`PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/V1.6/RAPOR/V1.6-TAM-ARALIK-TEK-FONKSIYON-DOGRULAMA-2026-11-22.md`.

**Kapanış kararı ve sınırlar**
- İki bölgeli katsayı yöntemi, V1.6 tek fonksiyon modeliyle ikame edildiği için kapatıldı; eski plan ve deney kayıtları silinmedi.
- 1,5 A bölge sınırı ve parçalı geçiş mantığı artık aktif tasarım gereksinimi değildir.
- V1.6, ADS1115 No.10 + SCT013 30A/1V + ESP32D2 + A0–A1 ölçüm zinciri için referans kalibrasyon modeli olarak korunur.
- Yaklaşık 15 W noktası SCT013'ün pratik alt ölçüm sınırına yakın kabul edilir; bu nokta için eğri yeniden şekillendirilmeyecektir.
- Yaklaşık 60 W noktasındaki -%4,89 sapmanın nedeni kanıtlanmış değildir; yük/çalışma koşulu kontrol edilerek ayrıca tekrar edilebilir. Bu istisna formülün yeniden açılması için tek başına gerekçe değildir.
- PF=0,76 olan 20,4 W noktası ayrı PF araştırma konusudur; V1.6'ya PF düzeltmesi eklenmez.
- PZEM karşılaştırma referansıdır, ground truth değildir.
- Bu kapanış MOD2-GRV001 görevinin tamamlandığı anlamına gelmez. Modülün diğer donanım, bağlantı, güvenilirlik ve gerçek yük gözlemleri ayrı iş olarak sürebilir.


## 2026-11-22 – Copilot incelemesi sonrası depo tutarlılığı düzeltmeleri

- Copilot incelemesinde işaret edilen tarih/güncel durum çelişkileri kaynak dosyalar üzerinden yeniden kontrol edildi.
- `DURUM.md` başındaki yetkili durum V1.6 tek fonksiyon kalibrasyon referansına hizalandı; eski iki bölgeli plan artık güncel sıradaki iş olarak görünmüyor.
- `GOREV.md` güncel çalışma kapsamını ve yetkili sürüm klasörlerini belirtiyor. Görev kökündeki `RAPOR/`, `RAPORLAR/` ve `KOD/` klasörleri tarihsel/ortak kayıt olarak ayrıştırıldı.
- Katsayı geçmişi raporunun başına iki bölgeli planın V1.6 ile kapandığı uyarısı eklendi; eski katsayılar tarihsel kayıt olarak bırakıldı.
- V1.6 raporunda 23 (ana kademeli zaman serisi), 21 (ideal K noktaları) ve 22 (1:1 karşılaştırma grafiği lejantı) sayımları ayrı analiz görünümleri olarak tanımlandı. Ham CSV yeniden eşleştirilmediği için bu sayımlar arasında birebir eşleme doğrulanmış değildir.
- Ham CSV ve PNG'lerin GitHub'a fiziksel dosya olarak eklenmesi hâlâ açık arşiv işidir; rapor bunların depoda olduğunu iddia etmez.


### 2026-11-22 – MOD2-GRV001 masaüstü prototip görevi kapatıldı

- **Çalışma / deneme:** ESP32D2 + ADS1115 No.10 + SCT013 30A/1V masaüstü prototipinde geniş akım aralığında farklı ev yükleri ve yük kombinasyonları denendi; V1.6 tek fonksiyon kalibrasyon modeli referans olarak kabul edildi.
- **Gözlenen sonuç:** Masaüstü prototip, akım ölçüm zincirinin geliştirilmesi ve gerçek cihaz modüllerine aktarılması için belirlenen amacını yerine getirdi.
- **Edinilen tecrübe:** Yükleri masaüstünde kontrollü ve kombinasyonlu biçimde denemek, gerçek cihazlarda izleme mantığına geçmeden önce ölçüm zinciri ve kalibrasyon yaklaşımını hazırladı.
- **Teknik karar:** MOD2-GRV001 kapatıldı. 60 W tekrar testi, yeni yük kombinasyonu ve uzun süreli masaüstü gerçek kullanım gözlemi iptal edildi.
- **Sonraki aşama:** Gerçek kullanım denemeleri Modül 3 çamaşır makinesi ve Modül 4 bulaşık makinesi görevlerinde yapılacak. Bunlar Modül 2'nin açık işleri değildir.
- **İlgili kayıtlar:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/GOREV.md`; V1.6 YAML ve doğrulama raporu kendi sürüm klasöründedir.


### 2026-11-22 – Modül 2'nin ileri araştırma rolü: dalga biçimi ve PF etkisi

- **Çalışma / karar:** Kullanıcı, Modül 2'nin akım ölçümünden sonra dalga biçimini anlamaya ve PF etkisini araştırmaya odaklanmasını netleştirdi.
- **Araştırma yönü:** SCT013 akım dalga biçimi ve ZMPT101B gerilim dalga biçimi üzerinden dalga istatistikleri çıkarılması; farklı PF koşullarında akım ölçüm sapmasının incelenmesi.
- **Modül 3/4 ile ilişki:** Çamaşır ve bulaşık makinesi tasarım/saha deneyleri, farklı çalışma evreleri ve PF koşullarına ilişkin veriler sağlayarak Modül 2 araştırmasına katkıda bulunabilir.
- **Teknik sınır:** PF etkisi henüz kanıtlanmış değildir. ZMPT101B tek başına PF ölçmez; gerilim ve akım dalga biçimlerinin uygun zaman eşlemeli örneklenmesi gerekir. V1.6 kalibrasyonuna doğrulama olmadan PF düzeltmesi eklenmeyecektir.
- **Görev sınırı:** MOD2-GRV001 kapalı kalır. PF/dalga biçimi çalışması ayrı araştırma görevi olarak açılacaktır; mevcut kapanış ve referans YAML değiştirilmeyecektir.


## 2026-11-24 – MOD2-GRV002 açıldı: BERO'ya özel bağımsız PF ve akım ölçümü

- **Çalışma / karar:** Kullanıcı, PF araştırmasının hedefini pratik BERO ölçüm sistemi olarak netleştirdi. Her hatta PZEM kullanmadan, SCT013 tabanlı hızlı tepki veren, akım değerinde PZEM referansına yaklaşan ve kendi PF'sini hesaplayan bir yapı hedefleniyor.
- **Yöntem:** İlk adımda PZEM'in akım ve PF yayınları eğitim/karşılaştırma referansı olacak. EXP akımıyla aynı zaman pencerelerinde karşılaştırılacak; hata ve oran grafiklerinden EXP formülünün geliştirilmesindeki gibi basit fonksiyon aranacak. PF düştükçe akımı küçültme hipotezi henüz doğrulanmadı.
- **İkinci aşama:** ZMPT101B gerilim ve SCT013 akım dalgaları ortak zaman tabanında örneklenerek BERO'nun kendi gerçek PF hesabı geliştirilecek. PZEM normal çalışma sırasında zorunlu sensör olmayacak.
- **Korunan karar:** MOD2-GRV001 V1.6 ve EXP/K(x) modeli değiştirilmez. Yeni düzeltme ayrı görev/model olarak geliştirilir. PZEM referanstır, mutlak ground truth değildir.
- **İlk iş:** Mevcut çamaşır makinesi ve düşük PF kayıtlarını grafiklemek. Sonraki adımlar zaman hizalı yeni kayıt, grafiklerden fonksiyon adayı, bağımsız doğrulama, ZMPT101B analog/zamanlama testleri ve BERO PF hesabıdır.
- **Durum:** Görev ve deney planı açıldı; yeni fiziksel deney yapılmadı, yeni fonksiyon bulunmadı, firmware doğrulanmadı.
- **Görev kaydı:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md`.


### 2026-11-27 — MOD2-GRV002 pratik PF yöntemi seçildi

- **Kullanıcı kararı:** İlk yöntem, ZMPT101B hazır kartını tanıyıp güvenli ön testlerden sonra trimpotla gerilim okumasını PZEM'e yaklaştırmaktır; ardından SCT013 ile faz/PF ilişkisi pratik şekilde ölçülecektir.
- **Deney yaklaşımı:** Sabit ampul yükü, kullanıcının sağladığı dimmerin farklı ayarlarında denenir. Her ayardaki PZEM V/I/P/PF değeri BERO ham ve hesaplanan değerleriyle aynı kararlı pencerede karşılaştırılır.
- **Model kararı:** Gerilim genlik ayarı, PHASE_CORRECTION ve PF'ye bağlı akım düzeltmesi ayrı tutulur. V1.6 korunur; yeni PF etkili model MOD2-GRV002 altında çıkarılır.
- **Araştırma notlarının rolü:** Diğer yapay zekâların sentezi, genel metodoloji ve dış kaynak notları içeriği korunarak isteğe bağlı başvuruya ayrılır; güncel uygulamayı zorunlu kılmaz.
- **Güvenlik/kanıt sınırı:** Kart ve korumalı test düzeni gözden geçirilmeden şebeke bağlantısı yapılmaz. Bu kayıt plan kararını gösterir; henüz fiziksel test veya katsayı yoktur.
- **Ayrıntılı plan:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md`.


### 2026-11-28 – MOD2-GRV002 – SCT013-030 çıkışını FNIRSI 2D15P DMM ile doğrudan gözlemleme deneyi planlandı

- **Çalışma / karar:** Kullanıcı, sensörleri ADC/ESP32/ADS1115/MCP3208 katmanlarından bağımsız tanımak için sensörün kendi elektriksel çıkışını doğrudan ölçme yaklaşımını seçti. İlk kısa deney, FNIRSI 2D15P'nin DMM moduyla SCT013-030'un düşük AC mV çıkışını okumaktır.
- **Hedef:** SCT013-030 (30 A / 1 V) nominal oranında 0,05 A RMS primer akımına karşılık gelen yaklaşık 1,67 mV RMS AC çıkışın DMM'de yüksüz tabandan ayırt edilip edilemediğini ve tekrarlandığında kararlı olup olmadığını görmek.
- **Teknik hesap:** 1 V / 30 A = 33,333 mV/A; 0,05 A × 33,333 mV/A ≈ 1,667 mV RMS.
- **Ölçü aleti bilgisi:** FNIRSI üretici ürün sayfasında DMM için 19.999 count ve en düşük 1,9999 V ACV kademesi belirtilir; teorik ekran basamağı 0,1 mV'dir. Düşük AC mV bölgesinde doğruluk/minimum güvenilir giriş seviyesi açık teknik tabloda belirtilmediğinden, ekranda değer görünmesi doğruluk kanıtı sayılmayacaktır.
- **Edinilen yaklaşım:** İlk karakterizasyon doğrudan sensör çıkışında yapılır. Bu ilk deneyde ADC, ESP, bias, harici burden ve yükselteç eklenmez. Sonraki aşamada ADC zincirinin sensörü ne kadar iyi okuduğu ayrıca kıyaslanır.
- **Kanıt durumu:** Fiziksel deney henüz yapılmadı. Ölçüm, log, ekran görüntüsü veya başarılı/başarısız sonuç yoktur. 0,05 A akım bağımsız ve güvenilir biçimde doğrulanamazsa deney yaklaşık yük gözlemi olarak etiketlenecektir.
- **Teknik karar:** Deney, MOD2-GRV002'de ZMPT101B/PF adımlarından önce yapılacak ilk kısa kontrol olarak sıralandı. Bu karar MOD2-GRV001 V1.6 modelini veya YAML'ini değiştirmez.
- **İlgili kayıt:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/FNIRSI-2D15P-DMM-SCT013-030-005A-2026-11-28.md`; görev `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md`.
- **Üretici teknik sayfası:** https://www.fnirsi.com/products/2d15p


### 2026-11-28 – MOD2-GRV002 – Mevcut jeneratörlerle analog ölçü aleti ön testi planlandı

- **Çalışma / karar:** Kullanıcının mevcut FNIRSI SG-002 ve FNIRSI 2D15P cihazları bulunduğu teyit edildi. Küçük FYE050/AD9833/XR2206 jeneratörü satın almadan önce mevcut kaynaklarla deney yapma kararı alındı.
- **Kaynak ayrımı:** SG-002 DC gerilim ve DC akım simülatörüdür; kılavuzdaki “50HZ” ibaresi ekran gösterim seçeneği olup AC sinüs çıkışı değildir. 2D15P DDS 0,1–3,0 Vpp aralığında AC dalga şekli üretebilir; minimum 0,1 Vpp seviyesi 20 kΩ seri / 1 kΩ şönt bölücüyle yaklaşık 1,68 mV RMS'e indirilebilir.
- **Deney amacı:** UT61E+ gibi bağımsız DMM'nin düşük AC mV seviyesindeki görünürlük, tepki ve yaklaşık seviye doğrusallığını incelemek. 1,68 mV noktası doğruluk garantisi dışında olduğundan yalnızca görünürlük/kararlılık noktasıdır; 3,37 mV ve üzeri noktalar UT61E+ 220 mV AC kademesinin üretici doğruluk başlangıcının üzerindedir.
- **Sınırlar:** 2D15P'nin DDS ve DMM modlarının eşzamanlı çalıştığı doğrulanmamıştır. Aynı cihazın kaynağıyla kendi DMM girişinin eşzamanlı ölçüm yapabildiği varsayılmaz. 2D15P DDS + bölücü kalibrasyon standardı değildir ve SCT'nin manyetik/primer akım davranışını simüle etmez.
- **Alternatifler:** FYE050 yüksek minimum çıkış nedeniyle yine zayıflatıcı ister; AD9833 ESP32/SPI otomasyonu için değerlidir ancak modül çıkış genliği devreye bağlıdır; XR2206 kitlerinin özellikleri kart revizyonuna göre değişir. Bunlardan hiçbiri şimdilik satın alınmayacaktır.
- **İlgili kayıtlar:** [2D15P DMM/SCT/DDS deney planı](GOREVLER/MOD2-GRV002/DENEYLER/FNIRSI-2D15P-DMM-SCT013-030-005A-2026-11-28.md); [SG-002 DC deney planı](GOREVLER/MOD2-GRV002/DENEYLER/FNIRSI-SG002-DC-ANALOG-SIMULATOR-TESTI-2026-11-28.md); görev kaydı `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md`.
- **Kanıt durumu:** Yalnızca deney planı ve teknik ayrım kaydedildi; fiziksel test, log veya doğrulanmış ölçüm sonucu yoktur.


### 2026-11-28 – BERO ölçüm altyapısı hedefleri sabitlendi — Ölçüm Stratejisi V1.0

- **Çalışma / karar:** Kullanıcı, BERO'da ölçüm kaynaklı gecikmeleri önlemek için tezgâh cihazlarının görevlerinin ve sensör doğrulama sırasının sabitlenmesini istedi.
- **Ana yaklaşım:** Önce sensörün ham elektriksel çıkışı bağımsız ölçülür; sonra dalga biçimi 2D15P ile incelenir; ardından analog ön uç/ADC ham kodu ve en son yazılım/kalibrasyon doğrulanır. ADC sayısı sensörün ham çıkışı yerine kullanılmaz.
- **Cihaz görevleri:** SANEC lojik analizör dijital protokol/zamanlama; FNIRSI 2D15P analog dalga biçimi ve DDS; FNIRSI SG-002 DC gerilim/akım simülasyonu; UT200B+ yardımcı pens akımı; UT33D+ günlük süreklilik/temel kontroller; planlanan UT61E+ bağımsız analog sensör DMM'si.
- **Satın alma kararı:** Yalnızca UNI-T UT61E+ planlanan yeni ölçüm cihazıdır. AD9833/AD9850 DDS modülleri, FYE050 veya XR2206 yeni satın alma gereksinimi olarak açılmayacaktır; mevcut cihazlarla karşılanamayan somut deney ihtiyacı gösterilirse tekrar değerlendirilir.
- **Kaynak sınırı:** FNIRSI SG-002 DC V/DC mA simülatörüdür; AC sinüs jeneratörü olarak kullanılmaz. FNIRSI 2D15P DDS, zayıflatıcıyla düşük mV yardımcı test seviyesi oluşturabilir; kaynak kalibrasyon standardı değildir. DDS ve DMM işlevlerinin aynı anda çalıştığı varsayılmaz.
- **Kanıt/sonuç durumu:** Ölçüm altyapısı stratejisi ve test sırası dokümante edildi. Bu karar cihazların kalibrasyonunu veya deneylerin fiziksel olarak tamamlandığını göstermez.
- **İlgili kayıt:** `PREBERO/OLCUM-ALTYAPISI/OLCUM-STRATEJISI-V1.0.md`; güncel durum `PREBERO/DURUM.md`; planlanan cihaz envanteri `ENVANTER/README.md`.


### 2026-11-28 – MOD2-GRV002 – SCT akım genlik hatası ile PF hesabının ayrılması

- **Çalışma / karar:** Kullanıcı, PF≈1 koşulunda SCT013 akım kalibrasyonunun daha önce başarıldığını teyit etti. Bu kalibrasyon ve MOD2-GRV001 V1.6 korunacak; PF<1 deneyi için SCT amper katsayısı baştan ayarlanmayacak.
- **Gerilim/PF ayar ayrımı:** ZMPT101B trimpotu yalnızca BERO gerilim RMS ölçeğini PZEM gerilimine yaklaştırır. PF≈0,50 gibi deney noktası dimmerle oluşturulur; dimmer konumu ve PZEM PF değeri kaydedilerek sabitlenir. Trimpot PF ayar elemanı değildir.
- **Matematiksel sonuç:** PF yalnızca (V_{RMS}) ve (I_{RMS}) üzerinden bulunamaz. Zaman eşlemeli örneklerden (P=\operatorname{mean}(v[n]i[n])) ve (PF=P/(V_{RMS}I_{RMS})) hesaplanmalıdır. SCT akım örnekleri gerçek dalganın yalnızca sabit doğrusal bir kazançla çarpılmış hali ise akımdaki genlik katsayısı hem P hem (I_{RMS}) içinde bulunduğundan PF oranında sadeleşir. Bu nedenle amper ölçeği henüz PZEM'le eşleşmese bile, dalga biçimi ve zaman ilişkisi korunuyorsa PF hesaplanabilir.
- **Sınırlar:** Faz/frekans cevabı hatası, dalga biçimi bozulması, doyum/kırpılma, doğrusal olmayanlık, ofset/gürültü ve ADC kanalları arasındaki örnek zaman farkı PF sonucunu bozabilir. Sadece RMS gerilim ve RMS akım okumak PF için yeterli değildir.
- **Deney sırası:** Önce ZMPT gerilim RMS ölçeğini PZEM'e yaklaştır; dimmerle sabit PF noktası oluştur; daha önce elde edilen SCT PF≈1 akım kalibrasyonuna dokunmadan iki kanaldan aynı pencereye ait örnek al; BERO PF ve akımını PZEM ile karşılaştır; tekrarlanabilir veri oluşursa ayrı PF'ye bağlı akım düzeltme fonksiyonu araştır.
- **Koruma:** MOD2-GRV001 V1.6 değiştirilmez. ZMPT gerilim ayarı, SCT akım ölçeği, PF hesabı ve PF'ye bağlı akım düzeltmesi ayrı kavramlar olarak tutulur.
- **Kanıt durumu:** Matematiksel gerekçe ve deney kararı kaydedildi; fiziksel ZMPT/PF deneyi, zaman eşlemeli ADC doğrulaması veya yeni fonksiyon henüz yoktur.
- **Ayrıntılı kayıt:** [MOD2-GRV002 görev kaydı, §16](GOREVLER/MOD2-GRV002/GOREV.md).


### 2026-11-28 – MOD2-GRV002 – PF için çok değişkenli deney ve zaman penceresi tasarımı

- **Kullanıcı önerisi:** Aynı PF değerinin dimmerli akkor, düşük akım LED ve motor gibi farklı fiziksel yüklerde farklı akım dalga biçimleriyle oluşabileceği; bu nedenle düzeltmenin yalnız PF sütununa göre kurulamayacağı belirtildi.
- **Deney değişkenleri:** PF, I_RMS, mümkünse I_peak/crest factor, yük etiketi/türü, dimmer konumu, dalga biçimi gözlemi ve ADC örnekleme kimliği ayrı alanlar olarak kaydedilecek.
- **Tarihsel kanıt – dimmerli 100 W akkor:** 2026-11-21 kaydında PF 1,00'dan 0,61'e inerken SCT/PZEM oranı 0,921'den 1,507'ye çıktı. Aynı pencerelerde PZEM akımı da 0,463 A'dan 0,338 A'ya değişti; ham dalga/harmonik verisi bulunmadığından PF tek başına neden sayılamaz. Kaynak: PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/RAPOR/DIMMER-100W-PF-ETKISI-2026-11-21.md.
- **Tarihsel kanıt – 8,5 W LED:** İki çevrimde PF 0,66–0,67, PZEM akımı 0,052–0,053 A ve SCT akımı 0,095–0,096 A görüldü. Bu nokta düşük akım, LED yükü ve düşük PF'yi birlikte içerir; nüve nonlineerliği tek başına kanıtlanmamıştır. Kaynak: PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/DENEYLER/8_5W-LED-DUSUK-PF-TEKRAR-2026-11-21.md.
- **Katsayı ayrımı:** K=27.59 eski V1.1 zincirinin baz katsayısıdır; güncel V1.6 modelinin yerine geçen veya tek başına “alt bant katsayısı” olan bir değer gibi kullanılmayacaktır. V1.6 K(x)=26.89+5.39e^(-x/0.882) modeli korunur.
- **PZEM zamanlaması:** PZEM-REF-WROOM-01 değerleri 5 saniyede bir yayımlar. Her yük/dimmer değişiminden sonra geçiş verisi dışlanacak; ardışık PZEM yayınlarında kararlılık görülünce ortak zaman sınırları olan kararlı pencere açılacaktır. Seyrek PZEM örnekleri interpolasyonla yapay biçimde çoğaltılmayacak.
- **ADS1115 sınırı:** Mevcut YAML'de ADS1115 860 SPS, ct_clamp 200 ms RMS penceresi ve 1 s yayın vardır; bu Home Assistant akım varlığı ham gerilim-akım örnek dizisi değildir. ADS1115 MUX kanalları eşzamanlı değildir. İki kanalın 860 SPS toplam hızda dönüşümlü okunması halinde kanal başına teorik üst sınır yaklaşık 430 SPS (50 Hz'de 8,6 örnek/periyot) olur; gerçek hız ve Δt ölçülmelidir. Enterpolasyon zaman farkını azaltabilir, fakat kayıp harmonikleri/aliasing'i geri getiremez.
- **Model kapsamı:** Ampirik düzeltme yalnız test edilen PF, akım, dalga biçimi ve yük aralığında adaydır. Yeni yük tipi veya motor/çamaşır makinesi geçişi ayrı doğrulama gerektirir.
- **Kanıt durumu:** Bu kayıt deney tasarımı ve tarihsel verinin yorumudur; yeni fiziksel ölçüm, harmonik analizi, ham ADS örnek kaydı veya doğrulanmış yeni fonksiyon değildir.
- **Ayrıntılı kayıt:** MOD2-GRV002 görev kaydı, Bölüm 17.


### 2026-11-28 – MOD2-GRV002 – Deney logunda settling/steady ve örnekleme penceresi ayrımı

- **Kullanıcı önerisi:** Yük/dimmer geçişlerinde PZEM'in 5 saniyelik yayın ritmi dikkate alınarak `settling` ve `steady` etiketleri kullanılması; örnek sayısı ve Δt yanında gerçek ölçüm penceresi süresi veya ESPHome 200 ms pencere bilgisinin tutulması önerildi.
- **Teknik doğrulama:** ESPHome ct_clamp belgeleri `sample_duration` değerini her ölçümde örnekleme süresi, `update_interval` değerini sensörün ölçüm kontrol/yeni örnekleme aralığı olarak tanımlar. Kaynak kodunda update çağrısı örnekleme fazını başlatır; sample_duration zaman aşımında faz sona erer, örnek sayısı üzerinden RMS hesaplanıp yayımlanır. Dolayısıyla 200 ms + 1 s ayarı, saniyede beş adet 200 ms pencerenin birleştirilmesi demek değildir.
- **Kayıt kararı:** `settling/steady/invalid` etiketi; yük değişim zamanı; PZEM yayın zamanı; gerçek BERO pencere başlangıç/bitişi ve süresi; yapılandırılmış 200 ms sample_duration; 1000 ms update_interval; logdan elde edilen gerçek kaynak örnek sayısı ve efektif SPS ayrı alanlarda tutulacak.
- **PZEM kararlılığı:** Ayar değişiminden sonra en az bir tam 5 saniyelik yayın aralığı geçecek; ardından kararlılık, önceden belirlenmiş tolerans ve ardışık yayın şartlarıyla değerlendirilecek. 5 saniyelik yayın ritmi PZEM'in iç örnekleme penceresinin kesin süresi diye yorumlanmayacak.
- **Kanıt sınırı:** Mevcut HA ct_clamp RMS varlığı ham örnek zaman damgalarını ve gerçek kaynak örnek sayısını tek başına taşımaz. Bu alanlar debug veya ayrı ham veri kaydıyla elde edilmedikçe boş bırakılacak; tahmin edilmeyecek.
- **Ayrıntılı kayıt:** MOD2-GRV002 görev kaydı, Bölüm 17.6.


### 2026-11-28 – MOD2-GRV002 – Veri şemasının kanıt zinciri ve ham veri/analiz ayrımı

- **Kullanıcı açıklaması:** `window_status` etiketlerinin geçiş, kararlı ve bozuk kayıtları ayırdığı; zaman damgalarının PZEM yayını ile BERO'nun gerçek 200 ms penceresini karşılaştırmayı sağladığı; gerçek örnek sayısı/hızının tahmin edilmemesi gerektiği ve ham verinin yorumdan ayrı tutulmasının yeniden analize imkân verdiği vurgulandı.
- **Teknik sınır:** Zaman damgaları PZEM yayın anı ile BERO pencere başlangıç/bitişini karşılaştırır; PZEM'in iç ölçüm/ortalama penceresinin süresini tek başına göstermez. Bu bilgi ayrıca doğrulanmadıkça varsayılmaz.
- **Kayıt ilkesi:** Ham ADS1115 ve PZEM verileri değişmeden saklanır. Kararlı pencere seçimi, settling/invalid dışlamaları, filtreleme, kalibrasyon hesabı ve grafikler ayrı analiz çıktısı olarak üretilir ve kaynak ham dosya ile yöntem/sürüm bilgisine bağlanır.
- **Yeniden analiz:** Aynı ham kayıtlar daha sonra farklı PF, dalga biçimi veya kalibrasyon hipotezleriyle yeniden analiz edilebilir. Bu işlem V1.6'yı otomatik değiştirmez; (K(x)=26.89+5.39e^{-x/0.882}) referansı korunur, yeni PF modeli ayrı sürüm ve bağımsız doğrulama gerektirir.
- **Kanıt durumu:** Veri yönetimi ve deney yöntemi kararıdır; gerçek pencere çakışması, örnek sayısı ve ham çift kanal kaydı fiziksel deneyle doğrulanmayı bekler.
- **Ayrıntılı kayıt:** MOD2-GRV002 görev kaydı, Bölüm 17.7.


### 2026-11-28 – MOD2-GRV002 – Gerçek hayat PF yükleri ve üç LED ile akım basamaklama

- **Kullanıcı bildirimi:** Kullanıcının elinde üç adede kadar LED ampul bulunduğu belirtildi. İlk gerçek hayat yük serisi, LED ampulleri tek tek, ikili ve üçlü kombinasyonla çalıştırarak aynı yük ailesinde toplam akımı basamaklandırmak olarak belirlendi.
- **Deney amacı:** LED sürücüsü karakteri altında toplam akım değişirken PZEM PF ve SCT/PZEM akım farkının nasıl değiştiğini görmek. Her kombinasyonda PZEM V/I/P/PF yeniden kaydedilecek; PF'nin sabit kalacağı varsayılmayacak.
- **Yük kimliği:** Ampuller aynı marka/model/watt ise aynı seri içinde bir/iki/üç ampul basamağı olarak karşılaştırılabilir. Farklılarsa her ampulün marka/model/watt bilgisi ve kullanılan kombinasyon açıkça etiketlenecek; aynı yük tipi varsayılmayacak.
- **Diğer gerçek hayat yükleri:** Vantilatör sabit hız kademeleriyle motorlu yük grubu; telefon şarjı ise kısa kararlı aralıklar yakalanabilirse steady pencere, aksi halde dynamic zaman serisi olarak incelenecek. Dimmerli akkor ayrı kontrollü dalga biçimi deneyidir.
- **Durum etiketleri:** settling geçişi, steady kararlı platoyu, dynamic geçerli fakat zamanla değişen yükü, invalid bozuk/eksik veriyi belirtir. Dynamic kayıt geçersiz sayılıp silinmez.
- **Kanıt durumu:** Yükler ve deney sırası planlandı; LED ampul, vantilatör veya telefon şarjıyla bu yeni seri henüz ölçülmedi.
- **Ayrıntılı kayıt:** MOD2-GRV002 görev kaydı, Bölüm 17.8.


### 2026-11-28 – MOD2-GRV002 – 1 → 2 → 3 LED basamak deneyinin uygulama kuralı

- **Deney sırası:** Tek LED, iki LED, üç LED. Her yük ekleme anı `load_change_timestamp` olarak kaydedilir; önceki veri penceresi kapatılır, geçiş kayıtları `settling` olarak saklanır ve PZEM/BERO kararlılığı sağlandığında yeni `steady` pencere açılır.
- **Deney gerekçesi:** Aynı model LED ampuller sürücü ailesini büyük ölçüde sabit tutarken toplam akımı basamaklandırmaya yardım eder. Böylece PF ve crest factor benzer kalırsa SCT/PZEM oranının akım genliğiyle değişip değişmediği daha temiz incelenebilir.
- **Yorum sınırı:** Ampul sayısı arttığında PF, crest factor veya dalga biçiminin sabit kalacağı varsayılmaz; her basamakta ölçülür. Farklı model/güçteki ampuller ayrı load_id ile etiketlenir. Aynı model ampuller de birebir aynı akım dalgası üretmiş kabul edilmez.
- **Zamanlama sınırı:** `load_change_timestamp` ile `pzem_publish_timestamp` farkı olay ile yeni yayının gözlenen aralığıdır; PZEM'in iç ölçüm gecikmesini tek başına kanıtlamaz.
- **Kanıt durumu:** Deney protokolü netleştirildi; 1/2/3 LED fiziksel ölçümleri henüz yapılmadı.
- **Ayrıntılı kayıt:** MOD2-GRV002 görev kaydı, Bölüm 17.9.


### 2026-11-28 – MOD2-GRV002 – Birleşik PF Deney Planı V1.0 oluşturuldu

- **Çalışma / karar:** Dağınık PF görüşmeleri, çok değişkenli deney matrisi, veri penceresi kuralları ve gerçek hayat yük sırası tek bir uygulanabilir ana belgede birleştirildi.
- **Ana plan:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/PF-DENEY-PLANI-V1.0.md`.
- **Sıra:** ZMPT101B güvenlik/kart ön kontrolü → SCT ham çıkışı kısa DMM ön gözlemi → sabit dirençli yükte ZMPT gerilim RMS ölçeğini PZEM'e yaklaştırma → PF≈1 SCT kalibrasyonunu koruma → 1/2/3 LED → vantilatör → telefon şarjı → 100 W dimmerli akkor → ham zaman eşlemeli PF/ADC yeterlilik kapısı → ayrı düzeltme modeli ve doğrulama.
- **Önemli ayrım:** Mevcut ct_clamp RMS ve PZEM PF ile SCT akım sapması incelenebilir; bu, BERO'nun bağımsız PF hesapladığını göstermez. Bağımsız gerçek PF hesabı için ham ve zaman eşlemeli gerilim/akım örnekleri gerekir.
- **Model koruması:** MOD2-GRV001 V1.6 ve PF≈1 SCT akım kalibrasyonu değiştirilmez. K=27.59 eski V1.1 baz katsayısı olarak adlandırılır; V1.6 K(x) modelinin yerine konmaz.
- **Kanıt durumu:** V1.0 deney planıdır; güvenlik kontrolü, ZMPT ayarı, gerçek yük testleri, ham örnekleme ve yeni PF/düzeltme algoritması henüz tamamlanmamıştır.
- **Bağlantılar:** Ana plan `GOREVLER/MOD2-GRV002/PF-DENEY-PLANI-V1.0.md`; görev `GOREVLER/MOD2-GRV002/GOREV.md`; güncel durum `PREBERO/DURUM.md`.


### 2026-11-28 – Modül 2'nin kalıcı genel amaçlı geliştirme laboratuvarı olarak tanımlanması

- **Karar:** Modül 2 yalnızca akım test alanı değildir; BERO'nun kalıcı masaüstü geliştirme laboratuvarıdır. Yeni sensörler, ADC'ler, PF/ZMPT, haberleşme, RS485/Modbus ve cihaz algılama çözümleri burada geliştirilebilir.
- **Çamaşır makinesi:** Nihai ürün hedefi Modül 3 – Çamaşır Makinesi olarak adlandırılır; geliştirme şu anda Modül 2'de sürer. Geliştirme tamamlanınca kanıtlar ayrı gelişim raporunda derlenir ve kabul testleriyle ürün yaşamına devredilir.
- **Bulaşık makinesi:** Modül 2 altında bağımsız geliştirme kolu olarak planlanır. Şimdilik ayrı bir ürün modülü/Modül 4 açıldığı veya fiziksel ürün imal edildiği kabul edilmez.
- **Kod/rapor standardı:** Modül 2'deki her kodun amacı, donanım bağlantıları ve beklenen davranışı kendi içinde; her raporun amacı, kod sürümü, düzenek, yöntem, log/veri, sonuç, yorum, sınırlama ve kararları açıkça yazılacaktır.
- **Klasör taşıma (2026-11-28):** Önceki MODUL-2-AKIM-TESTLERI klasöründeki 89 dosya MODUL-2-MASAUSTU-GELISTIRME altına taşındı. MOD2-GRV001 ve MOD2-GRV002 görevleri, tüm sürümleri, YAML'ları, logları, CSV'leri, raporları, görselleri, imalat kaydı ve tarihçe korundu. Görev kimlikleri ve tarihsel dosya adları değiştirilmedi. Depo içindeki eski yol referansları güncellendi; Markdown bağlantı denetiminde bulunan önceden var olan iki ilgisiz kırık bağlantı ayrıca raporlandı.


### 2026-12-02 — MOD2-GRV002 — RN-SCT-VI-PF-0.2 runtime ve öncesi/sonrası

- **Çalışma / deneme:** RN130024 biaslı gerilim ve SCT013 akım kanalı tek ADS1115 üzerinde sıralı örneklenerek `RN-SCT-VI-PF-0.2` çalıştırıldı. Ham A2 gerilim örnekleri Vrms için, akım zamanına enterpole edilmiş gerilim yalnız V-I çarpımı için kullanıldı.
- **Donanım / bağlantı:** ESP32D2; GPIO21 SDA, GPIO22 SCL; ADS1115 0x48; RN biaslı AC+DC birleşik çıkış A2-GND; SCT013 A0-A1 diferansiyel. İki MUX kanalı eşzamanlı değildir.
- **Gözlenen runtime:** 38 pencere; ortalama Vrms 233.684 V, Irms 0.5105 A, P 18.108 W, S 119.295 VA, PF 0.1519. I2C hata 0 ve timeout 0; her pencere `VALID/I_VALID/PF_VALID=1`.
- **Öncesi/sonrası:** Kullanıcı history (80) özeti gerilimi 185.95→233.53 V, ham RN RMS'i 0.13092→0.16441 V gösterdi; PZEM gerilimi 233.57→233.43 V aralığında kaldı. Vrms düzeltmesi olumlu. Akım 0.512 A'da sabit; aktif güç 17.03→18.60 W ve PF 0.179→0.155. PZEM yaklaşık 110.5 W ve PF 1.00.
- **Edinilen tecrübe:** Ham gerilim RMS ile VI enterpolasyon dizisini ayırmak Vrms sapmasını giderdi; aynı ayrım aktif güç/PF problemini çözmedi. 261.61 çift/s ortalama eşleşmiş hız ve 68.7°/çift temel frekans zaman aralığı güç hesabı için hassasiyet riski taşıyor. Runtime `PF_VALID=1` metrologik PF doğruluğunu kanıtlamaz.
- **Teknik karar:** `K_RN=1420.4` ve MOD2-GRV001 V1.6 akım modeli değiştirilmez. Aktif güç/PF geçersiz veya doğrulanmamış kalır. V-I gerçek örnekleme zamanları, interpolasyon, MUX yerleşmesi ve SCT faz davranışı incelenmelidir. ZMPT101B ana PF deney planı açık kalır; RN yolu ayrı deney koludur.
- **Kayıtlar:** [YAML](GOREVLER/MOD2-GRV002/KOD/RN-SCT-VI-PF-0.2/esp32d2.yaml), [runtime log](GOREVLER/MOD2-GRV002/LOG/RN-SCT-VI-PF-0.2/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.2-RUNTIME.txt), [yorumlu rapor](GOREVLER/MOD2-GRV002/RAPOR/RN-SCT-VI-PF-0.2/2026-12-02-RN-SCT-VI-PF-0.2-RUNTIME-ANALIZI.md).
- **Veri sınırı:** history (80).csv ham dosyası yüklenmedi; öncesi/sonrası özet değerleri kullanıcı tarafından sağlandı ve ham CSV'den bağımsız yeniden hesaplanmadı.


### 2026-12-02 — MOD2-GRV002 — RN-SCT-VI-PF-0.3 sabit 50 Hz sinüs-fit ön runtime

- **Çalışma / deneme:** RN-SCT-VI-PF-0.2 sonrası ham RN A2 örneklerine sabit 50 Hz least-squares sinüs fit uygulayan RN-SCT-VI-PF-0.3 sürümü derlendi ve ESP32D2'de çalıştırıldı.
- **Donanım / bağlantı:** ESP32D2; GPIO21 SDA, GPIO22 SCL; ADS1115 0x48; RN biaslı AC+DC birleşik çıkış A2-GND; SCT013 A0-A1 diferansiyel; tek ADS1115 MUX kanalları eşzamanlı değil.
- **Gözlenen sonuç:** 33 ölçüm penceresi. Ortalama Vrms 234.012 V, Irms 0.5108 A, P 21.08 W, S 119.55 VA, PF 0.1763. Vraw 0.1647465 V, Vfit 0.1647560 V, ortalama FIT_ERR 0.002774 V. I2C hata/timeout 0.
- **Edinilen tecrübe:** Sinüs fit kodu çalıştı; ancak Vfit ve ham RMS arasındaki ortalama fark sadece %0.0058 olduğundan bu kayıtta genlik düzeltmesi sağlamadı. P/PF, 0.2'ye göre sayısal olarak daha yüksek olsa da eşzamanlı PZEM ve aynı yük koşullu A/B kaydı bulunmadığından iyileşme iddiası yoktur.
- **Teknik karar:** Sabit 50 Hz model harmonikleri temsil etmez. 266.9 çift/s örnekleme yaklaşık 133 Hz Nyquist sınırına sahiptir; harmonikli akım için yetersizdir. Zaman damgası conversion register okuma sonudur, gerçek ADC aperture zamanı değildir. Aktif güç/PF başarısız veya doğrulanmamış kalır. `K_RN=1420.4` ve MOD2-GRV001 V1.6 akım modeli değiştirilmez; ZMPT101B ana planı açık kalır.
- **Kayıtlar:** [0.3 YAML](GOREVLER/MOD2-GRV002/KOD/RN-SCT-VI-PF-0.3/esp32d2.yaml), [0.3 ön runtime log](GOREVLER/MOD2-GRV002/LOG/RN-SCT-VI-PF-0.3/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.3-ON-RUNTIME.txt), [0.3 yorumlu rapor](GOREVLER/MOD2-GRV002/RAPOR/RN-SCT-VI-PF-0.3/2026-12-02-RN-SCT-VI-PF-0.3-SINUS-FIT-ON-RUNTIME-ANALIZI.md).
- **Görsel bağlam:** Kullanıcının 05:40–05:45 trend ekranı önceki 0.2 geçişindeki gerilim toparlanmasını gösterir; 0.3 runtime logunun başlangıcı 05:53 olduğu için bu görsel 0.3 loguna atfedilmemiştir.


### 2026-12-02 — MOD2-GRV002 — history (82) sabit 100 W ampul uzun önce/sonra karşılaştırması

- **Çalışma / deneme:** RN-SCT-VI-PF-0.2 öncesi ve RN-SCT-VI-PF-0.3 sonrası, 100 W ampulün sabit tutulduğu kullanıcı tarafından doğrulanmış aynı yük koşulunda karşılaştırıldı. Geçiş, ilk fit sensörünün göründüğü 05:53:03.649 yerel saat alındı.
- **Ham veri:** history (82).csv, 6.831 satır / 28 entity; 05:50:00–05:59:16.483. Ön bölüm yaklaşık 3 dk, sonrası yaklaşık 6 dk 13 sn.
- **Gözlenen sonuç:** Medyan BERO Vrms 234.0089→233.8685 V; PZEM 233.8500→233.7000 V. BERO akım 0.512136→0.511373 A; PZEM 0.4740→0.4735 A. BERO P 18.7819→21.3024 W; PZEM P 110.8000→110.7000 W. BERO S 119.8254→119.6338 VA; PF 0.157145→0.178060.
- **Gerilim fit:** Sonraki bölümde Vraw medyan 0.1646473 V, Vfit medyan 0.1646498 V, FIT_ERR medyan 0.0024285 V. Fit RMS ham RMS'den yalnız %0.0015 farklıdır; sinüs fit genlik düzeltmesi anlamlı değildir.
- **Örnekleme:** SPS medyan 267.095 çift/s; pencere 202.153 ms. 50 Hz'de yaklaşık 5.34 çift/çevrim ve 133.5 Hz Nyquist. Timestamp conversion register okuma sonudur, aperture merkezi değildir; MUX eşzamanlı değildir.
- **Edinilen tecrübe:** PZEM güç/gerilim ve BERO RMS büyüklükleri sabit yük altında neredeyse değişmezken BERO aktif güç %13.42 yükselmiştir. Bu, yazılımın aktif güç hesap yolunun faz/zaman eşlemesine hassas olduğunu gösterir; doğruluk artışını kanıtlamaz. BERO PZEM gücünün yalnız %19.24'üne ulaşır; ~89.4 W / %80.8 düşük. Akımdaki yaklaşık +%8 fark tek başına bu açığı açıklamaz.
- **Codex + ek yorum:** Gerilim eşleşmesi uzun dönem iyi; akım kararlı fakat PZEM'den yüksek; aktif güç/PF artışı küçük ve yetersiz. PZEM akım kayıtları 5/4, PF state satırı tek kayıt; `last_changed` sayıları gerçek poll adedi değildir.
- **Teknik karar:** Aktif güç/PF başarısız/doğrulanmamış. `K_RN=1420.4`, MOD2-GRV001 V1.6 akım modeli ve PF trimsiz yaklaşım korunur. Sonraki adım SCT analog faz cevabı, ADS1115 conversion/aperture zamanı ve MUX settling araştırmasıdır. ZMPT101B ana deney planı açık kalır.
- **Kayıtlar:** [Ham CSV](GOREVLER/MOD2-GRV002/LOG/RN-SCT-VI-PF-0.3/2026-12-02-HISTORY-82-100W-SABIT-YUK.csv), [birleştirilmiş rapor](GOREVLER/MOD2-GRV002/RAPOR/RN-SCT-VI-PF-0.3/2026-12-02-HISTORY-82-SABIT-100W-ONCESI-SONRASI-ANALIZI.md), [0.3 YAML](GOREVLER/MOD2-GRV002/KOD/RN-SCT-VI-PF-0.3/esp32d2.yaml), [ön runtime log](GOREVLER/MOD2-GRV002/LOG/RN-SCT-VI-PF-0.3/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.3-ON-RUNTIME.txt).


### 2026-12-02 — MOD2-GRV002 — 100 W akkor ampul PF fiziksel referans teyidi

Kullanıcı, sabit 100 W akkor ampulün PF'sinin yaklaşık 1 olması gerektiğini teyit etti. Akkor flamanlı ampul dirençsel yük olduğundan BERO PF=0.178 kabul edilemez; bu, ampulün düşük PF'si değildir. 0.3 sonrası PZEM: 233.70 V / 0.4735 A / 110.70 W; BERO: 233.8685 V / 0.511373 A / 21.3024 W / 119.6338 VA / PF 0.17806. PZEM PF state'i CSV'de tek kayıtlı olduğundan uzun dönem PF trendi iddiası yapılmaz; PF≈1 beklentisi yük fiziğine dayanır.

Hata ayıklama sırası: SCT analog faz gecikmesi ve polarite; ADS1115 conversion/aperture zamanı ve MUX settling; V-I zaman eşlemesi/interpolasyon; akım genlik kalibrasyonu. PF trim/ampirik katsayı eklenmeyecek. Önce ham zaman damgalı V-I örnekleri, güvenli izole düşük gerilim düzeneğinde incelenecek. Ayrıntı: [history82 birleştirilmiş raporu](GOREVLER/MOD2-GRV002/RAPOR/RN-SCT-VI-PF-0.3/2026-12-02-HISTORY-82-SABIT-100W-ONCESI-SONRASI-ANALIZI.md).


### 2026-12-05 – MOD2-GRV003 – SCT akım aralığı ve sinyal kalitesi ön gözlemi

- **Çalışma / deneme:** Mevcut SCT ölçüm zincirinde DMM AC mV, FNIRSI 2D15P osiloskop, PZEM ve BERO yazılım ölçümleri bir araya getirildi. `history (100).csv` içindeki BERO/PZEM kayıtları yük pencereleriyle zaman eşleştirilerek özetlendi.
- **Gözlenen sonuç:** BERO orta akım örneklerinde PZEM'e yakın sonuçlar üretti; 42,9 W, 57 W, 100 W ve 101,1 W satırlarında akım farkı yaklaşık +%2,65 ile −%0,71 aralığındadır. 7,8–17,9 W bölgesinde fark yaklaşık +%9,4 ile +%18,6'dır. Kullanıcı, mevcut SCT ile 100 W altındaki sinyal bölgesini net bulmadığını belirtti. 1509,30 W osiloskop kaydı temiz/simetrik olarak teyit edildi; 750 W kaydı asimetrikti. 750/1509 W yazılım CSV değerleri son osiloskop kayıtlarıyla eşzamanlı değildir.
- **Edinilen tecrübe:** Yazılımın mevcut sinyalden pratikte PZEM'e yakın sonuç üretebildiği gözlemi, bütün aralıkta doğruluk kanıtı değildir. Düşük akım bölgesindeki belirsizlik sinyal kalitesine odaklanmayı gerektiriyor olabilir; kesin kök neden henüz belirlenmedi.
- **Teknik karar:** Mevcut YAML, V1.6 K(x) ve PF hesabı bu ön gözlem nedeniyle değiştirilmez. Yeni deney serisi MOD2-GRV003 olarak açıldı. SCT 5 A ve 15 A aralıklarına uyarlandıktan sonra aynı düşük yük noktalarında DMM/osiloskop/PZEM/BERO karşılaştırması yapılacak. Fiziksel modifikasyon yöntemi ve pin bağlantıları deney öncesi kaydedilecek.
- **İlgili kayıtlar:** `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md`; `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-SCT-AKIM-ARALIGI-SINYAL-KALITESI-ON-GOZLEM.md`.


### 2026-12-05 — MOD2-GRV003 — FNIRSI SCT / gerilim trafosu dalga ve yük gözlemleri

- FNIRSI 2D15P ile SCT çıkışı ve izole gerilim trafosu sinyali iki kanalda birlikte gözlendi. Çalışmanın amacı dalga biçimlerini ve görünür zaman ilişkisini incelemekti; ADS1115/ESP32 ölçümü, PF hesabı, formül veya kalibrasyon yapılmadı.
- Kullanıcı kettle yükünü yaklaşık 0,682 A olarak bildirdi ve kettle içinde elektronik devre bulunduğunu açıkladı. Aynı temel düzeneğe daha sonra bir ampul daha eklenerek yük artırıldı.
- Yük artırımı sonrasındaki görüntüde SCT dalgasının gerilim referansına daha çok yaklaştığı yönündeki son gözlem kullanıcı tarafından teyit edildi. Bu yalnızca görsel ön gözlemdir; sensörün faz hatasının veya doğruluğunun iyileştiğini kanıtlamaz.
- Probun bir yakalamada çıktığı/temas sorunu yaşandığı ve SCT probunun çevrilip yeniden konumlandırıldığı belirtildi. Prob koşulları sabit olmadığı için görüntüler arası genlik kıyasları sınırlıdır.
- Bazı yakalamalarda yaklaşık 50 Hz görülürken otomatik frekans ölçümü bazı ekranlarda kararsız/uyumsuz değerler verdi. Farklı görüntülerdeki imleç zaman farkları tek bir faz sonucu olarak birleştirilmedi.
- **Edinilen tecrübe:** Osiloskop ham dalga biçimini görünür kılıyor; yük tipi, yük seviyesi ve prob teması dalga gözlemini etkileyebilir. Kettle gibi elektronik devre içeren yük ile ampul yükü aynı dalga biçimini üretmek zorunda değildir.
- **Karar:** Yazılım, ADS1115, V1.6 K(x), PF hesabı ve kalibrasyon değiştirilmedi. Sabit prob/kanal eşlemesiyle tekrarlı gözlem yapılacak.
- **Ayrıntılı rapor:** [FNIRSI SCT / gerilim trafosu dalga ve yük gözlemleri](GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-FNIRSI-SCT-TRAFO-FAZ-VE-YUK-GOZLEMLERI.md).


### 2026-12-06 — MOD2-GRV003 — 78,96° final test verisi ve raporu

- **Test:** Kullanıcının cihazda çalıştırdığı 78,96° faz düzeltmeli, PF ayrıştırmalı ve tam sıfır RMS kabul eden firmware ile 13:47:00–13:59:59 TSİ Home Assistant kaydı incelendi.
- **Kod:** `KOD/AKTIF-GUC-PF-TEST-0.3-FINAL/esp32d2.yaml`. K=27.0829 A/V, RN ölçeği 1420.4 ve faz=78.96° korundu. Küçük kod iyileştirmesi `current_raw_rms >= 0.0f` koşuludur.
- **Güç:** 13:50:45–13:57:45 aralığında 64 yakın zaman eşleşmesinde PZEM ortalaması 74.531 W, BERO 75.369 W; fark +0.838 W (+%1.12 ortalama bias), korelasyon 0.9997.
- **Gerilim:** 71 yakın zaman eşleşmesinde PZEM 229.801 V, BERO 229.667 V; fark −0.135 V.
- **Akım:** 44 eşleşmede PZEM 0.3902 A, BERO 0.4074 A; ortalama fark +0.0172 A. Medyan fark +0.0012 A; bazı yüksek yük/geçiş örnekleri ortalamayı etkiliyor.
- **PF:** 18 eşleşmede PZEM 0.8328, BERO 0.8448; ortalama mutlak fark 0.0188. 78.96° düzeltme yük PF değişimini iyi izliyor. PZEM PF örnek sayısı 64 güç noktasının tamamını karşılaştırmaya yetmiyor.
- **VA:** PZEM'in V×I değerinden türetilen referansla 35 eşleşmede BERO VA ortalaması yakın çıktı; PZEM'de doğrudan VA sensörü bulunmadığından bu, türetilmiş karşılaştırmadır.
- **Açık bulgu:** PZEM 0 W iken yüksüz bölümde BERO Irms ortalama 0.01315 A, VA ortalama 3.021 VA oldu. Mevcut 2 VA no-load eşiği bu gürültüyü bastırmaya yetmedi. Sıfır RMS'in geçerli sayılması düzeltmesi kodda bulunuyor, ancak analog gürültü tabanını tek başına sıfırlamıyor.
- **Karar:** Vrms, W ve yük altı PF güçlü biçimde doğrulandı; Irms genel olarak yakın olmakla birlikte yüksek yük/geçiş sınırları raporda korundu. Yüksüz sıfır eşiği ayrı takip işi olarak açık kaldı; 2 VA eşiği bu testle başarılı kabul edilmedi. MOD2-GRV003 ana görevi kapatılmadı.
- **Kayıtlar:** [Final test raporu](GOREVLER/MOD2-GRV003/RAPOR/2026-12-06-BERO-FINAL-TEST-78-96-FAZ-SONUCLARI.md); [ham HA geçmişi](GOREVLER/MOD2-GRV003/RAPOR/KAYIT/2026-12-06-BERO-FINAL-TEST-HISTORY.csv); [64 nokta eşleştirilmiş veri](GOREVLER/MOD2-GRV003/RAPOR/KAYIT/2026-12-06-BERO-FINAL-64-NOKTA-ESLESTIRILMIS-VERI.csv); [yük kademesi özeti](GOREVLER/MOD2-GRV003/RAPOR/KAYIT/2026-12-06-BERO-FINAL-YUK-KADEMESI-OZETI.csv).
- **Kanıt sınırı:** Bu final test koşusuna ait ayrı ESPHome runtime log dosyası paylaşılmadı; değerlendirme HA CSV geçmişine dayanıyor.


### 2026-12-06 — MOD2-GRV003 — AKTIF-GUC-PF-TEST-0.4: no-load PF sentinel ve SCT polaritesi

- Kullanıcı, boşta PF'nin 1 değil 0 olduğunu bildirdi. 5 VA altı no-load koşulunda ana PF sensörü 0.0 yayınlar; PF_VALID=0 kalır. Bu değer fiziksel PF ölçümü değildir.
- Yeni kod sürümü `AKTIF-GUC-PF-TEST-0.4-FINAL-BOS-PF0-SCT-POLARITE` ayrı klasöre eklendi; önceki 0.3 final ve tarihsel adaylar korunur.
- SCT 0x48 A0-A1 diferansiyel girişinin polarite kuralı kod içinde ve raporda açıklandı: aynı sekonder ucu A0, diğeri A1 olarak sabit kalmalıdır. Uç değişimi RMS'i koruyabilir ancak aktif güç işaretini/faz yönünü tersine çevirebilir; PF'nin mutlak oranı polarite hatasını maskeleyebilir.
- Başlık açıklamalarında fit edilmiş gerilimin güç/PF hesabındaki gerçek rolü düzeltildi; 78,96° adayının evrensel kalibrasyon olmadığı ve 5 VA eşiğinin düşük gerçek yükleri de bastırabileceği belirtildi. Logda yayımlanan PF alanı kullanılacak şekilde `published_pf` eklendi.
- Kullanıcı gözlemi rapora işlendi; bu oturumda ham runtime logu veya zaman damgalı HA CSV paylaşılmadığından gerçek log gibi sunulmadı. Log format örneği açıkça şablon olarak etiketlendi.
- 0.4 YAML için derleme, yükleme ve runtime doğrulaması henüz yoktur. MOD2-GRV003 açık kalır.
- **Kayıtlar:** [0.4 YAML](GOREVLER/MOD2-GRV003/KOD/AKTIF-GUC-PF-TEST-0.4-FINAL-BOS-PF0-SCT-POLARITE/esp32d2.yaml); [0.4 raporu](GOREVLER/MOD2-GRV003/RAPOR/2026-12-06-AKTIF-GUC-PF-TEST-0.4-BOS-PF-SIFIR-SON-KOD.md).


### 2026-12-06 — MODÜL 2 — M2-REF-01 masaüstü referans ölçüm modülü donduruldu

- **Karar:** BERO elektriksel ölçüm altyapısı, Modül 2 masaüstü laboratuvarında tekrar kullanılacak sabit referans düzen olarak ayrıldı. Referans adı **BERO Masaüstü Enerji Ölçüm Modülü**, kimliği **M2-REF-01** olarak belirlendi.
- **Kullanım:** Akım, gerilim, aktif güç, görünür güç ve PF ölçümlerinde yeni sensör/ADC/yazılım deneyleri için masaüstü karşılaştırma platformudur. PZEM harici referans olarak kalır; yüzde yüz birebir eşleşme zorunlu kabul ölçütü değildir.
- **Kilit:** Test edilmiş katsayılar ve hesap yaklaşımı rutin deneyler için dondurulur. Değişiklik gerekirse yeni sürüm açılır; M2-REF-01'in mevcut YAML'ı üzerine yazılmaz.
- **Ürün ayrımı:** Modül 2 laboratuvar ve ortak referans platformu olarak devam eder. Çamaşır makinesi Modül 3, bulaşık makinesi Modül 4 ürün hedefidir. Ses ve titreşim sensörleri bu ürünlere yönelik ayrı geliştirme kollarında ele alınacaktır.
- **Kanıt sınırı:** Referans klasörüne derlenmiş olduğu kullanıcı tarafından teyit edilen 0.3 FINAL açıklama revizyonunun kopyası alındı. 0.4 boşta PF/polarite revizyonu ayrı tarihsel aday olarak korunur; bu kayıt 0.4'ün derleme/runtime doğrulamasını ileri sürmez.
- **İlgili kayıt:** [M2-REF-01 README](REFERANS/M2-REF-01-BERO-MASAUSTU-ENERJI-OLCUM/README.md); [YAML](REFERANS/M2-REF-01-BERO-MASAUSTU-ENERJI-OLCUM/esp32d2.yaml); [0.3 derleme raporu](GOREVLER/MOD2-GRV003/RAPOR/2026-12-06-AKIM-KATSAYI-TEST-0.3-FINAL-DERLEME-KAYDI.md); [yük testi raporu](GOREVLER/MOD2-GRV003/RAPOR/2026-12-06-BERO-FINAL-TEST-78-96-FAZ-SONUCLARI.md).


### 2026-12-15 — MOD2-GRV003 — SCT013 5A/1V düşük akım algılama deneyi kapanışı

- **Çalışma / deneme:** 100 A / 1 V SCT013 kartındaki 220 Ω + 22 Ω dirençler yerine tek 390 Ω direnç takılmış prototip, ESP32D2 + ADS1115 + ESPHome + Home Assistant zincirinde düşük akım algılama için denendi.
- **Gözlenen sonuç:** Kullanıcının yüklediği HA CSV'sinde BERO Irms için 181 sayısal kayıt vardır; ortalama 0,027526 A, minimum 0,022342 A, maksimum 0,032617 A ve son kayıt 0,030662 A'dır. Kullanıcı pens ampermetrede yaklaşık 0,023 A gözlemlediğini ayrıca bildirdi.
- **Edinilen tecrübe:** İlk ESPHome log kesitinde Irms=0 görünmesi tek başına ham akım sinyali yokluğu değildir; firmware'deki 5 VA no-load eşiği yayınlanan Irms'i sıfırlayabilir. Daha sonraki HA history verisi tekrarlı sıfırdan farklı akım yayınını gösterdi.
- **Teknik karar:** Kullanıcının “ölçümün görmesi bile başarı” kabul ölçütü sağlandığı için 5A/1V düşük akım algılama deneyi BAŞARILI/KAPALI. Katsayı değiştirilmedi. Bu karar doğruluk/kalibrasyon veya 5–6 A / 1 V tam ölçek çıkış onayı değildir.
- **İlgili kayıtlar:** MOD2-GRV003/KOD/SCT013-5A-1V-KALIBRASYON-TEST-0.1/esp32d2.yaml; LOG/SCT013-5A-1V/2026-12-15-history-201340.csv; LOG/SCT013-5A-1V/2026-12-15-ESP32D2-OTA-LOG-OZETI.txt; RAPOR/2026-12-15-SCT013-5A-1V-DUSUK-AKIM-ALGILAMA-KAPANIS.md.
- **Kalan iş:** 120 Ω ile 15 A / 1 V hedefli SCT013 modifikasyon deneyi.


### 2026-12-15 — MOD2-GRV003 — SCT013 120 Ω / 15–16 A hedefli deney açılışı

- 390 Ω ile modifiye edilen 5A/1V prototipin düşük akım algılama deneyi önceki kapanış raporuyla KAPALI olarak korunur; bu deney yeniden açılmamıştır.
- Yeni ve ayrı bir alt deney, 2026-12-16 tarihinde yapılmak üzere AÇIK duruma getirildi. Bir SCT013 100A/1V üzerinde mevcut 220 Ω + 22 Ω dirençler yerine tek 120 Ω, 1206, ¼ W direnç takılması planlanıyor.
- Hedef 15–16 A sınıfı prototiptir; direnç oranından elde edilen 16,25–19,5 A ön hesabı yalnız teorik kestirimdir ve 390 Ω prototipin 5–6 A hedefinin doğrulanmış olduğu anlamına gelmez.
- Ütü rezistif yüküyle kademeli test; PZEM ve ZMCT206-1500 karşılaştırması; ADS1115 clipping/doyum, ölçüm sürekliliği ve burden/kart ısınması kontrolü planlandı.
- Henüz fiziksel modifikasyon, test, YAML derleme/yükleme, gerçek log veya CSV yoktur. Gerçek kanıtlar testten sonra eklenecektir.
- Açılış raporu: [SCT013 120 Ω / 15–16 A hedefli deney](GOREVLER/MOD2-GRV003/RAPOR/2026-12-16-SCT013-120R-15A-HEDEFLI-DENEY-ACILIS.md).


### 2026-12-16 — MOD2-GRV003 — SCT aralıkları ve çok kanallı ADS1115 deney planı

- 5A/1V, 15A/1V, 30A/1V ve 100A/1V SCT sensörlerinin 25 W ve 100 W akkor yüklerde karşılaştırılması planlandı. 230 V varsayımıyla nominal akımlar yaklaşık 0,109 A ve 0,435 A; gerçek değer PZEM ile kaydedilecek.
- Kullanıcının 5A hassasiyetinin BERO için zorunlu olmayabileceği ve 30A/1V sensörün de düşük yükleri okuyabildiği yönündeki gözlemi deney hipotezi olarak kaydedildi.
- Kullanıcının iki kanallı okumanın ölçümü bozabileceğine dair tereddüdü ayrıca kaydedildi; henüz böyle bir bozulma gözlenmiş/kanıtlanmış değildir.
- Üç düzen ayrı karşılaştırılacak: (A) tek ADS1115/tek kanal baz çizgisi, (B) tek ADS1115 üzerinde iki MUX kanalını dönüşümlü okuma, (C) aynı ESP32 üzerinde iki ayrı ADS1115.
- Kanal başına SPS/N, MUX settling, RMS saçılması, bias, zaman eşleşmesi, geçerli pencere oranı, clipping ve I2C hata/timeout ölçülecek. Korelasyon tek başına kabul ölçütü olmayacak.
- **Durum:** Yalnız plan oluşturuldu; fiziksel test, YAML, runtime logu ve CSV yok. Sonuç veya bozulma iddiası yok.
- **Ayrıntılı plan:** [SCT aralıkları ve çok kanallı ADS1115 karşılaştırma deneyi](GOREVLER/MOD2-GRV003/RAPOR/2026-12-16-SCT-ARALIK-VE-COK-KANALLI-ADS1115-KARSILASTIRMA-DENEY-PLANI.md).


### 2026-12-16 — MOD2-GRV003 — ilk A/B deney önceliği: tek ve çift 5A/1V sensör

- Kullanıcı önerisiyle ilk karşılaştırma aynı sabit yükte tek 5A/1V SCT013 ve iki adet 5A/1V SCT013 ile eşzamanlı ölçüm olarak belirlendi.
- A1: Sensör A + ADS1115-A tek başına; B1: Sensör B + ADS1115-B tek başına; AB: iki sensör ve iki ADS1115 birlikte. PZEM tüm koşullarda referans olacak.
- İki CT aynı tek yalıtılmış primer iletkeni ölçecek; her CT'nin sekonder/burden yolu ve ADC girişi ayrı kalacak. CT sekonderleri birbirine bağlanmayacak.
- Her kanalın kendi tekil baz çizgisi, çift çalışmadaki değeriyle karşılaştırılacak. Ham RMS, Irms, N/SPS, pencere aralığı, std/MAD, geçerli pencere oranı, clipping, I2C hata/timeout ve PZEM farkı incelenecek.
- Bu ilk deney iki ayrı ADS1115'in eşzamanlı çalışmasını sınar; tek ADS1115 MUX etkisini tek başına kanıtlamaz.
- **Durum:** Yalnız deney sırası netleştirildi; fiziksel test ve gerçek log/CSV henüz yok.
- **Ayrıntı:** [SCT aralıkları ve çok kanallı ADS1115 karşılaştırma deneyi](RAPOR/2026-12-16-SCT-ARALIK-VE-COK-KANALLI-ADS1115-KARSILASTIRMA-DENEY-PLANI.md).



### 2026-12-16 — MOD2-GRV003 — ilk tek-ADS1115 MUX deneyi netleştirildi

- Kullanıcı ilk fiziksel denemeyi tek ADS1115 üzerinde iki adet 5A/1V SCT013 ile yapmayı seçti.
- Sensörler SCT-5A-1 ve SCT-5A-2 olarak etiketlenecek. İlk sensör ADS1115 A0–A1, ikinci sensör A2–A3 diferansiyel çiftine bağlanacak.
- Önce her sensör ayrı kanal olarak tek başına ölçülecek; ardından iki kanal MUX üzerinden dönüşümlü okunacak.
- İki CT aynı tek yalıtılmış primer iletkeni ölçecek; sekonder/burden devreleri bağımsız kalacak ve sekonderler birleştirilmeyecek.
- PZEM referans olacak. Kanal başına SPS/N, MUX settling, RMS saçılması, geçerli pencere, clipping, I2C hata/timeout ve zaman eşleşmesi incelenecek.
- Bu deney tek ADS1115 / iki MUX kanalını sınar. İki ayrı ADS1115 ile eşzamanlı A/B testi ayrı aşama olarak korunur.
- **Durum:** Yalnız plan güncellendi; fiziksel deney, YAML, runtime logu ve CSV yoktur. Sonuç iddiası yoktur.
- Ayrıntı: `GOREVLER/MOD2-GRV003/RAPOR/2026-12-16-SCT-ARALIK-VE-COK-KANALLI-ADS1115-KARSILASTIRMA-DENEY-PLANI.md`.



### 2026-12-16 — MOD2-GRV003 — 5A/1V SCT ütü yükü / ADS1115 sınır araştırması eklendi

- Önceki gözlem: 5A/1V hedefli SCT013 ütü yükünde BERO'ya geçerli ölçüm vermedi. Neden henüz bilinmiyor.
- Yeni multimetreyle burden bağlıyken jack AC çıkışı; PZEM ile primer akımı; ADS1115 ham min/max/RMS, PGA, N/SPS, clipping, I2C hata/timeout ve yazılım geçerlilik koşulları karşılaştırılacak.
- PGA full-scale aşımı, ADS1115 pin mutlak sınırları ve yazılımın ölçümü geçersiz sayması birbirinden ayrılacak. Ölçüm yayınlanmaması tek başına ADC doyum kanıtı sayılmayacak.
- **Durum:** Yalnız deney planı kaydedildi. Fiziksel ölçüm, YAML, derleme/yükleme, gerçek runtime logu ve CSV henüz yok.
- Ayrıntı: `GOREVLER/MOD2-GRV003/RAPOR/2026-12-16-SCT-ARALIK-VE-COK-KANALLI-ADS1115-KARSILASTIRMA-DENEY-PLANI.md`.



### 2026-12-16 — MOD2-GRV003 — ütü testinde UNI-T ile doğrudan jack ölçümü

- Üçüncü deneyde yeni UNI-T multimetre doğrudan SCT jack çıkışındaki AC gerilimi ölçecek; sonuç aynı yük koşulundaki ADS1115 ham ölçümüyle karşılaştırılacak.
- 390 Ω burden ile 5A/1V hedefli prototipte ütü yükünde 1 V AC RMS üzeri çıkış olabileceği kullanıcı beklentisi/hipotezi olarak kaydedildi; henüz ölçülmüş veya doğrulanmış değildir.
- Multimetrenin AC V kademesi, true-RMS/frekans özellikleri ve CAT sınıfı dikkate alınacak. CT sekonder/burden yolu primer akımı varken açık bırakılmayacak.
- **Durum:** Yöntem ve beklenti kaydı güncellendi; fiziksel test, gerçek log ve CSV henüz yok.


### 2026-12-24 — MOD2-GRV004 — ESP32-S3 RS485/WLED çok kanallı LED kontrol görevi açıldı

- **Çalışma / karar:** Kullanıcı, PREBERO yazılım ve haberleşme deneyleri için 2 adet Waveshare ESP32-S3-RS485-WLED kartı alma yönünde karar verdi. Kart başına iki LED veri çıkışı bulunduğundan toplam dört bağımsız LED veri çıkışı hedefleniyor.
- **Gözlenen sonuç:** Henüz kart satın alma, teslim alma, firmware yükleme, RS485 haberleşmesi veya LED çıkışı fiziksel olarak doğrulanmadı.
- **Edinilen tecrübe:** İlk aşamada oda LED şeritleri, tavan profilleri ve saha güç kaynakları satın alınmayacak. Önce kartlar masaüstünde incelenecek; Wi-Fi kapalı RS485 kontrolü ve dört çıkışın bağımsızlığı test edilecek.
- **Teknik karar:** Çalışma MOD2-GRV004 olarak açıldı. İki kartın Modbus RTU slave olarak aynı RS485 hattında denenmesi, animasyonların kart üzerinde yerel çalışması ve Home Assistant/PC tarafının master olması araştırılacak. Standart WLED'in hazır Modbus/RS485 desteği olduğu varsayılmayacak.
- **İlgili kayıt:** `GOREVLER/MOD2-GRV004/GOREV.md`.
- **Durum:** Plan ve görev kaydı açıldı; donanım ve deney sonuçları bekleniyor.


### 2026-12-28 — MOD2-GRV003 — SCT013 5A/1V ve 15A/1V UT61E+ / ADS1115 aralık ara deneyi

- Aynı yüklerde PZEM akımı ve UT61E+ AC RMS çıkış gerilimi kullanıcı tarafından kaydedildi: 0,111 A'da 5A=19,17 mV / 15A=6,34 mV; 0,195 A'da 33,02 / 11,09 mV; 0,473 A'da 81,06 / 26,82 mV; 6,827 A'da 1,1826 / 0,3913 V; 13,90 A'da 2,240 / 0,751 V.
- 13,90 A noktasında 5A/15A çıkış oranı yaklaşık 2,984:1 olup nominal 3:1 oranıyla uyumludur.
- Kullanıcı, yaklaşık 10 W civarında iki sensörün de ADS1115 ile doğru okunduğunu bildirdi. Bu oturumda ham ADC CSV/runtime log paylaşılmadığı için kullanıcı gözlemi olarak kaydedildi; bağımsız log doğrulaması değildir.
- Sinüs varsayımıyla 6,827 A / 5A sensör 1,672 V tepe; 13,90 A / 5A sensör 3,168 V tepe; 13,90 A / 15A sensör 1,062 V tepe hesaplandı. ±2,048 V PGA diferansiyel aralığına göre 5A sensörün yüksek akımda clipping yaşaması güçlü olasılıktır; ham ADC verisiyle henüz kanıtlanmadı. A0/A1 pinlerinin GND'ye göre güvenliği ayrıca doğrulanmalıdır.
- Düşük akım grafiği 0–2 A ekseninde teorik doğrular ve 0,111 / 0,195 / 0,473 A ölçüm noktalarıyla hazırlandı; 6,827 ve 13,90 A noktaları düşük akım grafiğinden çıkarıldı, rapor tablosunda korundu.
- **Ara teknik karar:** 15A/1V sensör, aynı akımda daha düşük gerilim ve daha fazla ADS1115 headroom sağladığı için BERO genel akım ölçümünde ana adaydır. 5A sensörün düşük akımda zorunlu olmadığına dair kullanıcı gözlemi var. Nihai donanım/kalibrasyon onayı verilmedi; MOD2-GRV003 açık kalır.
- Bu oturumda YAML/firmware değiştirilmedi; gerçek ESPHome runtime logu, ham ADC CSV'si veya derleme çıktısı alınmadı. Sahte log oluşturulmadı.
- **Ayrıntılı rapor:** [SCT013 5A/15A UT61E+ ve ADS1115 aralık ara deney raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-28-SCT013-5A-15A-UT61E-ADS1115-ARALIK-VE-TECRUBE-RAPORU.md).


### 2026-12-28 — MOD2-GRV003 — SCT013 5A/1V–15A/1V ve ADS1115 aralık deneyi KAPATILDI

- Kullanıcı kararıyla MOD2-GRV003 görevi kapatıldı. Deneyin asıl amacı, 5A/1V sensörün yüksek akımda ADS1115 üzerinden neden okuma üretmediğini açıklamaktı; UT61E+ AC RMS ölçümleri ve yaklaşık 10 W seviyesinde iki sensörün de ADS1115 ile okunduğuna ilişkin kullanıcı gözlemi bu amacı pratik karar için karşıladı.
- 13,90 A noktasında 5A sensör 2,240 V RMS, 15A sensör 0,751 V RMS ölçüldü. Sinüs varsayımıyla 5A sensörün tahmini tepe değeri 3,168 V olup ±2,048 V diferansiyel PGA aralığını aşar; 15A sensörün tahmini tepe değeri 1,062 V'tur. Bu, yüksek akımda 5A sensörün okuma sorunu için güçlü açıklamadır; ham ADC clipping loguyla doğrudan kanıtlanmış değildir.
- Ham ADC count/min-max clipping kaydı ve A0/A1 pinlerinin GND'ye göre ayrı güvenlik ölçümü yapılmadı. Kullanıcı, hobi deneyi kapsamında bu ek doğrulamaları kapanış şartı olmaktan çıkardı. Gerektiğinde ayrı görev açılır.
- Bu oturumda YAML/firmware değiştirilmedi; gerçek runtime logu veya ham ADC CSV'si üretilmedi. Sahte kanıt eklenmedi.
- **Kapanış raporu:** `GOREVLER/MOD2-GRV003/RAPOR/2026-12-28-SCT013-5A-15A-UT61E-ADS1115-ARALIK-VE-TECRUBE-RAPORU.md`.


### 2026-12-28 — MOD2-GRV005 açıldı — ADS1115 çift kanal / iki ESP32 karşılaştırması

- Kullanıcı, SCT013 5A/1V ve 15A/1V sensörleri tek ESP32+ADS1115 üzerinde A0-A1 ve A2-A3 diferansiyel kanallarına bağlayıp aynı yüklerde okumayı; ardından sensörleri ayrı ayrı ve iki ESP32+ADS1115 ile aynı anda ölçerek değer bozulmasının kanal çoklama/zamanlama kaynaklı olup olmadığını belirlemeyi istedi.
- Deney üç düzene ayrıldı: A) tek ESP+tek ADS üzerinde iki kanalın ardışık taranması, B) tek sensör/tek kanal referans ölçümleri, C) iki ESP+iki ADS ile aynı yükte bağımsız ölçümler.
- ADS1115 tek ADC çekirdeği ve MUX kullandığı için A0-A1 ile A2-A3 aynı anda örneklenmez. Bu nokta deney planında özellikle belirtildi.
- Önceki hedef yükler: 27,40 W / 0,111 A; 44,50 W / 0,195 A; 100 W / 0,473 A; 1520 W / 6,827 A; 13,90 A yüksek basamak. Her basamakta PZEM akımı yeniden kaydedilecek. 5A sensör nominal akım sınırını aşan basamaklar güvenli koşullar sağlanmadan uygulanmayacak.
- Ham signed ADC count min/max, kanal başına SPS, dönüşüm zamanları, PGA/MUX, RMS, clipping, I2C hata ve timeout sayaçları log gereksinimi olarak tanımlandı.
- **Durum:** Yalnız deney planı ve görev kaydı açıldı. Donanım bağlantısı, YAML/firmware, derleme, fiziksel test ve gerçek log henüz yok.
- **Görev:** `GOREVLER/MOD2-GRV005/GOREV.md`.
- **Plan raporu:** `GOREVLER/MOD2-GRV005/RAPOR/2026-12-28-ADS1115-CIFT-KANAL-ESP32-KARSILASTIRMA-DENEY-PLANI.md`.


### 2026-12-28 — MOD2-GRV006 — SCT013 sensör portföyü karşılaştırma serisi açıldı

- Kullanıcı kararıyla 15A/1V, 30A/1V ve 100A sınıfı sensörlerin ikili karşılaştırma serisi ayrı görev olarak açıldı.
- Deney sırası: GRV006-A 30A/1V ↔ 15A/1V; GRV006-B 100A sınıfı ↔ 15A/1V; GRV006-C 100A sınıfı ↔ 30A/1V.
- 30A/1V donanım referansında SCT013-030 nominal 30 A / 1 V olarak kayıtlıdır. Bu nominal oran kalibrasyon sonucu değildir.
- 100A sensörün tam model kodu, çıkış tipi/oranı ve burden yapısı henüz doğrulanmadı; 100A/1V olduğu varsayılmayacak. GRV006-B/C, bu bilgiler ve analog giriş güvenliği doğrulanana kadar bekler.
- Her karşılaştırma ayrı ESP32 + ADS1115 zincirleriyle aynı kararlı yükte yapılacak; PZEM her koşulda yeniden referans alınacak. Ham ADC, RMS, örnekleme, geçerli pencere, clipping, I2C hata/timeout, ham CSV ve gerçek log gereksinimleri görev dosyasında tanımlandı.
- **Durum:** Görev ve deney matrisi açıldı; fiziksel test, YAML, derleme, firmware, runtime logu ve CSV henüz yok.
- **Görev:** [MOD2-GRV006](GOREVLER/MOD2-GRV006/GOREV.md).


### 2026-12-28 — MOD2-GRV006 — Aynı ESP32 + ADS1115 ile SCT013 ham RMS portföy karşılaştırması

- **Çalışma / deneme:** 5A/1V, 15A/1V, 30A/1V ve 100A/1V sensörler aynı ESP32D2 + aynı ADS1115 + aynı BERO yazılım zincirinde sırayla okundu. Ölçüt ham RMS gerilimidir; amper kalibrasyon katsayısı kullanılmadı. PZEM akım/gücü referans alındı.
- **Gözlenen sonuç:** Yaklaşık 10 W / 0,045 A noktasında ham RMS: 5A 8,127 mV; 15A 2,476 mV; 30A 1,573 mV; 100A yaklaşık 0,580 mV. 100A sensörün tekrarlı 10 W, 0,120 A ve 0,4725 A CSV sonuçları raporda istatistiklerle yer alır.
- **Burden bilgisi:** Kullanıcının fiziksel incelemesine göre 30A tek 82 Ω; 100A 22 Ω // 2200 Ω paralel, eşdeğer 21,78 Ω. 5A 390 Ω ve 15A 120 Ω eşlemesi yalnız önceki matematiksel tahmindir.
- **Edinilen tecrübe:** 100A nominal sensör de düşük ev yüklerinde ölçülebilir ve tekrarlanabilir ham sinyal üretebilir. Aynı ADC/ESP32 zincirinin sabit tutulması sensörleri karşılaştırmayı anlamlı kıldı. Nominal oran teorisi ölçümlerin mertebesini genel olarak destekler; tam kalibrasyon doğruluğu kanıtlanmış değildir.
- **Teknik karar:** Ana pano 100A/1V; fırın/yüksek güçlü özel hatlar 30A/1V; standart ev hatları 15A/1V; eldeki 3 adet 5A/1V özel masaüstü/hassas deneylerde tutulur.
- **Sınırlama:** Faz/harmonik ve tüm akım aralığı lineerlik/doğruluk karakterizasyonu tamamlanmadı. YAML/firmware değiştirilmedi.
- **İlgili kayıt:** [Aynı ESP32 + ADS1115 ham RMS portföy raporu](GOREVLER/MOD2-GRV006/RAPOR/2026-12-28-SCT013-AYNI-ESP32-ADS1115-HAM-RMS-PORTFOY-SONUCLARI.md).


### 2026-12-28 — MOD2-GRV006 — SCT013 düşük akım ham RMS karşılaştırma deney raporu

- **Çalışma / deneme:** Aynı ESP32D2 + ADS1115 + BERO yazılım zinciriyle 5A/1V, 15A/1V, 30A/1V ve 100A/1V sensörler sırayla karşılaştırıldı; amper kalibrasyon katsayısı kullanılmadan ham RMS gerilimi değerlendirildi.
- **Gözlenen sonuç:** 10 W / yaklaşık 0,045 A noktasında sırasıyla 8,127 mV, 2,476 mV, 1,573 mV ve 0,580 mV ölçüldü. 100A sensör tekrarında ve 0,120 A / 0,4725 A ek noktalarında ham RMS sonuçları kaydedildi.
- **Teori ve burden:** 30A sensör tek 82 Ω; 100A sensör 22 Ω // 2200 Ω = 21,78 Ω. 5A/390 Ω ve 15A/120 Ω eşleştirmeleri fiziksel teyit değil, matematiksel tahmin olarak işaretlendi. Nominal 1V oranı teorik referansla karşılaştırıldı; burden tek başına tam kalibrasyon kanıtı sayılmadı.
- **Edinilen tecrübe:** Aynı ADC/ESP32 zincirinin korunması sensör kıyasını anlamlı kıldı. 100A sensörün nominal kapasitesi yüksek olsa da test edilen düşük ev yüklerinde ölçülebilir ve tekrar edilebilir ham sinyal verdi.
- **Teknik karar:** Ana pano 100A/1V; fırın/yüksek güçlü özel hatlar 30A/1V; standart ev hatları 15A/1V; mevcut üç adet 5A/1V özel masaüstü/hassas deneyler için korunur.
- **Kanıt sınırı:** Faz/harmonik, tüm akım aralığı lineerlik ve tam kalibrasyon tamamlanmadı. CSV dosyaları bu raporda dosya adıyla izlenebilir olarak anıldı ancak GitHub'a yüklenmedi; seri log/ham ADC count kaydı mevcut değil.
- **İlgili kayıtlar:** [Ayrıntılı deney raporu](GOREVLER/MOD2-GRV006/RAPOR/2026-12-28-MOD2-GRV006-DENEY-RAPORU-SCT013-DUSUK-AKIM-HAM-RMS.md); [ham RMS sonuç özeti](GOREVLER/MOD2-GRV006/RAPOR/2026-12-28-SCT013-AYNI-ESP32-ADS1115-HAM-RMS-PORTFOY-SONUCLARI.md).
