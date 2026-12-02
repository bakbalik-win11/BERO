# FNIRSI osiloskop + ESP32/ADS1115 sabit yük ölçüm karşılaştırması

- **Modül:** MOD2 — Masaüstü Geliştirme Laboratuvarı
- **Görev:** MOD2-GRV002 ile ilişkili ölçüm zinciri doğrulama deneyi
- **Tarih:** 2026-12-02
- **Durum:** Deney planı kaydedildi; fiziksel deney yapılmadı.
- **Amaç:** Sabit ve kararlı bir yükte FNIRSI 2D15P osiloskop gözlemleri ile ESP32 + ADS1115 ham örneklerinden hesaplanan değerleri aynı koşulda karşılaştırmak. Bağımsız UT61E+ ölçümleri yardımcı referans olarak eklenebilir.
- **Kapsam:** Bu kayıt deney planıdır; ölçüm sonucu, kalibrasyon başarısı veya cihazlar arası uyum iddiası içermez.

## 1. Deney sorusu

Aynı sabit yük ve aynı güvenli düşük gerilim ölçüm noktasında gözlenen dalga/genlik ile ESP32 + ADS1115 ham örneklerinden elde edilen RMS ve zamanlama değerleri ne ölçüde uyuşuyor? Fark varsa analog ön uç, prob/ölçüm bağlantısı, ADC örnekleme ve yazılım hesabı etkileri ayrıştırılabiliyor mu?

## 2. Kullanılacak donanım

- FNIRSI 2D15P — osiloskop; dalga biçimi, Vpp, tepe değerleri, frekans ve cihazın RMS göstergesi.
- ESP32-D2 + ADS1115 — ham ADC örnekleri, örnek sayısı, gerçek okuma aralıkları ve hesaplanan RMS.
- UNI-T UT61E+ — aynı uygun düşük gerilim noktasında AC mV/V karşılaştırması; cihazın bant genişliği ve AC ölçüm şartları ayrıca dikkate alınır.
- Sabit yük — deney öncesi kimliği, nominal değeri ve bağlantı düzeni kaydedilecek.
- İlgili izole/akım algılama analog ön ucu — kullanılan devre ve direnç değerleri deney kaydına yazılacak.

## 3. Bağlantı ve güvenlik

- İlk karşılaştırma RN130024 transformatörünün **izole sekonderi** veya başka bir doğrulanmış güvenli düşük gerilim sinyali üzerinde yapılır. Şebeke primeri üzerinde doğrudan osiloskop probu ile ölçüm yapılmaz.
- RN130024 primer/sekonder izolasyonu, fiziksel pin eşlemesi ve analog ön uç bağlantıları deneyden önce doğrulanır.
- FNIRSI probunun ground klipsi yalnızca güvenli düşük gerilim devresinin doğrulanmış referans noktasına bağlanır. Osiloskop ground'u koruma toprağına bağlı olabileceğinden, devrenin diğer noktalarına veya şebeke tarafına gelişigüzel bağlanmaz.
- İki cihazın aynı noktayı ölçmesi için ortak referansın uygunluğu kontrol edilir; bağlantı cihazlar arasında istenmeyen kısa devre veya ground döngüsü oluşturmamalıdır.
- SCT013 akım çıkışı karşılaştırılacaksa sekonder yük/terminasyon koşulu ve ölçüm topolojisi ayrıca doğrulanır; CT sekonderi açık devre bırakılmaz.
- Güvenlik/izolasyon doğrulanamıyorsa deney durdurulur. Bu plan, şebeke üzerinde ölçüm bağlantısı talimatı değildir.

## 4. Deney yöntemi

1. Sabit yükün kimliğini, nominal gücünü ve bağlantı durumunu kaydet.
2. Yükü çalıştır; ilk geçiş/ısınma bölümünü settling olarak ayır.
3. Yük değişmeden kararlı plato oluştuğunda aynı zaman aralığında FNIRSI, UT61E+ (uygunsa) ve ESP32 kayıtlarını al.
4. FNIRSI'de prob oranı, coupling, timebase, volts/div, trigger, bant genişliği/filtre ayarları ve ekranda görülen Vpp, Vmax, Vmin, frekans ve RMS değerlerini kaydet.
5. ESP32 tarafında ham örnekleri veya yeniden hesaplamaya yetecek logu; örnek sayısı N, pencere süresi, gerçek örnek aralıkları (dt), ADC PGA/MUX, ham RMS ve ölçeklenmiş RMS ile birlikte kaydet.
6. UT61E+ ölçümünde AC/DC modu, kademe, çözünürlük ve ölçüm noktasını kaydet.
7. Aynı koşulda en az 120 ardışık ESP32 penceresi hedefle. Osiloskop ve multimetre ekran değerleri için ölçüm zaman damgalarını ayrıca yaz.
8. Ölçüm sırasında yük, bağlantı, prob yeri veya kazanç değişirse önceki pencere kapatılır; yeni koşul ayrı etiketlenir.

## 5. Kaydedilecek alanlar

| Grup | Alanlar |
|---|---|
| Deney kimliği | test_id, tarih-saat, yük kimliği, nominal güç, çalışma durumu |
| FNIRSI | prob oranı, coupling, timebase, volts/div, trigger, Vpp, Vmax, Vmin, Vrms, frekans |
| UT61E+ | ölçüm noktası, AC/DC, kademe, gösterge değeri, çözünürlük |
| ESP32/ADS1115 | N, pencere süresi, dt min/medyan/max, SPS, PGA, MUX, ham örnek/RMS, ölçekli RMS |
| Kalite | I2C hata, timeout, clipping, geçersiz pencere, settling/steady etiketi |
| Yorum | fark yüzdesi, olası kaynak, sınırlama, karar |

## 6. Analiz

- Aynı fiziksel büyüklük ve aynı ölçüm noktası karşılaştırılır; osiloskop Vpp değeri RMS ile doğrudan kıyaslanmaz.
- Sinüzoidal dalgada, DC ofset ve dalga bozulması yoksa (V_{RMS}=V_{pp}/(2\sqrt{2})) teorik kontrolü yapılabilir. Dalga sinüzoidal değilse bu dönüşüm kullanılmaz; örneklerden RMS hesaplanır.
- Osiloskopun RMS ölçümünün AC-only veya AC+DC niteliği ve ölçüm penceresi not edilir. ESP32 RMS hesabıyla aynı tanım kullanılmadan sonuçlar birebir kıyaslanmaz.
- ESP32 ham örnekleri üzerinden RMS yeniden hesaplanır; cihazın yayımladığı RMS ile ayrı karşılaştırılır.
- Hata yüzdesi, ortalama/medyan, standart sapma veya MAD, geçerli pencere oranı, clipping ve örnekleme aralığı birlikte raporlanır.
- FNIRSI ekranındaki tek bir dalga görüntüsü, ADC'nin aynı dalgayı yeterli örnekleme hızıyla yakaladığını kanıtlamaz. Örnekleme hızı ve aliasing sınırları ayrıca değerlendirilir.

## 7. Beklenen çıktı

- Aynı sabit yükte osiloskop ve ESP32 ölçüm karşılaştırma tablosu.
- Dalga görüntüsü ve cihaz ayarlarının kanıt görselleri.
- Ham ESP32 örnek/log dosyası.
- RMS farkı ve saçılma analizi.
- Ölçüm zincirinde olası hata kaynağına ilişkin gerekçeli yorum.
- Sonuç: başarılı, başarısız veya sonuçsuz; kabul edilmeyen noktalar açıkça listelenir.

## 8. Sınırlamalar ve karar kapısı

- FNIRSI 2D15P'nin ekran RMS değeri tek başına izlenebilir kalibrasyon standardı değildir.
- UT61E+ ve FNIRSI ölçüm bant genişliği, crest factor, AC coupling ve gerçek RMS özellikleri ilgili cihaz kılavuzu/ölçüm koşullarıyla doğrulanmalıdır.
- ADS1115 kanalları sırayla taranıyorsa bu deney tek kanal dalga/RMS karşılaştırmasıyla başlatılır; eşzamanlı V-I veya aktif güç doğrulaması olarak yorumlanmaz.
- Bu deney, BERO'nun harmonik analizi veya şebeke güvenlik cihazı olduğu iddiasını oluşturmaz.
- Sonuçlar alınmadan hiçbir kalibrasyon katsayısı, K(x), LUT10, filtre veya ana ölçüm yolu değiştirilmez.

**Mevcut durum:** Yalnızca deney planı depoya kaydedilmiştir. Kod, firmware, bağlantı, derleme, fiziksel test veya ölçüm sonucu bu kayıtla tamamlanmış sayılmaz.
