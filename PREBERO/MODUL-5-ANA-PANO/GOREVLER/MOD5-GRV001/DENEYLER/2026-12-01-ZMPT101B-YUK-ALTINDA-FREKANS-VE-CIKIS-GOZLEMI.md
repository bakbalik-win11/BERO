# MOD5-GRV001 — ZMPT101B yük altında frekans ve çıkış gözlemi

- **Tarih:** 2026-12-01
- **Görev:** MOD5-GRV001 — BERO Enerji Ölçer
- **Kayıt türü:** Kullanıcı tarafından paylaşılan osiloskop gözlemleri / ön değerlendirme
- **Durum:** Gözlem kaydedildi; sensör, ADC veya ölçüm zinciri doğrulaması değildir.
- **Kaynak:** Bu oturumda paylaşılan FNIRSI 2D15P ekran fotoğrafları ve kullanıcı açıklamaları.

## 1. Deney bağlamı

Önceki MOD5 karar kaydında ZMPT101B'nin ilk gerilim ölçüm yolunda kullanılmaması, çıkışın güvenilir biçimde karakterize edilememiş olmasına dayanıyordu. Bu oturumda sensörün osiloskopa doğrudan bağlı olduğu, arada yazılımsal formül/katsayı uygulanmadığı kullanıcı tarafından belirtildi. Prob ve kanal ölçek ayarları fotoğraflarda her yakalama için aynı görünmeyebilir; bazı ekranlarda CH1 X1 ve 10–20 mV/div aralığı okunuyor. Bu nedenle ekrandaki genlikler, probun gerçek zayıflatma/kanal ayarı kesin teyit edilmeden mutlak sensör çıkışına çevrilmemelidir.

Kullanıcı ayrıca her iki prob/kanal ayarının 1X olduğunu belirtti. Bu ifade deney notuna kullanıcı teyidi olarak alınmıştır; osiloskop kanal menüsü ile prob üzerindeki fiziksel anahtarın her fotoğrafta aynı olduğu ayrıca doğrulanmış değildir.

## 2. Ekranlardan okunabilen gözlemler

Aşağıdaki değerler fotoğraflardaki FNIRSI otomatik ölçüm alanlarından okunmuştur. Fotoğraf perspektifi ve ekran çözünürlüğü nedeniyle yaklaşık değerlerdir.

| Gözlem / kullanıcı yük notu | Frekans ekranı | Vpp | Vrms | Not |
|---|---:|---:|---:|---|
| Sinüzoidal dalga, önceki yakalama | 49.986 Hz | 28.00 mV | 9.71 mV | Dalga üzerinde periyot başlarında dar sivri izler görülüyor |
| Benzer kararlı yakalama | 50.024 Hz | 28.00 mV | 9.74 mV | Yaklaşık 50 Hz; tekrarlanabilir sinüs görünümü |
| 57 W olarak not edilen yük gözlemi | 50.039 Hz (ekran üstünde 50.039; alt ölçüm 50.04 Hz) | 28.67 mV | 10.02 mV | Yaklaşık sinüzoidal dalga, periyot başlangıçlarında küçük bozulmalar |
| 57 W olarak not edilen başka yakalama | 50.024 Hz | 28.00 mV | 9.74 mV | Önceki 57 W gözlemiyle aynı mertebe |
| 100 W civarı yük gözlemi | 50.226 Hz | yaklaşık 50 mV | yaklaşık 17.5 mV | Fotoğraftaki sayısal alanlar tam net değil; kullanıcı 100 W olarak not etti |
| 157 W olarak not edilen yük gözlemi | 50.057 Hz | 76.67 mV | 27.36 mV | Sinüzoidal dalga; periyot geçişlerinde dar sivri izler |
| 157 W olarak not edilen tekrar | 50.042 Hz | 76.00 mV | 27.34 mV | Bir önceki yakalamaya yakın genlik ve RMS |
| Boşta | Frekans göstergesi 2.4414 MHz | 6.33 mV | 0.47 mV | Dalga esasen düşük seviyeli gürültü/iz; bu frekans 50 Hz ölçümü olarak kabul edilmez |

**Önemli:** 57 W / 100 W / 157 W etiketleri kullanıcı tarafından verilen yük notlarıdır. Fotoğraflar arasında tüm yük ve cihaz ayarlarının değişmeden kaldığına dair bağımsız bir kayıt bulunmadığından, bu tablo kalibrasyon eğrisi veya doğrusal transfer fonksiyonu olarak yorumlanamaz.

## 3. Dalga biçimi yorumu

- Önceki oturumdaki kararsız frekans otomatik okumalarına kıyasla bu oturumda birçok yakalamada yaklaşık **49.986–50.057 Hz** civarında kararlı ve sinüzoidal dalga gözlendi.
- 100 W olarak not edilen yakalamada otomatik frekans **50.226 Hz** gösterdi; kullanıcı 100 W altında frekans göstergesinin daha oynak olduğunu, daha sonra ölçümün sabitlendiğini belirtti. Tek bir ekran değeri şebeke frekansının değiştiğini kanıtlamaz.
- 157 W olarak not edilen iki yakalamada yaklaşık **76 mVpp ve 27.3 mVrms** değerleri birbirine yakındır.
- 57 W olarak not edilen yakalamalarda yaklaşık **28–28.7 mVpp ve 9.7–10.0 mVrms** değerleri görülmüştür.
- Boşta yakalamada yaklaşık **0.47 mVrms / 6.33 mVpp** görülmesi, sensör/ölçüm düzeninin boşta gürültü tabanının yük altındaki sinyale göre belirgin biçimde düşük olduğunu düşündürür. Ekrandaki 2.4414 MHz otomatik frekans değeri, boşta gürültü için anlamlı şebeke frekansı değildir.
- Bazı dalga geçişlerinde dar sivri izler hâlâ görülmektedir. Bunların sensör iç devresi, bağlantı, prob teması, ortak referans veya osiloskop tetikleme/örnekleme etkisinden hangisi olduğu bu görüntülerle belirlenemez.

## 4. ADS1115 / MCP / ADC başarısızlığına ilişkin hipotez

Kullanıcı, önceki ADS1115 diferansiyel ölçüm denemelerinde ve MCP/başka ADC denemelerinde beklenen sonuca ulaşılamamasının olası nedeninin frekans kararsızlığı olabileceğini belirtti.

Bu, şu aşamada **kanıtlanmış neden değil, test edilmesi gereken hipotezdir**. Bu oturumda FNIRSI üzerinde yaklaşık 50 Hz'lik sinyalin bazı yüklerde oldukça kararlı yakalanması, “sensör çıkışı sürekli kararsız frekansta” şeklindeki genel açıklamayı desteklemiyor. ADC tarafındaki başarısızlığın olası nedenleri arasında örnekleme hızı, örnekleme zamanlaması, giriş aralığı/PGA, bias ve ortak referans, sinyal genliği, MUX geçişleri ve yazılımın pencereleme/hesaplama yöntemi de bulunur.

Özellikle ADS1115, 860 SPS en yüksek veri hızında dahi 50 Hz sinyal için periyot başına yaklaşık 17.2 örnek sağlayabilir; gerçek efektif örnek sayısı, konfigürasyon ve okuma zamanlamasıyla ölçülmelidir. Çoklayıcılı kanallar eşzamanlı örneklenmez. Frekansın 50 Hz olması tek başına Vrms ölçümünü engellemez; yeterli örnekleme ve doğru RMS hesabı gerekir. Aktif güç/PF için gerilim-akım örneklerinin zaman eşlemesi ayrıca önemlidir.

## 5. Sonuç ve karar durumu

1. Bu oturumdaki ekranlar, ZMPT101B çıkışında yük altında yaklaşık 50 Hz sinüzoidal bileşenin gözlenebildiğini gösteriyor.
2. 57 W ve 157 W notlu yakalamalarda aynı ayarlar altında genliğin yükle arttığı izlenimi vardır; ancak fotoğraf tabanlı ve tam kontrol edilmemiş bu gözlemler kalibrasyon veya kesin doğrusal ilişki değildir.
3. Boşta sinyal seviyesi düşüktür; otomatik frekans ölçümü boşta anlamlı değildir.
4. Önceki MOD5 kararını tek başına tersine çevirmek için henüz yeterli kanıt yoktur. ZMPT101B arızalı ilan edilmemiştir; MOD5 ilk Vrms yolunda RN130024 tercih kararı şimdilik korunur.
5. Bu sonuçlar MOD2-GRV002'deki ZMPT/ADS1115 araştırmasının yeniden değerlendirilmesi için de yararlı gözlem girdisidir; ancak MOD2 kodu veya kalibrasyon katsayıları bu raporla değiştirilmez.

## 6. Sonraki kontrollü doğrulama

- Aynı yükte, aynı osiloskop kanal ölçeği, prob zayıflatma ayarı, bağlantı ve trigger koşulları korunarak boşta / 57 W / 100 W / 157 W ölçümlerini tekrar et.
- Her adımda gerçek yük gücünü bağımsız wattmetre/PZEM ile kaydet; yükün yalnız nominal etiket gücünü ölçülmüş güç gibi kullanma.
- Osiloskopta frekansı otomatik ölçüm yanında iki ardışık sıfır geçişi arasındaki süreyle kontrol et.
- Vpp, Vrms, Vmax, Vmin ve ortalama değerleri birlikte kaydet; ekran görüntüsüyle birlikte osiloskop ayarlarını da not et.
- ADC doğrulamasında önce tek kanal ve sabit 50 Hz sinyal kullan; ham örnekleri, örnek zaman damgalarını/Δt, örnek sayısını, min/max, ortalama ve hesaplanan RMS değerini kaydet. Daha sonra ADC sonucunu osiloskop ve DMM ile karşılaştır.
- Gerilim ve akım kanallarını aynı anda örnekleme gerektiren PF/aktif güç testi, her kanalın tek başına ölçüm zinciri doğrulanmadan yapılmamalıdır.

**Güvenlik:** Şebeke bağlantılı sensör ve test düzeneğinde nötrü/fazı sökerek deney yapma. FNIRSI'nin bataryalı olması girişlerin veya kanalların galvanik izolasyonunu kanıtlamaz. Osiloskop ground klipsi şebeke fazına/nötrüne veya izolasyonu doğrulanmamış primer devreye bağlanmamalıdır. Açıkta şebeke iletkeni bırakılmamalıdır.
