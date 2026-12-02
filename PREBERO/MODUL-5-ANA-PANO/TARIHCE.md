# Modül 5 – Ana Pano – Tarihçe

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

## 2026-11-30 — MOD5-GRV001 açılışı ve mimari V1.0

- **Görev kimliği:** MOD5-GRV001
- **Çalışma / deneme:** BERO Enerji Ölçer için ESP32-P4, RN130424 gerilim trafosu, SCT013 akım sensörü, analog ön uç, ADC, yazılım katmanları ve haberleşme ayrımı tanımlandı.
- **Gözlenen sonuç:** Bu kayıt mimari kararıdır; donanım testi, kod derlemesi veya ölçüm sonucu değildir.
- **Edinilen tecrübe:** Önceki ZMPT101B çalışmasının açık gerilim/genlik sorunları, MOD5'in yeni ürün mimarisine doğrudan deney sonucu olarak taşınmamalıdır. RN trafonun tam VA değeri ve pinleri de fiziksel ürün/datasheet üzerinden doğrulanmalıdır; eldeki notlarda 2 VA ve 20 VA çelişkisi vardır.
- **Teknik karar:** İlk gerilim algılama yolu RN130424 olacaktır. İlk geliştirme ekransız ESP32-P4 üzerinde yürütülür; PREBERO'da Wi-Fi/Home Assistant, BERO saha mimarisinde RS485 kullanılır. İlk aşamada dalga şekli okuma, iki ZMPT101B ile çift kanal karşılaştırması ve PF hesabı yapılmaz. ZMPT101B, MOD2-GRV002 kapsamında korunur; MOD5'te ileride ayrı karar ile değerlendirilebilir.
- **İlgili kayıtlar:** [MOD5-GRV001 görev tanımı](GOREVLER/MOD5-GRV001/GOREV.md), [Mimari V1.0](GOREVLER/MOD5-GRV001/MIMARI-V1.0.md)
- **Durum:** TASARIM KARARI — donanım doğrulaması, firmware ve fiziksel test başlamadı.


## 2026-11-30 — MOD5-GRV001 osiloskop deney kolu ve trafo etiketinin doğrulanması

- **Görev kimliği:** MOD5-GRV001
- **Çalışma / deneme:** Kullanıcı RN trafo etiketinin fotoğrafını paylaştı; ayrıca FNIRSI 2D15P ile gerilim ve SCT013 akım dalgalarını iki kanalda gözlemleme, osiloskop kullanımını öğrenme ve yük davranışını inceleme amacı netleştirildi.
- **Gözlenen sonuç:** Fotoğrafta EL-KOM RN130024, EI30/15.5, 2 VA, primer 230 VAC 50/60 Hz ve sekonder 0–12 VAC okunuyor. Bu, önceki RN130424 / 20 VA ürün sayfası tanımıyla çelişiyor; fiziksel etiket esas alınarak kayıt düzeltildi. Henüz osiloskop ölçümü yapılmadı.
- **Edinilen tecrübe:** 2 VA trafo bu kullanımda yük beslemek için değil, izole düşük gerilimli temsil sinyalini osiloskopta gözlemek içindir. Ölçüm ön ucunun trafoya yükü düşük tutulacaktır. SCT013 sinyalinin daha önce temiz/kararlı görünmemesi sensör arızası kanıtı değildir; trigger, coupling, prob katsayısı, giriş referansı, sinyal seviyesi ve cihaz gürültüsü ayrı ayrı incelenmelidir.
- **Teknik karar:** FNIRSI deneyi üç aşamalı yürütülecek: (A) yalnız trafo CH1 ve trigger/ölçek öğrenimi; (B) yalnız SCT013 CH1/CH2 ve sinyal kararlılığı; (C) güvenlik/toprak referansları doğrulandıktan sonra CH1 gerilim + CH2 akım. Önce dalgaların kararlı ve tekrarlanabilir gözlenmesi hedeflenir. Faz ilişkisi gözlemi gerçek PF sayılmaz; True PF için zaman eşlemeli örneklerden aktif güç ve RMS hesabı gerekir.
- **İlgili kayıtlar:** [MOD5 osiloskop deney planı](GOREVLER/MOD5-GRV001/DENEY-PLANI-OSILOSKOP-V1.0.md), [MOD5 mimari](GOREVLER/MOD5-GRV001/MIMARI-V1.0.md), [MOD5 görev](GOREVLER/MOD5-GRV001/GOREV.md).
- **Güvenlik notu:** Şebeke primeri osiloskopa doğrudan bağlanmaz. FNIRSI'nin bataryalı olması kanal izolasyonunu kanıtlamaz; kanal ground topolojisi, prob ve SCT/trafo referansları doğrulanmadan iki kanal birlikte bağlanmaz.
- **Kanıt durumu:** Fotoğrafla trafo etiketi bilgisi doğrulandı; osiloskop dalga görüntüsü, ölçüm logu, faz sonucu veya PF sonucu henüz yoktur.


## 2026-12-02 — ESP32D2 RN/SCT DS-0.2 runtime ve RN-only karar

- **Görev kimliği:** MOD5-GRV001.
- **Çalışma / deneme:** ESP32D2 + tek ADS1115 0x48 üzerinde RN A2-GND gerilim ve SCT A0-A1 diferansiyel akım kanalları ardışık okundu.
- **Gözlenen sonuç:** 238 pencerenin 237'si geçerli; bir pencerede 3 I2C hatası ve NaN oluştu, sonraki pencerede ölçüm düzeldi. Kanal başına yaklaşık 212–244 SPS, 200 ms pencerede yaklaşık 47 örnek görüldü. Yüksüz bölümde SCT sıfır; sabit yükten sonra iki ayrı sıfır-olmayan RMS/akım seviyesi gözlendi.
- **Ek gerilim değerlendirmesi:** Kullanıcının ilettiği 229 eşleşmeli analizde BERO ortalaması PZEM'e yakın, fakat BERO standart sapması PZEM'den yüksektir. Ortalama eşleşmesi ölçek katsayısı PZEM'e göre belirlendiği için bağımsız doğruluk kanıtı değildir.
- **Edinilen tecrübe:** İki kanallı MUX taraması RN örnek hızını kanal başına yaklaşık 235 SPS'ye düşürüyor. 50 Hz dalga için yaklaşık 4.7 örnek/periyot düşük kalıyor. Kodda tek callback içinde iki I2C okuması yapılabilen bir yol mevcut; yorumla uygulama arasında uyumsuzluk var.
- **Teknik karar:** Önce DS-0.3A RN-only testiyle gerilim örnekleme yoğunluğu ve saçılma izole edilecek. SCT/PZEM akım kalibrasyonu ve P/W/PF, RN gerilim kararlılığı ve zaman damgalı V-I edinimi netleşince yapılacak.
- **İlgili kayıtlar:** [DS-0.2 YAML](GOREVLER/MOD5-GRV001/KOD/DS-0.2/esp32d2.yaml), [runtime log örneği](GOREVLER/MOD5-GRV001/LOG/DS-0.2/2026-12-02-ESP32D2-RN-SCT-RUNTIME-ORNEGI.txt), [yorumlu runtime raporu](GOREVLER/MOD5-GRV001/RAPOR/DS-0.2/2026-12-02-ESP32D2-RN-SCT-ILK-CALISMA-RAPORU.md), [DS-0.3A RN-only ve güç/PF planı](GOREVLER/MOD5-GRV001/RAPOR/2026-12-02-DS-0.3A-RN-ONLY-VE-GUC-PF-PLANI.md).
