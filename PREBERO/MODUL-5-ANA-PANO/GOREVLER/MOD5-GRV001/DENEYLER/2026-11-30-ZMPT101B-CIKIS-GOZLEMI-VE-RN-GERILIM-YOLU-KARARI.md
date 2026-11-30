# MOD5-GRV001 — ZMPT101B çıkış gözlemi ve RN trafo gerilim yolu kararı

- **Tarih:** 2026-11-30
- **Görev:** MOD5-GRV001 — BERO Enerji Ölçer
- **Kayıt türü:** Donanım gözlem / mimari karar gerekçesi
- **Durum:** ZMPT101B, MOD5 ilk gerilim ölçüm yolunda kullanılmayacak. RN130024 trafo tabanlı yol tasarım ve doğrulama adayıdır; henüz kurulmuş veya doğrulanmış değildir.
- **Kanıt:** Kullanıcının 2026-11-30 tarihinde paylaştığı üç FNIRSI 2D15P ekran fotoğrafı ve bağlantı teyidi.

## 1. Kararın kapsamı

Bu karar yalnızca **MOD5-GRV001'in ilk gerilim ölçüm yolu** içindir. MOD5'te ilk hedef, RN130024 trafosunun izole sekonderinden güvenli bir analog ön uç aracılığıyla ADC'ye taşınan sinyalle Vrms üretmektir.

ZMPT101B modülü MOD5 ilk ölçüm zincirinde kullanılmayacaktır. Bu karar ZMPT101B'nin bozuk/arıza olduğu veya her koşulda kullanılamayacağı anlamına gelmez. Modülün MOD2-GRV002 içindeki tarihsel deneyleri, kodu, verileri ve açık işleri korunur; MOD2 görevi bu kayıtla kapatılmaz veya değiştirilmez.

## 2. ZMPT101B neden ilk MOD5 yolunda kullanılmıyor?

2026-11-30 tarihli osiloskop gözlemlerinde:

- OUT-GND arasında ölçüm yapıldığı kullanıcı tarafından teyit edildi.
- Kullanıcı probun 10X konumunu ve 10X ayarını bildirdi.
- Ekranlarda yaklaşık **1,83–2,00 Vpp** aralığında değerler görüldü.
- Görüntülerde sinüzoidal bileşen üzerinde tekrarlayan dar pozitif darbeler/spike benzeri şekiller gözlendi.
- Otomatik frekans göstergesi farklı yakalamalarda yaklaşık **26,095 Hz, 52,620 Hz ve 66,560 Hz** gösterdi. Bu değerler 50 Hz şebeke frekansını doğrulamıyor; dalga üzerindeki darbeler, trigger/otomatik ölçüm yöntemi veya kurulum etkisi olasılıkları ayrıştırılmadı.
- Görüntülerde RMS göstergeleri de tutarlı ve izlenebilir bir kalibrasyonla doğrulanmış değildir. Özellikle ilk fotoğraftaki RMS birimi/okuması net değildir.

Bu gözlemler ZMPT101B'nin çıkış genliğini ve dalga biçimini şu anki düzenekte güvenilir biçimde karakterize edemediğimizi gösterir. Ancak tek başına modül arızasını, spike'ların kesin kaynağını veya şebeke frekansının değiştiğini kanıtlamaz.

MOD5'in ilk aşamasında ek trimpot ayarı, modülün analog katı ve çıkış davranışını çözmeye zaman ayırmak yerine, fiziksel etiketi bilinen izolasyon trafosunun sekonderini doğrudan karakterize edip analog ön ucu kendimiz tasarlamak tercih edilmiştir. Böylece gerilim ölçekleme, bias, koruma ve ADC sınırları ayrı ayrı hesaplanıp ölçülebilir.

## 3. RN trafo yolunun mevcut durumu ve sınırları

- Fiziksel etiket fotoğrafında **EL-KOM RN130024, 2 VA, primer 230 VAC, sekonder 0–12 VAC** bilgisi okunmuştur. Önceki ürün sayfasındaki RN130424 / 20 VA başlığı fiziksel etiketin yerine kullanılamaz.
- RN130024 primer/sekonder pin eşlemesi henüz fiziksel olarak doğrulanmış değildir.
- Sekonderin boşta ve kontrollü yük altındaki gerçek RMS/tepe gerilimi henüz bu karar kaydında ölçülmüş değildir.
- Sekonder gerilimi, yalnız nominal 12 VAC değerine bakılarak ADC için ölçeklenmeyecektir. Gerçek maksimum sekonder gerilimi ölçülecek; bölücü ve koruma buna göre tasarlanacaktır.
- Kullanıcının breadboard üzerinde mevcut bir bias yapısı vardır. Yeni bias devresi tasarlamak/kurmak bu kararın parçası değildir; mevcut biasın seviyesi, çıkış empedansı ve bağlantı noktası fotoğraf ve ölçümle doğrulanarak kullanılacaktır.
- Trafo sekonderi ADS1115'e doğrudan bağlanmayacaktır. Arada ADC giriş sınırlarına uygun ölçekleme ve koruma bulunacaktır.
- ADS1115'in giriş aralığı, beslemesi, PGA ayarı, örnekleme hızı ve tek uçlu ölçüm bağlantısı gerçek devre üzerinden doğrulanacaktır.

## 4. Sonraki deney — planlandı, henüz yapılmadı

1. Mevcut breadboard bias devresinin fotoğrafını ve bağlantılarını incele.
2. Trafo fiziksel pinlerini doğrula; primer/sekonder ayrımını kesinleştir.
3. Güvenli, kapalı ve uygun korumalı düzenekte sekonder boşta gerilimini ölç.
4. Ölçüm ön ucunun trafoyu anlamlı biçimde yüklemediği kontrollü koşulda sekonder gerilimini tekrar ölç.
5. Ölçülen en yüksek sekonder geriliminden hareketle direnç bölücüyü hesapla; nominal değerden varsayım yapma.
6. Mevcut bias noktasını kullanarak AC sinyali ADC giriş aralığı içinde merkezle. En düşük ve en yüksek ADC giriş gerilimlerini hesapla ve ölç.
7. Önce osiloskopta sekonderi, ardından ölçeklenmiş/biaslanmış ADC girişini kontrol et.
8. ADS1115 ham örneklerini, örnek sayısını, pencere süresini, min/max, ortalama ve Vrms hesabını logla. PZEM/uygun DMM karşılaştırmasını ayrı kaydet.

**Güvenlik:** Trafo primeri şebeke gerilimine bağlıdır. Galvanik izolasyon, açık breadboard veya korumasız primer bağlantısını güvenli hale getirmez. Primer taraf kapalı/korumalı olmalı; sigorta ve uygun bağlantı düzeni kullanılmalıdır. Osiloskopun bataryalı olması giriş/kanal izolasyonunu kanıtlamaz. Osiloskop ground klipsi primer fazına veya nötrüne bağlanmaz.

## 5. Karar özeti

| Konu | Karar |
|---|---|
| MOD5 ilk gerilim algılama | RN130024 sekonderi + özel analog ön uç + ADC |
| ZMPT101B | MOD5 ilk zincirinde kullanılmayacak; ileride ayrı kararla yeniden değerlendirilebilir |
| Mevcut breadboard bias | Korunacak ve doğrulanarak kullanılacak |
| Yeni bias devresi | Şimdilik tasarlanmayacak |
| ADS1115 bağlantısı | Ölçekleme/koruma ve bias doğrulanmadan yapılmayacak |
| Donanım doğrulama | Bekliyor |
| Vrms doğrulaması | Bekliyor |
| PF/faz hesabı | MOD5 ilk aşamasının dışında |

Bu kayıt bir tasarım kararı ve gözlem raporudur. RN tabanlı ölçümün çalıştığı, ZMPT101B'nin arızalı olduğu veya ölçüm doğruluğunun sağlandığı iddiası değildir.
