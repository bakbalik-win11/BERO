# RN130024 analog ön uç breadboard ve bias gözlemi

- **Tarih:** 2026-12-01
- **Görev:** MOD5-GRV001
- **Deney türü:** Ön karakterizasyon / osiloskop ve multimetre gözlemi
- **Durum:** ÖN UÇ SİNYALİ OSİLOSKOPTA DOĞRULANDI — önceki C1 kaynaklı bozulma giderildi; ADS1115 doğrulaması henüz yapılmadı
- **Amaç:** RN130024 sekonder sinyalini mevcut 1,65 V bias yapısına taşıyacak analog ön ucun ilk direnç bölücü ve osiloskop gözlemlerini kaydetmek. Bu kayıt Vrms kalibrasyonu veya ADC doğrulaması değildir.

## 1. Donanım ve deney düzeni

- Trafo etiketi: **EL-KOM RN130024**, 2 VA, primer 230 VAC, sekonder 0–12 VAC.
- Sekonderde kullanıcı tarafından bildirilen yüksüz AC ölçümü: **18,3 VAC**. Bu değer nominal 12 VAC etiketinden farklıdır; yük koşulu ve ölçüm noktası bu oturumda yeniden belgelenmediğinden yalnız gözlem olarak tutulur.
- Bölücü dirençleri: **R1 = 100 kΩ**, **R2 = 5,6 kΩ**.
- Kuplaj kondansatörü: **10 µF / 50 V elektrolitik**; C1'in devredeki son bağlantısı henüz doğrulanmadı.
- Mevcut bias kaynağı: 3,3 V beslemeli, nominal orta nokta **1,65 V**. Kullanıcı multimetreyle 1,65 V ölçtüğünü bildirdi.
- Ölçüm cihazı: FNIRSI 2D15P osiloskop ve multimetre.

## 2. Direnç bölücü hesabı

Sekonderin 18,3 VAC olduğu kabul edilirse, ideal ve yüksüz bölücü hesabı:

\[
V_{out}=18.3\times\frac{5.6}{100+5.6}\approx0.970\;V_{RMS}
\]

Bu hesap, trafo sekonderinin gerçek yük altı gerilimini, direnç toleranslarını ve osiloskop giriş etkisini içermez. Dolayısıyla yaklaşık 0,97 Vrms teorik beklentidir; kalibrasyon değeri değildir.

## 3. Gözlenen ölçümler

### 3.1 R2 bağlanmadan önce

Kullanıcı, R1'in trafo sekonder uçlarından birine seri bağlandığını; R1'in boşta kalan ucu ile trafonun diğer sekonder ucu arasında AC ölçümde yaklaşık **3,4–3,5 VAC** gördüğünü bildirdi. Bu, R2 bağlanmadan önceki ayrı ölçüm durumudur.

### 3.2 R1–R2 bölücü kurulduktan sonra, C1 ve bias olmadan

Osiloskop prob ucu R1–R2 birleşim noktasına, GND klipsi trafonun diğer sekonder ucuna bağlandı. Kullanıcının paylaştığı ayrı ekran okumaları:

| Ekran gözlemi | Değer |
|---|---:|
| Vrms | yaklaşık 1,01–1,02 V |
| Vpp | yaklaşık 2,62–2,77 V |
| Frekans | yaklaşık 49,985–49,996 Hz |
| Bir ekrandaki Vmax | +1,33 V |
| Bir ekrandaki Vmin | −1,43 V |
| Bir ekrandaki ortalama | 0 V |

Bu okumalar C1 ve bias eklenmeden yapılan bölücü çıkış gözlemidir. Ekran görüntüleri farklı yakalamalardır; değerler tek bir eşzamanlı kayıt gibi yorumlanmamalıdır. Ölçülen yaklaşık 1,01–1,02 Vrms, 18,3 VAC ve nominal dirençlerle hesaplanan 0,97 Vrms değerinden bir miktar yüksektir. Farkın nedeni henüz araştırılmadı.

### 3.3 Bias kaynağı / biaslı sinyal gözlemi

- Bias orta noktasında multimetre ile **1,65 V DC** ölçüldüğü kullanıcı tarafından bildirildi.
- Bir osiloskop yakalamasında DC coupling açıkken bias üzerine bindirilmiş AC bileşen için yaklaşık **200 mVpp**, **Vmax 1,78 V**, **Vmin 1,55 V**, **ortalama 1,700 V** görüldü.
- Ayrı bir yakalamada yaklaşık **53,64 mVrms**, **176,67 mVpp**, **50 Hz** ve ortalama **3,33 mV** değerleri görüldü. Kullanıcı bu yakalamanın bias bağlantısı olmadan alınmış, farklı bir trafo sinyali ölçüm durumu olduğunu belirtti. Bu değerler biaslı sinyal ölçümüyle birleştirilmemelidir.

## 4. C1 sonrası sinyalin düzeltilmesi

İlk C1 bağlantı denemesinde sinyal bozulması gözlendi. Sonraki bağlantı/düzeltme sonrasında kullanıcı tarafından paylaşılan net FNIRSI osiloskop görüntüsünde sinyalin bozulmadığı görüldü; kullanıcı da sorunun giderildiğini teyit etti.

Bu nedenle önceki bozulma **güncel açık sorun değildir**. İlk bozulma gözlemi deney geçmişi olarak korunur; son osiloskop görüntüsü ise düzeltilmiş durumun kanıtı olarak değerlendirilir. Bu kayda, son görüntüdeki sayısal ekran değerleri mevcut metin dökümünde güvenilir biçimde ayrıştırılamadığı için yeni sayı eklenmemiştir.

C1'li sinyalin osiloskopta düzgün görünmesi, analog ön ucun ADS1115'e bağlandığı veya ADC giriş aralığı/örnekleme/RMS performansının doğrulandığı anlamına gelmez. Bu testler ayrı aşamalardır.

## 5. Güvenlik ve bağlantı sınırları

- Primer tarafı 230 VAC'dir; osiloskop doğrudan primer/şebeke tarafına bağlanmayacaktır.
- FNIRSI'nin bataryalı olması girişlerinin galvanik izolasyonunu kanıtlamaz.
- Osiloskop GND klipsi yalnızca güvenli olduğu doğrulanmış izole sekonder devre referansına bağlanmalıdır.
- Trafo primer/sekonder pin eşlemesi ve fiziksel test düzeneğinin güvenliği doğrulanmadan yeni bağlantı yapılmamalıdır.

## 6. Sonraki deney adımı

1. Breadboard'un mevcut halinin fotoğrafı üzerinden bias, R1, R2, C1 ve trafo sekonder düğümlerini tek tek eşleştir.
2. Enerji vermeden C1'in bağlandığı iki düğümü ve polariteyi doğrula; belirsizlik varsa C1'i devreden ayır.
3. C1 olmadan, aynı prob ve GND referansıyla bölücü çıkış dalgasını tekrar ölç ve ekran ayarlarını kaydet.
4. Bias noktasını DC olarak tekrar doğrula; ardından biaslı AC sinyali DC coupling ile gözle.
5. Ancak bu sinyal kararlı ve bağlantı güvenli ise ADC giriş aralığı, koruma ve kaynak empedansı kontrol edilerek ADS1115'e geç.

## 7. ADS1115 kanal planı — henüz uygulanmadı

Kullanıcı bir sonraki oturum için iki ayrı ADS1115 kullanmayı planladı:
- ADS1115-A: RN130024 sekonderi → analog ölçekleme/bölücü → C1 (bağlantısı doğrulanınca) → mevcut 1,65 V bias → gerilim ADC kanalı.
- ADS1115-B: SCT013-030 → kendi uygun analog giriş/bias düzeni → akım ADC kanalı.

Bu yalnızca planlanan bağlantı ayrımıdır; iki ADS1115 henüz bağlanmadı ve ADC ham verisi alınmadı. İki ayrı ADS1115 kullanmak tek başına eşzamanlı örnekleme garantilemez. İleride aktif güç/PF hesabı düşünülürse iki ADC'nin örnek zamanları ve gerçek Δt ayrıca ölçülmelidir. İlk hedef yalnızca iki kanaldan temiz, kararlı ham sinyal almaktır; güç ve PF hesabı bu adımın kapsamı değildir.

## 8. Sonuç ve karar

- R1=100 kΩ ve R2=5,6 kΩ ile, C1/bias olmadan yaklaşık 1,01–1,02 Vrms ve 50 Hz civarında osiloskop göstergesi elde edildi.
- 18,3 VAC sekonder bildirimiyle teorik bölücü çıkışı yaklaşık 0,97 Vrms'tir; ölçüm-hesap farkı henüz açıklanmadı.
- Bias kaynağında 1,65 V DC gözlemi bildirildi.
- İlk C1 denemesinde görülen sinyal bozulması sonraki düzeltmeyle giderildi; son osiloskop görüntüsünde bozulma görülmedi.
- ADS1115 bağlantısı, Vrms yazılımı, ADC örnekleme ve kalibrasyon yapılmadı.

**Karar:** Osiloskopta sinyalin düzelmiş olduğu doğrulandı. ADC'ye hazır olma kararı ise giriş aralığı, DC ofset, koruma ve örnekleme kontrollerinden sonra verilecek.


## 9. Son biaslı sinyal ekranı ve sonraki direnç deneyi — 2026-12-01 akşam

Kullanıcının paylaştığı son FNIRSI 2D15P görüntüsündeki ekran değerleri:

| Parametre | Ekran değeri |
|---|---:|
| Vrms | **1,69 V** (DC bias dâhil; AC bileşen RMS'i olarak yorumlanmayacak) |
| Ortalama (Avg) | **1,700 V** |
| Vpp | **200,00 mV** |
| Vmax | **1,78 V** |
| Vmin | **1,58 V** |
| Zaman tabanı | **50 ms/div** |
| Örnekleme göstergesi | **312,5 kSa/s** |
| Frekans | Ekranda sayısal değer görünmüyor |

Bu görüntüde biaslı birleşik sinyal düzgün görünmektedir. Vmax/Vmin değerleri 0–3,3 V besleme aralığının içindedir; bu yalnız osiloskopta gözlenen analog seviyeye ilişkin ön kontroldür, ADS1115'in doğru örneklediğini kanıtlamaz. Ortalama 1,700 V olduğundan biasın pratik merkezi 1,65 V civarındadır; ekran ortalaması ile nominal bias birebir aynı kabul edilmemelidir.

### 9.1 R1 direnç seçimi — sonraki oturumun ilk işi

Mevcut düzen R1=100 kΩ seri ve R2=5,6 kΩ olarak kaydedilmiştir. Kullanıcı R1 değerini düşürerek AC genliğini artırmayı değerlendirdi. İlk deneme adayı **R1=33 kΩ**; ölçüm sonucuna göre **22 kΩ** veya evdeki başka uygun direnç değerleri denenebilir. Bu bir sonuç değil, deney planıdır.

Uygulama yöntemi:
1. Önce yalnız R1'i 100 kΩ'dan 33 kΩ'ya değiştir; R2=5,6 kΩ, C1 ve mevcut bias yapısını başlangıçta değiştirme.
2. Aynı osiloskop probu ve aynı ölçüm noktasında Vpp, Vmax, Vmin, Avg ve Vrms değerlerini kaydet.
3. Dalga biçiminde kırpılma/bozulma olup olmadığını gözle.
4. Sonuca göre 22 kΩ veya başka bir direnç değeriyle yeni bir tek-değişken denemesi yap.
5. Direnç seçimini tahminle değil, ölçüm sonuçlarıyla yap.

### 9.2 Tek ADS1115 ile devam kararı

İki ADS1115 kullanma fikri şimdilik ertelendi. Önce tek ADS1115 ile hem gerilim hem akım kanallarının okunup okunamayacağı denenecek. RN gerilim sinyalinin A2–GND girişinde okunması planlanıyor. ADS1115 GND'nin ESP32 GND'ye bağlı olduğu; bias devresi GND'sinin de ESP32 GND'ye bağlanacağı belirtildi. A2'ye taşınacak düğüm, yalnız 1,65 V bias değil, AC sinyalle birleşmiş biaslı sinyal noktasıdır. Bu bağlantı henüz yapılmadı.

Fiziksel bağlantı öncesinde Codex kodundaki ADS1115 MUX/kanal ve PGA yapılandırması incelenecek. Tek ADS1115'in kanalları eşzamanlı örneklemediği unutulmayacak; ilk hedef yalnız ham sinyalin kararlı okunmasıdır. PF/aktif güç hesabı bu adımın kapsamında değildir.

**Durum:** Son biaslı sinyal osiloskopta gözlendi; R1 optimizasyonu ve ADS1115 ham örnekleme deneyi henüz yapılmadı.


## 10. R1=33 kΩ denemesi — 2026-12-02

Kullanıcının 33 kΩ R1 ile paylaştığı FNIRSI 2D15P osiloskop görüntüsünden okunan değerler:

| Parametre | Ekran değeri |
|---|---:|
| Vrms | **1,71 V** (DC bias dâhil; AC bileşen RMS'i değildir) |
| Ortalama (Avg) | **1,73 V** |
| Vpp | **566,67 mV** |
| Vmax | **1,97 V** |
| Vmin | **1,40 V** |
| Frekans | Ekranda sayısal değer görünmüyor |

Önceki R1=100 kΩ yakalamasında Vpp=200,00 mV idi. Ekran okumalarına göre 33 kΩ denemesinde Vpp yaklaşık **2,83 kat** artmıştır (566,67/200). 33 kΩ denemesinde gözlenen tepe değerleri 0–3,3 V aralığındadır. Görüntüde belirgin kırpılma seçilmiyor; ancak bu yalnız osiloskop ön gözlemidir ve ADC doğrulaması değildir. Avg=1,73 V, önceki 1,700 V ortalamadan biraz farklıdır; bias seviyesi sabit ve tam 1,65 V kabul edilmemelidir.

**Deney durumu:** 33 kΩ ile genlik artışı gözlendi. 22 kΩ denemesi henüz yapılmadı. Sonraki direnç kararı yeni ölçüme göre verilecek; aynı ölçüm noktası ve mümkün olduğunca aynı osiloskop ayarları korunacak. ADS1115'e bağlantı/ham örnekleme henüz yapılmadı.
