# FNIRSI 2D15P — Osiloskop / multimetre / DDS sinyal jeneratörü

**Kayıt tarihi:** 2026-12-16  
**Durum:** Kullanıcının mevcut donanımı olarak envantere kaydedildi.  
**Kullanım alanı:** BERO / PREBERO masaüstü ölçüm laboratuvarı.

## Cihazın rolü

FNIRSI 2D15P, iki kanallı dijital osiloskop, True RMS multimetre ve DDS sinyal jeneratörünü tek cihazda birleştiren taşınabilir ölçüm cihazıdır.

PREBERO çalışmalarında özellikle:
- SCT013 ve diğer sensörlerin ADC'ye bağlanmadan önce ham analog çıkışlarının gözlenmesi,
- iki analog sinyalin aynı ekranda ve ortak zaman tabanında karşılaştırılması,
- dalga şekli, genlik, tepe değer, frekans, gürültü ve görünür faz/zaman ilişkisinin incelenmesi,
- ADS1115 / MCP3208 / ESP32 okumalarının bağımsız analog gözlemle karşılaştırılması,
- gerektiğinde düşük gerilimli test sinyali üretilmesi

için kullanılacaktır.

**Önemli ayrım:** İki kanalın aynı ekranda görüntülenmesi, cihazın iki kanalı aynı anda örnekleyip aynı zaman tabanında gösterebilmesini sağlar; bu, ADS1115'in MUX üzerinden ardışık kanal örneklemesiyle aynı mimari değildir. Kanal bazında gerçek örnekleme davranışı ve zamanlama hassasiyeti deneyde ayrıca doğrulanmalıdır.

## Üretici tarafından yayımlanan teknik özellikler

| Özellik | Üretici ürün sayfasındaki değer |
|---|---|
| Osiloskop kanal sayısı | 2 kanal |
| Analog bant genişliği | Tek kanal 100 MHz; çift kanal kullanımında 50 MHz |
| Örnekleme hızı | 500 MSa/s olarak ilan edilmiştir |
| Bellek derinliği | 10K / 100K / 1M |
| Giriş empedansı | 1 MΩ |
| Zaman tabanı | 5 ns – 50 s |
| Dikey hassasiyet | 10 mV/div – 10 V/div |
| Kuplaj | AC / DC |
| Tetikleme | Auto / Normal / Single; yükselen / düşen / her iki kenar |
| Dalga şekli görüntüleme | Nokta, vektör, renk sıcaklığı; persistence |
| Matematik | Gerçek zamanlı matematik işlemleri |
| Multimetre | 19.999 count (4½ digit), True RMS |
| DDS jeneratör | 1 kanal, 0–10 MHz; 0.1–3.0 Vpp; görev oranı ayarı |
| Ekran | 4.3 inç dokunmatik |
| Batarya | 5000 mAh, USB-C şarj |

Üretici ürün sayfası: https://www.fnirsi.com/products/2d15p

## BERO deneylerinde kullanım ve kayıt kuralları

1. Her osiloskop gözleminde CH1/CH2 prob oranı, AC/DC kuplaj, V/div, time/div, tetikleme ayarı ve bağlantı noktaları kaydedilir.
2. İki kanalın karşılaştırıldığı deneylerde aynı zaman tabanı kullanılır; kanal gecikmesi/faz ilişkisi cihaz ayarları ve prob gecikmesi dikkate alınarak yorumlanır.
3. Osiloskop ekranından alınan gözlem, tek başına kalibrasyon standardı veya hassas RMS referansı kabul edilmez. Gerekli olduğunda UT61E+, UT33D+, UT200B+ ve PZEM gibi bağımsız ölçüm araçlarıyla çapraz kontrol yapılır.
4. ADC'ye bağlamadan önce ham sensör çıkışı osiloskop ve uygun DMM ile incelenebilir. Ardından aynı sinyal ADC ham verisiyle karşılaştırılır.
5. DDS jeneratörünün 0.1–3.0 Vpp aralığı ve dalga şekilleri test amacıyla kullanılabilir. Cihazın bağımsız DC offset üretebildiği doğrulanmış kabul edilmez; offset gerekiyorsa harici bias devresi ayrıca tasarlanıp ölçülür.
6. Üretici tarafından belirtilen 500 MSa/s değerinin her iki kanal açıkken kanal başına nasıl uygulandığı varsayılmaz. Hassas zamanlama deneylerinde kullanım kılavuzu ve cihaz davranışıyla doğrulanır.

## Güvenlik

- Bataryalı çalışması, osiloskop girişlerinin galvanik olarak izole olduğu anlamına gelmez.
- USB, şarj cihazı, bilgisayar veya başka kablo bağlantıları cihazın elektriksel referansını değiştirebilir.
- Osiloskop probunun GND klipsi, devrenin şebekeye göre izolasyonu ve referans noktası doğrulanmadan hiçbir noktaya bağlanmaz.
- Doğrudan şebeke fazı/nötrü üzerinde ölçüm yapılmaz. Şebeke bağlantılı deneylerde uygun izolasyon, diferansiyel prob ve ölçüm kategorisi gereklilikleri yetkin kişi tarafından ayrıca değerlendirilir.
- Üreticinin prob ve giriş gerilimi sınırları, probun x1/x10 konumu ve gerçek CAT uygunluğu birlikte kontrol edilir. Ürün sayfasındaki x10 probla 800 V ifadesi tek başına şebeke ölçümü için güvenli bağlantı yöntemi değildir.

## Kaynaklar

- FNIRSI resmi ürün sayfası: https://www.fnirsi.com/products/2d15p
- FNIRSI 2D15P kullanım kılavuzu (ürün sayfasındaki Manuals & Firmwares alanından erişim).
- Önceki BERO kayıtları: PREBERO görevlerinde ve 2026-12-05 tarihli SCT/trafo dalga şekli gözlem raporlarında cihaz kullanımı ve deney bağlamı zaten yer almaktadır.

## Kayıt sınırı

Bu dosya cihazın modelini, üretici tarafından ilan edilen özelliklerini ve BERO içindeki kullanım amacını tanımlar. Belirli bir cihazın kalibrasyon durumu, kanal-kanal zamanlama hatası, gerçek örnekleme hızı veya ölçüm belirsizliği henüz bu kayıtla doğrulanmış sayılmaz.
