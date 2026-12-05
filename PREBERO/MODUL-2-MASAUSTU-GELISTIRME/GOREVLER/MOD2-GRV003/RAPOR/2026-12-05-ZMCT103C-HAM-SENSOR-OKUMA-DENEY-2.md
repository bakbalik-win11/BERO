# MOD2-GRV003 — Deney 2: ZMCT103C ham sensör çıkışı

- **Tarih:** 2026-12-05
- **Görev:** MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi
- **Deney:** Deney 2 — ZMCT103C ham sensör çıkışının DMM ve osiloskopla incelenmesi
- **Durum:** Ham sensör çıkışı gözlemi kaydedildi; ESP32/ADC okuması henüz yapılmadı.
- **Sensör adı:** Kullanıcının tanımladığı ZMCT103C akım trafolu sensör kartı. Bu raporda kısa ad olarak ZMCT103C kullanılmıştır.
- **Kanıt türü:** Kullanıcının aktardığı UNI-T UT61E+ AC mV ölçümleri ve FNIRSI 2D15P osiloskop ekranından okunan değerler.
- **Yazılım/kalibrasyon:** ESP32, ADS1115, ESPHome veya BERO yazılımı bu deneyde kullanılmadı. Katsayı uygulaması veya kalibrasyon yapılmadı.

## 1. Amaç

ZMCT103C sensör kartının analog çıkışını, kartın beslemesi verilmeden ve kullanıcı tarafından belirtilen iki alt-sağ çıkış noktasından ölçerek ham sinyal davranışını incelemek. Amaç, sensör çıkışının yük akımıyla nasıl değiştiğini ve osiloskopta dalga biçiminin nasıl göründüğünü kaydetmektir.

Bu kayıt bir ESP32 ölçüm testi değildir. DMM ve osiloskopta görülen değerler, kart çıkışındaki ham analog sinyal gözlemleridir.

## 2. Ölçüm düzeni ve bağlantı bilgisi

- Sensör: ZMCT103C entegreli akım sensörü kartı.
- Kart beslemesi: Kullanıcının bildirimine göre ölçüm sırasında karta harici besleme verilmedi.
- Ölçüm noktası: Kartın alt-sağ tarafındaki iki nokta olarak kullanıcı tarafından tarif edildi. Pad isimleri ve devre şeması bu kayıtta doğrulanmış değildir.
- Referans cihazlar: UNI-T UT61E+ AC mV kademesi ve FNIRSI 2D15P osiloskop.
- Akım/güç referansı: PZEM ekran/ölçüm değerleri.
- ESP32/ADS1115 bağlantısı: Henüz yapılmadı; pin eşlemesi veya ADC giriş uygunluğu doğrulanmış değildir.

**Bağlantı sınırı:** Kartın şeması ve ölçüm padlerinin elektriksel işlevi doğrulanmadan bu iki nokta ESP32 ADC girişine doğrudan bağlanmış kabul edilmemelidir. ESP32 bağlantısı öncesinde DC bileşen, AC genlik, çıkış empedansı ve ADC giriş sınırları ayrıca kontrol edilecektir.

## 3. UNI-T UT61E+ ham AC mV ölçümleri

Aşağıdaki değerler kullanıcının aktardığı ölçümlerdir. Oran, ortalama AC çıkış geriliminin PZEM akımına bölünmesiyle hesaplanmıştır.

| Yük etiketi | PZEM akımı | UT61E+ AC çıkışı | Ortalama çıkış | Çıkış oranı |
|---:|---:|---:|---:|---:|
| 7,80 W LED | 0,046 A | 4,34 mV | 4,34 mV | 94,35 mV/A |
| 10,60 W LED | 0,060 A | 5,66 mV | 5,66 mV | 94,33 mV/A |
| 18,40 W | 0,079 A | 7,77 mV | 7,77 mV | 98,35 mV/A |
| 43,70 W | 0,189 A | 18,53 mV | 18,53 mV | 97,99 mV/A |
| 61,60 W | 0,266 A | 26,10 mV | 26,10 mV | 98,12 mV/A |
| 110,20 W | 0,473 A | 46,45 mV | 46,45 mV | 98,20 mV/A |
| 151,50 W | 0,659 A | 64,50 mV | 64,50 mV | 97,88 mV/A |
| 156,90 W | 0,684 A | 67,10 mV | 67,10 mV | 98,10 mV/A |
| 212,50 W | 0,924 A | 90,57 mV | 90,57 mV | 98,02 mV/A |
| 307,50 W | 1,342 A | 131,88 mV | 131,88 mV | 98,27 mV/A |
| 463,50 W | 2,013 A | 197,46 mV | 197,46 mV | 98,09 mV/A |

### 3.1 DMM verisinin ön yorumu

- 18,40 W ile 463,50 W arasındaki kaydedilmiş noktalar yaklaşık 97,88–98,35 mV/A bandındadır.
- Bu aralıkta çıkışın akımla yaklaşık doğrusal değiştiğine dair güçlü bir ön gözlem vardır.
- 7,80 W ve 10,60 W LED noktalarında oran yaklaşık 94,3 mV/A seviyesindedir. Bu iki düşük akım noktası, üst aralıkla aynı oranı vermemektedir; düşük seviyede tekrar ölçüm gereklidir.
- Bu oranlar bir kalibrasyon katsayısı olarak kabul edilmemiştir. PZEM referansının belirsizliği, DMM'nin düşük AC mV ölçüm sınırları ve ölçümlerin tam eşzamanlı olmaması dikkate alınmalıdır.

**Hariç tutulan ölçüm:** 770,50 W ısı tabancası ölçümü, kullanıcı talebiyle ana ZMCT103C tablosuna alınmamıştır. Bu değer bu rapordaki oran/lineerlik değerlendirmesinde kullanılmamıştır.

## 4. FNIRSI 2D15P osiloskop ham dalga gözlemleri

| Yük | PZEM akımı | Frekans ekranı | Vrms | Vp-p | Vmax | Vmin |
|---:|---:|---:|---:|---:|---:|---:|
| 18,10 W | 0,079 A | Bildirilmedi | 7,74 mV | 21,67 mV | +11,33 mV | −10,33 mV |
| 43,60 W | 0,189 A | 50,035 Hz | 18,68 mV | 52,67 mV | +26,67 mV | −26,00 mV |
| 108,20 W | 0,471 A | Bildirilmedi | 46,61 mV | 130,00 mV | +66,67 mV | −63,33 mV |
| 159,10 W | 0,690 A | 50,27 Hz | 67,99 mV | 188,33 mV | +95,00 mV | −93,33 mV |

Osiloskop Vrms/PZEM akımı oranları:

| Yük | Vrms / PZEM akımı |
|---:|---:|
| 18,10 W | 98,00 mV/A |
| 43,60 W | 98,84 mV/A |
| 108,20 W | 98,96 mV/A |
| 159,10 W | 98,54 mV/A |

Dört osiloskop noktasının oran ortalaması yaklaşık **98,59 mV/A**'dır.

### 4.1 Dalga biçimi yorumu

- Paylaşılan dört yük noktasında osiloskop Vrms değeri akımla birlikte artmaktadır.
- Vmax ve Vmin değerleri bu dört yakalamada birbirine yakın büyüklükte ve zıt işaretlidir; kaydedilen dalga gözlemleri yaklaşık simetrik AC çıkışla uyumludur.
- 50 Hz'e yakın iki frekans okuması vardır: 50,035 Hz ve 50,27 Hz. Diğer iki yakalamada frekans bildirilmemiştir.
- Dört noktanın osiloskop oranlarının birbirine yakın olması, sensör çıkışının bu yük aralığında tekrarlanabilir bir ölçek ilişkisi gösterebildiğine dair ön bulgudur. Tekrar sayısı ve aynı anda alınmış referans kayıtları sınırlı olduğundan bu sonuç kalibrasyon doğrulaması değildir.

## 5. DMM ve osiloskop sonuçlarının birlikte değerlendirilmesi

DMM tablosunda 18,40 W–463,50 W aralığındaki oranlar yaklaşık 98 mV/A çevresinde kümelenmektedir. Osiloskopta ayrıca ölçülen dört noktada oran ortalaması 98,59 mV/A'dır. Bu iki bağımsız ölçüm yöntemi, ZMCT103C çıkışının orta aralıkta yaklaşık 98 mV/A ölçeğinde davrandığı yönünde tutarlı bir ön gözlem vermektedir.

DMM'nin 7,80 W ve 10,60 W LED noktalarında yaklaşık 94,3 mV/A göstermesi düşük akım bölgesinde ayrı bir tekrar ihtiyacını ortaya koyar. Bu iki nokta, orta aralıkta gözlenen 98 mV/A değerine zorla uydurulmamıştır.

Yük etiketleri, DMM ve osiloskop ölçümleri tam aynı güç noktalarında değildir. Örneğin DMM'de 110,20 W, osiloskopta 108,20 W; DMM'de 156,90 W, osiloskopta 159,10 W kaydı vardır. Bu nedenle iki cihazın aynı satırda birebir karşılaştırıldığı veya eşzamanlı ölçüm yaptığı iddia edilmez.

## 6. Deney 2 sonucu

1. ZMCT103C kartının harici besleme verilmeden ölçülen çıkışında yükle artan AC sinyal gözlendi.
2. DMM ve osiloskop ölçümleri, orta akım aralığında yaklaşık 98 mV/A civarında tutarlı bir ön ölçek ilişkisi gösterdi.
3. Düşük akım LED noktalarında oran daha düşük çıktı; bu bölge için ek tekrar gereklidir.
4. Osiloskopta bildirilen dalga parametreleri, bu dört yük noktasında yaklaşık simetrik AC sinyal gözlemiyle uyumludur.
5. Henüz ESP32/ADS1115 ham ADC örneği alınmadı. ADC çözünürlüğü, örnekleme kalitesi, RMS doğruluğu ve ESPHome entegrasyonu hakkında sonuç çıkarılamaz.
6. Bu deneyden BERO ana akım kalibrasyonuna katsayı aktarılmayacaktır.

## 7. Sonraki adım — ESP32 ham okuma hazırlığı

ESP32'ye geçmeden önce kart üzerindeki entegre ve devre işlevi tanımlanmalı; ölçülen iki padin hangi devre düğümleri olduğu belirlenmelidir. Ardından güvenli düşük gerilim koşulunda şu sıra izlenmelidir:

1. Ölçüm padlerinde DC gerilim ve AC RMS değerini yeniden kontrol et.
2. Osiloskop probunun ground referansı ve ölçüm izolasyonunu doğrula.
3. ESP32 ADC girişine doğrudan bağlantı uygunluğunu kontrol et; gerekirse koruma, bölücü ve bias katı tasarla.
4. Önce ham ADC örneklerini ve örnekleme aralığını kaydet; ilk aşamada RMS, akım katsayısı, filtre veya PF hesabı uygulama.
5. ESP32 ham örneklerini aynı yükte DMM/osiloskop değerleriyle karşılaştır.

**Beklenen çıktı:** ZMCT103C analog çıkışına karşılık gelen ham ADC sayımları, DC bias/tepe sınırları, gerçek örnekleme aralığı ve geçerli/taşan örnek sayısı. Bunlar elde edilmeden ESP32 okuması başarılı sayılmayacaktır.

## 8. Sınırlamalar

- Kartın entegre parça numarası, şeması ve pad isimleri bu rapor için doğrulanmış değildir.
- Kullanıcının tarif ettiği ölçüm padlerinin devredeki kesin işlevi bağımsız olarak teyit edilmemiştir.
- DMM ve osiloskop değerleri kullanıcı tarafından aktarılmıştır; orijinal ekran görüntüleri bu rapor dosyasına ayrıca eklenmemiştir.
- DMM ve osiloskop yük noktaları birebir aynı değildir ve eşzamanlı ölçüm olarak kabul edilmez.
- PZEM karşılaştırma referansıdır; izlenebilir laboratuvar standardı değildir.
- Bu raporda ESP32/ADS1115 logu, YAML, firmware, ham ADC verisi veya kalibrasyon katsayısı yoktur.

---
