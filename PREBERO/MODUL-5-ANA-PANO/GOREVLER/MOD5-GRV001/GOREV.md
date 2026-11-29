# MOD5-GRV001 — ESP32-P4 ile ölçüm zinciri teşhisi ve HA veri gözlemi

- **Açılış tarihi:** 2026-11-30
- **Durum:** PLANLANDI
- **Modül:** MODÜL 5 — Ana Pano / Enerji Ölçüm ve Görüntüleme
- **Görev amacı:** Mevcut Codex üretimi P4 yazılımını işlevsel dilimlere ayırarak önce gerilim ölçüm zincirini ham veriden başlayıp teşhis etmek ve ölçüm değerlerini PREBERO geliştirme ortamında Wi-Fi üzerinden Home Assistant'ta gözlemek.
- **İlgili donanım:** Ekransız ESP32-P4 kartı (ilk geliştirme hedefi); 7 inç ekran entegre ESP32-P4 kartı (ileriki görüntüleme aşaması, şimdilik kullanılmayacak); FNIRSI 2D15P; kullanıcı envanterindeki üç multimetre; PZEM-004T.
- **Bağımlılıklar:** Kullanıcının Codex ile oluşturduğu mevcut P4 proje kodu ve gerçek donanım modeli/pin eşlemesi henüz bu görev kaydına eklenmedi.

## 1. Amaç ve kapsam

MODÜL 5, yavaş ve kontrollü ilerleyen bir ölçüm ve görüntüleme projesidir. Hedef; ölçüm sonuçlarını katsayılarla PZEM'e uydurmak değil, ölçüm zincirinin fiziksel ve sayısal davranışını anlamak, hataları kanıtla teşhis etmek ve zaman içinde güvenilir bir enerji analizörü geliştirmektir.

Bu ilk görevde yalnızca mevcut P4 kodu ve gerilim ölçüm zinciri ele alınır. Yeni ölçüm algoritması yazmaya veya kodu baştan oluşturmaya başlanmaz. Codex'in zaten sıfırdan oluşturduğu mevcut kod, ilk inceleme girdisidir; önce okunacak, işlevsel bölümlere ayrılacak ve veri akışı çıkarılacaktır.

## 2. Başlangıç donanımı ve haberleşme mimarisi

### 2.1 İlk geliştirme hedefi

- İlk çalışma **ekransız ESP32-P4 kartında** yapılacaktır.
- İlk aşamada 7 inç ekranlı P4 karta firmware yüklenmeyecek; bu kart ileride görüntüleme arayüzü için ayrılacaktır.
- İlk aşamada ek donanım satın alma hedefi yoktur. Eldeki cihazlarla düşük gerilimli testler yapılır.
- Kartın tam model/revizyonu, güç gereksinimi, pinleri ve Codex projesindeki hedef kart tanımı doğrulanmadan pin veya bağlantı varsayımı yapılmaz.

### 2.2 PREBERO / BERO haberleşme ayrımı

- **PREBERO geliştirme ortamı:** Wi-Fi üzerinden Home Assistant'a ölçüm verisi aktarımı yapılır. Böylece ilk aşamada P4'ün ölçtüğü değerler HA üzerinden gözlenebilir.
- **BERO saha mimarisi:** BERO sahaya taşındığında normal haberleşme RS485 üzerinden olacaktır.
- Ölçüm/analiz katmanı haberleşme katmanından bağımsız tasarlanmalıdır. PREBERO'da Wi-Fi/HA kullanılması, BERO saha sürümünün Wi-Fi ile çalışacağı anlamına gelmez.
- Bu görevde BERO saha RS485 uygulaması geliştirilmeyecek; yalnızca mimari kural olarak korunacaktır.

### 2.3 Referans cihazların rolü

- **PZEM-004T:** Kullanıcının mevcut deneyiminde ölçüm değerleri şaşırtıcı derecede sağlıklı/tutarlı bulunmuştur. Temel zayıflığı canlı değişimlere yavaş tepki vermesidir. Bu gözlem mevcut kullanıcı değerlendirmesidir; bu görev kapsamında yeni bir doğruluk sertifikasyonu anlamına gelmez.
- **FNIRSI 2D15P:** True RMS multimetre modu ve osiloskop modu ile gerilim karşılaştırması ve düşük gerilimli dalga şekli incelemesinde kullanılır.
- **Üç multimetre:** Kullanıcının mevcut ölçüm envanterindeki üç multimetre çapraz kontrol için kullanılacaktır. Model, aralık, AC bant genişliği ve True RMS özellikleri test planı hazırlanırken tek tek kaydedilecektir.
- Referans cihazlar ölçüm algoritmasının parçası değildir. PZEM veya multimetre değerleri doğrudan katsayı üretmek ya da ölçümü bunlara zorla uydurmak için kullanılmayacaktır.

## 3. İlk inceleme: mevcut kodun dilimlenmesi

Mevcut Codex projesi temin edildiğinde aşağıdaki veri akışı kod üzerinden doğrulanacaktır:

1. Kart başlangıcı, saat/RTOS görevleri ve donanım çevrebirimlerinin başlatılması.
2. Gerilim sensörü/analog ön uçtan ADC'ye giden edinim yolu.
3. ADC ham örnekleri ve örnekleme zaman damgaları.
4. Ham verinin min, max, ortalama, tepe-tepe, DC offset ve örnek sayısı istatistikleri.
5. Offset çıkarma, filtreleme veya diğer sinyal işleme adımları.
6. Vrms hesaplaması ve ölçüm penceresi.
7. Ölçüm verisinin HA'ya gönderilme yolu ve güncelleme periyodu.
8. Ekran/arayüz veya haberleşme işlerinin ölçüm zamanlamasına etkisi (ilk hedef ekransız kart olduğu için ekran yükü ilk ölçümde yoktur).

Kodda gerçekten bulunmayan işlevler varmış gibi belgelenmez. Her bölüm için dosya, fonksiyon, giriş/çıkış ve zamanlama ilişkisi gösterilir.

## 4. İlk deney planı — yalnızca düşük gerilimli gerilim kanalı

1. Mevcut kod ve kart hedefi incelenir; derleme/çalıştırma durumu kaydedilir.
2. FNIRSI sinyal jeneratöründen uygun, düşük gerilimli ve güvenli bir test sinyali uygulanır. Şebeke gerilimi bu ilk deneyin parçası değildir.
3. Aynı test sinyali FNIRSI multimetre/osiloskop ile ve P4 ölçüm zinciri ile gözlenir. Diğer multimetrelerle yapılacak karşılaştırma cihazın ölçüm aralığı ve dalga şekline uygun olduğunda eklenir.
4. P4 tarafında aynı ölçüm penceresine ait ham ADC örnekleri ve zamanlama istatistikleri kaydedilir.
5. Ham veri kararlılığı ile hesaplanan Vrms kararlılığı ayrı ayrı değerlendirilir.
6. PREBERO geliştirme düzeninde Vrms ve gerekli teşhis istatistikleri Wi-Fi üzerinden HA'ya aktarılır.
7. Sonuçlar yorumlanır; sorun kaynağı belirlenmeden düzeltme katsayısı eklenmez ve sonraki ölçüm kanallarına geçilmez.


### 4.1 İleriki aşama: iki ZMPT101B ile eş zamanlı çapraz kontrol

- Kullanıcının elinde **iki adet ZMPT101B modülü** bulunduğu bilgisi plan notu olarak kaydedilmiştir; fiziksel modelleri ve revizyonları test öncesinde doğrulanacaktır.
- İleride iki ZMPT modülü aynı test gerilimini eş zamanlı algılayacak şekilde, her biri ayrı P4 ölçüm zincirine bağlanarak karşılaştırılabilir: ekransız P4 ve 7 inç ekranlı P4.
- Karşılaştırmada iki kanalın aynı giriş koşulunu gördüğü doğrulanmalı; her iki tarafta ham örnekler, örnekleme zaman damgaları, Vrms pencereleri ve görev/ekran yükü kaydedilmelidir.
- İki farklı ZMPT modülünün kazanç/trim ve analog karakteristik farkı, P4 kartı veya ekran etkisiyle karıştırılmamalıdır. Bu nedenle başlangıçta iki modülün düşük gerilimli aynı sinyal altında ayrı ayrı karakterizasyonu yapılmalı; mümkünse modüller P4 kartları arasında yer değiştirilerek çapraz test tekrarlanmalıdır.
- Yalnızca “ekranlı kart daha çok saçılıyor” gözlemi ekranın sebep olduğunu kanıtlamaz. Ekran yükünü ayırmak için aynı kartta ekran/arayüz etkin ve devre dışı durumları veya modül-kart çapraz değişim deneyi kullanılmalıdır.
- Bu çiftli deney ilk görev adımı değildir; ekransız P4 ile temel gerilim zinciri anlaşıldıktan sonra açılacaktır.

## 5. Teşhis ilkeleri

- FNIRSI True RMS multimetresinin aynı sinyalde daha kararlı görünmesi, bizim ölçüm zincirimizi araştırmak için güçlü bir karşılaştırma işaretidir; tek başına ADC arızasını kanıtlamaz.
- Ham ADC örnekleri kararsızsa önce analog giriş, besleme/referans, gürültü, örnekleme ve ADC ayarları incelenir.
- Ham örnekler kararlı ancak Vrms kararsızsa offset, pencereleme, örnek sayısı, hesaplama ve zamanlama incelenir.
- PZEM'in yavaş canlı tepkisi, kendi ölçüm değerlerinin sağlıksız olduğu anlamına gelmez. Hızlı değişim karşılaştırmalarında yayın/ölçüm gecikmesi dikkate alınır.
- Filtreleme ancak gözlenen gürültü ve istenen bant genişliği üzerinden gerekçelendirilir; filtreleme ile gerçek sinyal değişimi gizlenmez.
- Bu aşamada PF düzeltmesi, ampirik katsayı, kalibrasyon eğrisi veya PZEM'e uydurma uygulanmaz.

## 6. Beklenen çıktılar ve başarı ölçütleri

- Mevcut Codex kodunun dosya/fonksiyon bazında açıklanmış veri akış haritası.
- Gerilim kanalından ham ADC örnekleri ve örnekleme zamanlaması logu.
- Aynı pencereye ait ham veri istatistikleri ve Vrms çıktısı.
- FNIRSI ve uygun multimetre karşılaştırma kaydı.
- HA'da gözlenebilen PREBERO geliştirme verisi.
- Saçılmanın hangi katmanda başladığına ilişkin kanıta dayalı değerlendirme; kaynak henüz belirlenemiyorsa açıkça "belirlenemedi" sonucu.

Sayısal tolerans ve kabul sınırları test sinyali, gerçek ADC ve analog ön uç bilgileri görüldükten sonra belirlenecektir. Şimdiden doğruluk yüzdesi veya başarı iddiası tanımlanmamıştır.

## 7. Bu görevin kapsamı dışında

- 7 inç ekran arayüzünün geliştirilmesi (ileriki aşama).
- Akım, aktif güç, görünür güç, reaktif güç, PF, harmonikler ve THD uygulaması.
- ADC veya analog ön uç satın alma kararı.
- BERO saha RS485 sürümü.
- PZEM'e göre katsayı/kalibrasyon üretimi.

## 8. Kanıt ve kayıt düzeni

Bu görevde başarılı veya başarısız her gerçek deneme için kod sürümü, gerçek log, ham veri ve yorumlu rapor ayrı ayrı saklanır. Henüz test yapılmadığından bu dosya yalnızca plan ve başlangıç kararlarını içerir; başarı logu veya ölçüm sonucu içermez.

Önerilen alt klasörler:
- `KOD/`: incelenen Codex kaynak sürümü ve sürüm notları.
- `LOG/`: gerçek çalışma/seri port/HA logları.
- `VERI/`: ham örnek ve ölçüm CSV dosyaları.
- `RAPOR/`: analiz, grafik ve yorumlar.
