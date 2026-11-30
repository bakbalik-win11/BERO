# MOD5-GRV001 — FNIRSI iki kanallı osiloskop deney planı V1.0

- **Tarih:** 2026-11-30
- **Durum:** PLAN — fiziksel deney yapılmadı; bağlantılar henüz onaylanmadı.
- **Amaç:** Osiloskop kullanımını kontrollü biçimde öğrenmek; RN130024 sekonder gerilim sinyali ile SCT013 akım sinyalini iki kanalda aynı anda gözlemlemek; yük davranışını, faz ilişkisini ve dalga biçimi bozulmasını incelemek.
- **Cihaz:** FNIRSI 2D15P (mevcut cihaz; prob, giriş aralığı, kanal referansı ve kullanım kılavuzu doğrulanacak).

## 1. Donanım kimliği — güncel fiziksel kanıt

Kullanıcının 2026-11-30 tarihinde paylaştığı trafo etiketi fotoğrafında şu bilgiler okunuyor:

- Üretici: EL-KOM
- Model: **RN130024**
- Çekirdek: EI30/15.5
- Güç: **2 VA**
- Primer: 230 VAC, 50/60 Hz
- Sekonder: 0–12 VAC
- Sınıf: Ta60°C/B

Bu fotoğraf, daha önce mimari notlarında geçen RN130424 / 20 VA belirsizliğini düzeltir. Satın alınan fiziksel parçanın etiketi RN130024 / 2 VA / 0–12 VAC olarak kaydedilecektir. Ürün sayfasındaki kod farkı ayrıca sipariş/ürün etiketiyle teyit edilebilir; devre hesabında fiziksel etiket esas alınır.

2 VA trafo bu deneyde yük beslemek için değil, şebeke geriliminin izole edilmiş düşük gerilimli temsilini üretmek ve dalga biçimini gözlemlemek için kullanılacaktır. Ölçüm girişinin trafoya bindirdiği yük düşük tutulacaktır.

## 2. Deney aşamaları

### Aşama A — Yalnız gerilim kanalı
- RN130024 sekonderi, yalnızca uygun ve doğrulanmış düşük gerilim bağlantı düzeni üzerinden CH1'e uygulanır.
- Önce cihazın temel kullanımı öğrenilir: prob katsayısı, AC/DC coupling, Volt/div, Time/div, trigger source, trigger level ve edge seçimi.
- Hedef, 50 Hz civarındaki sinyalin ekranda kararlı ve tekrarlanabilir görünmesidir.
- Vpp, tepe değer, RMS (cihazın bu işlevi varsa) ve frekans ölçümleri not edilir.
- Ekranda dalganın kayması veya tetiklenememesi durumunda sensör hatası varsayılmaz; önce trigger ve prob ayarları sistematik kontrol edilir.

### Aşama B — Yalnız akım kanalı
- SCT013-030 (30 A / 1 V) çıkışı, modelin dahili burden içerdiği ve harici burden gerektirmediği bilgisi korunarak incelenir.
- Önce bilinen ve kontrollü bir yükle, tercihen 100 W akkor lamba ile başlanması planlanır.
- Akım sinyalinin genliği, gürültüsü, DC offset'i, tekrarlanabilirliği ve dalga biçimi kaydedilir.
- Düşük akımda sinyal temiz görünmüyorsa SCT'nin bozuk olduğu sonucuna hemen varılmaz; sensör çıkışı, bağlantı, osiloskop giriş empedansı/kuplajı, prob katsayısı ve cihaz gürültüsü ayrı ayrı incelenir.

### Aşama C — İki kanal birlikte
- CH1: RN130024 sekonder gerilim sinyali.
- CH2: SCT013 akım sinyali.
- İki sinyal aynı yük altında aynı zaman tabanında gözlenir.
- Sıfır geçişleri, temel bileşenlerin faz ilişkisi, akımın dalga biçimi ve harmonik/bozulma görünümü incelenir.
- Yükler kontrollü biçimde değiştirilerek (önce akkor, daha sonra LED sürücü ve fan gibi) her yükün dalga biçimi ayrı kaydedilir.
- İki kanalın ortak ground yapısı, prob toprakları ve sensör çıkış referansları önceden doğrulanmadan bağlantı yapılmaz. İki ground klipsi farklı referanslara bağlanmaz.

## 3. PF ile ilişki

Osiloskopta iki dalgayı görmek PF araştırmasının görsel ve teşhis aşamasıdır; tek başına ekrandaki faz farkı gerçek PF sonucu değildir.

- Temel bileşen faz farkından displacement factor / cosφ değerlendirilebilir.
- Bozulmuş akım dalgasında gerçek güç faktörü için eşzamanlı örneklerden:
  - P = mean(v[n] × i[n])
  - Vrms = sqrt(mean(v[n]²))
  - Irms = sqrt(mean(i[n]²))
  - True PF = P / (Vrms × Irms)
- FNIRSI ekranından gözle okunan zaman farkı, hassas PF hesabı için tek başına yeterli veri değildir. Sayısal hesap için yeterli zaman çözünürlüğü ve örnek verisi gerekir.
- Bu deney planı PF hesaplama firmware'ini veya kalibrasyonunu başlatmaz; önce sinyallerin güvenilir gözlemi ve ölçüm zincirinin anlaşılması hedeflenir.

## 4. Güvenlik kapısı

- Şebeke primeri osiloskop probuna veya FNIRSI girişine doğrudan bağlanmaz.
- Trafo sekonderinin galvanik izolasyonu, fiziksel bağlantıları, cihaz/prob giriş sınırları ve FNIRSI kanal ground topolojisi doğrulanmadan bağlantı kurulmaz.
- Bataryalı osiloskop olması tek başına kanal girişlerinin birbirinden veya earth ground'dan izole olduğunu kanıtlamaz.
- SCT013 çıkışının elektriksel referansı ve çıkış bağlantısı da osiloskop bağlantısından önce doğrulanır.
- İki kanalın ground uçları ortaksa iki ayrı devre referansını kısa devre ettirebilecek bağlantı yapılmaz.
- İlk deneyler yalnızca doğrulanmış düşük gerilimli, izole sekonder ve uygun test düzeniyle yapılır.

## 5. Deney kayıt şablonu

Her denemede aşağıdakiler kaydedilir:
- Tarih/saat, yük türü ve etiket gücü
- Trafo fiziksel kimliği ve sekonder bağlantısı
- SCT modeli ve iletkenin sensör içinden geçiş yönü
- FNIRSI prob modeli/katsayısı, CH1/CH2 coupling ve Volt/div
- Time/div, trigger kaynağı/türü/seviyesi
- Frekans, Vpp, tepe değer, RMS (varsa), akım dalga genliği
- Dalga kararlılığı, gürültü, offset ve gözlenen bozulmalar
- Faz/zaman farkı gözlemi (yalnızca ölçüm koşulları belirtilerek)
- Ekran görüntüsü ve ham ölçüm notları
- Sonuç: başarılı / başarısız / sonuçsuz; yorum ve sınırlamalar

## 6. Başarı ölçütleri

1. RN130024 sekonder dalgası FNIRSI'de kararlı biçimde görüntülenir.
2. SCT013 çıkışı bilinen yükte tekrarlanabilir biçimde görüntülenir.
3. İki kanal birlikte güvenli bağlantıyla görüntülenir ve trigger kararlılığı sağlanır.
4. Yük değişimlerinin akım dalgasına etkisi ayırt edilebilir.
5. Görsel faz incelemesinin sınırları ile gerçek PF hesaplamasının veri gereksinimleri birbirinden ayrılır.

Bu belge bir deney planıdır. Henüz dalga görüntüsü, ölçüm logu, faz sonucu veya PF sonucu elde edilmemiştir.
