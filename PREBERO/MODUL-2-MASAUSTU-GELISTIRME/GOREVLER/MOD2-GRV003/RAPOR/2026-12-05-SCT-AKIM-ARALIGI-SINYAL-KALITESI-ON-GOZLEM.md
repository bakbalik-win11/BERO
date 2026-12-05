# MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi ön gözlem raporu

- **Rapor tarihi:** 2026-12-05
- **Görev:** MOD2-GRV003
- **Deney serisi:** SCT akım ölçüm aralığının düşük akım okunabilirliğine etkisi
- **Durum:** AÇIK — ÖN GÖZLEM KAYDEDİLDİ; yeni 5 A / 15 A konfigürasyon testleri bekleniyor.
- **Kanıt türü:** Kullanıcı tarafından paylaşılan ölçüm tabloları ve `history (100).csv` zaman eşleştirmeli analizi.
- **Kod/YAML değişikliği:** Bu seri kapsamında henüz yapılmadı.
- **Önemli sınır:** Bu rapor bir ön gözlemdir; sensör, analog ön uç veya yazılım için kesin kök neden/kalibrasyon hükmü değildir.

## 1. Deney kimliği ve amacı

### Teknik soru

Mevcut SCT akım ölçüm zincirinde özellikle 100 W altındaki yüklerde görülen kararsız/temiz olmayan sinyal, BERO akım ölçümündeki sapmaların ne kadarını açıklıyor olabilir? SCT ölçüm aralığı 5 A ve 15 A olarak düzenlendiğinde düşük akım bölgesi daha okunabilir hale gelecek mi?

### Amaç

1. Mevcut SCT ile DMM, osiloskop, PZEM ve BERO yazılım ölçümlerini aynı deney arşivinde toplamak.
2. Sinyal kalitesi ile yazılım hesaplamasının etkilerini birbirinden ayırmaya yardımcı olacak ön gözlemi kaydetmek.
3. 5 A ve 15 A SCT konfigürasyonlarıyla yapılacak sonraki deneylerin başlangıç referansını oluşturmak.

### Ön gözlem — kullanıcı değerlendirmesi

Kullanıcının saha/hobi gözlemi: **Yazılım mevcut sinyalden beklenenden iyi, PZEM'e yakın ölçüm üretebiliyor; ana şüphe sinyal kalitesinde.** Bununla birlikte mevcut sensörle 100 W altındaki bölge net/güvenilir görünmüyor. Kullanıcı, SCT'yi 5 A ve 15 A aralıklarına uyarladıktan sonra düşük akım davranışının daha net görüleceğini öngörüyor.

Bu değerlendirme bir hipotez/ön gözlem olarak kaydedilmiştir; kesin kanıt veya yazılımın tüm aralıkta doğrulandığı anlamına gelmez.

## 2. Kod ve donanım

- **Ölçüm yazılımı:** Mevcut BERO ESPHome/Home Assistant ölçüm zinciri; bu deney serisinde kod değiştirilmedi.
- **Bu rapordaki mevcut ölçümlerin sensörü:** YHDC SCT013-030, 30 A / 1 V (gerilim çıkışlı model). Bu rapordaki DMM, osiloskop ve mevcut ölçüm serisi bu sensörle alınmıştır. SCT013-000 (100 A / 50 mA) değildir.
- **Sonraki deney konfigürasyonları:** Kullanıcının planı, SCT ölçüm aralığını 5 A ve 15 A olarak uyarlayıp aynı düşük akım testlerini tekrarlamaktır. Bu değişikliklerin fiziksel yöntemi henüz bu raporda tanımlanmamıştır.
- **ADC/denetleyici:** Önceki masaüstü kayıtlarında ESP32D2 + ADS1115 No.10 (0x48), A0–A1 diferansiyel akım ölçüm yolu kullanılmıştır. Bu son ölçüm serisindeki her fiziksel bağlantı ve donanım revizyonu yeniden teyit edilmeden aynen aynı kabul edilmeyecektir.
- **Osiloskop:** FNIRSI 2D15P.
- **DMM:** UNI-T UT61E+.
- **Karşılaştırma cihazı:** PZEM; karşılaştırma referansıdır, izlenebilir laboratuvar standardı/ground truth değildir.
- **Gerçek bağlantı/pin teyidi:** Bu yeni deney serisinin ilk fiziksel oturumunda yeniden kaydedilecek.
- **Güvenlik:** Şebeke bağlantılı ölçümde osiloskop toprak klipsi doğrudan faz/nötre bağlanmayacak. Osiloskop yalnızca güvenli ve uygun izolasyonu doğrulanmış ölçüm noktasında kullanılacak.

## 3. Mevcut deney verilerinin özeti

### 3.1 BERO yazılımı, PZEM ve tam güç karşılaştırması

Aşağıdaki değerler `history (100).csv` içinden kararlı yük pencerelerinin medyanlarıdır. 750 W ve 1509 W satırları önceki yakın yük kayıtlarıdır; son osiloskop ölçümleriyle eşzamanlı değildir.

| Yük etiketi | CSV PZEM güç | PZEM akımı | BERO IRMS | BERO aktif güç | BERO görünür güç | BERO PF |
|---:|---:|---:|---:|---:|---:|---:|
| 7,80 W | 7,8 W | 0,047 A* | 0,05576 A | 7,917 W | 12,866 VA | 0,6110 |
| 10,60 W | 10,4 W | 0,061 A | 0,06675 A | 10,463 W | 14,427 VA | 0,6949 |
| 17,90 W | 18,1 W | 0,079 A | 0,08656 A | 19,083 W | 19,780 VA | 0,97208 |
| 42,90 W | 42,8 W | 0,188 A | 0,19298 A | 43,352 W | 44,097 VA | 0,9854 |
| 57 W etiketi | 60,6 W | 0,266 A | 0,26982 A | 61,324 W | 61,774 VA | 0,99093 |
| 100 W etiketi | 107 W | 0,469 A | 0,46567 A | 105,291 W | 106,173 VA | 0,99285 |
| 101,10 W | 101,3 W | 0,449 A | 0,45041 A | 101,622 W | 102,269 VA | 0,99584 |
| 208,10 W etiketi | 211 W | 0,922 A | 0,87826 A | 200,719 W | 201,143 VA | 0,99595 |
| 750 W, önceki kayıt | 755,1 W | 3,6475 A | 3,30137 A | 685,333 W | 748,100 VA | 0,91825 |
| 1509 W, önceki kayıt | 1508,35 W | 6,7315 A | 5,99559 A | 1341,949 W | 1346,965 VA | 0,99594 |

* 7,80 W satırında CSV'de PZEM akım kaydı yoktur; 0,047 A değeri önceki konuşmadaki PZEM referansından alınmıştır. 57 W, 100 W ve 208 W etiketleri için CSV PZEM güç medyanları sırasıyla 60,6 W, 107 W ve 211 W'tır. 750 W ve 1509 W BERO değerleri son osiloskop çekimleriyle aynı zaman penceresine ait değildir.

### 3.2 BERO akım farkı

| Yük etiketi | PZEM akımı | BERO IRMS | BERO farkı |
|---:|---:|---:|---:|
| 7,80 W | 0,047 A* | 0,05576 A | +%18,64 |
| 10,60 W | 0,061 A | 0,06675 A | +%9,43 |
| 17,90 W | 0,079 A | 0,08656 A | +%9,57 |
| 42,90 W | 0,188 A | 0,19298 A | +%2,65 |
| 57 W etiketi / CSV 60,6 W | 0,266 A | 0,26982 A | +%1,43 |
| 100 W etiketi / CSV 107 W | 0,469 A | 0,46567 A | −%0,71 |
| 101,10 W | 0,449 A | 0,45041 A | +%0,31 |
| 208,10 W etiketi / CSV 211 W | 0,922 A | 0,87826 A | −%4,74 |
| 750 W, önceki kayıt | 3,6475 A | 3,30137 A | −%9,49 |
| 1509 W, önceki kayıt | 6,7315 A | 5,99559 A | −%10,93 |

* 7,80 W için PZEM akımı konuşmadaki referanstır; CSV'de akım kaydı yoktur.

### 3.3 DMM ile SCT013-030 çıkışı — ölçülen AC mV

| Yük | PZEM akımı | DMM AC çıkışı | Ortalama | Hesaplanan oran |
|---:|---:|---:|---:|---:|
| 100 W | 0,468 A | 17,41–17,45 mV | 17,430 mV | 37,24 mV/A |
| 57 W | 0,265 A | 9,83–9,85 mV | 9,840 mV | 37,13 mV/A |
| 7,80 W LED | 0,047 A | 1,59–1,60 mV | 1,595 mV | 33,94 mV/A |
| 10,6 W LED | 0,061 A | 2,11–2,13 mV | 2,120 mV | 34,75 mV/A |
| 42,30 W | 0,187 A | 6,91–6,92 mV | 6,915 mV | 36,98 mV/A |
| 101,1 W | 0,448 A | 16,66–16,68 mV | 16,670 mV | 37,21 mV/A |
| 208,10 W | 0,916 A | 33,87–33,90 mV | 33,885 mV | 36,99 mV/A |
| 17,90 W | 0,079 A | 2,89–2,90 mV | 2,895 mV | 36,65 mV/A |
| 750 W | 3,614 A | 134,73–135,04 mV | 134,885 mV | 37,32 mV/A |
| 1506,20 W | 6,705–6,715 A | UT61E+ overload | — | — |
| 749,5 W | 3,646 A | 135,9–136,2 mV | 136,05 mV | 37,31 mV/A |
| 1509,30 W | 6,712 A | 246,1–246,2 mV | 246,15 mV | 36,67 mV/A |

Oran, DMM AC mV ortalamasının PZEM akımına bölünmesiyle hesaplanmıştır. UT61E+ overload olan 1506,20 W ölçümünden mV/A katsayısı türetilmemiştir. 1506,20 W ve 1509,30 W ayrı ölçüm kayıtlarıdır.

### 3.4 Osiloskop ön gözlemleri

Ayarlar kayıt notlarına göre: CH1, AC coupling, 1X prob, 5 ms/div; dikey kademe yüke göre 10/50/100/200 mV/div. Aşağıdaki otomatik frekans okumaları, dalga şekli temiz değilse gerçek şebeke frekansı kabul edilmemelidir.

| Yük | PZEM akımı | F ekranı (Hz) | Vrms | Vp-p | Vmax | Vmin |
|---:|---:|---:|---:|---:|---:|---:|
| 7,80 W LED | 0,047 A | 52,907 | 3,32 mV | 49,00 mV | +34,33 mV | −14,67 mV |
| 10,60 W LED | 0,061 A | 61,733 | 11,06 mV | 85,00 mV | +42,33 mV | −42,67 mV |
| 17,90 W | 0,079 A | 7,5507 | 4,94 mV | 75,67 mV | +34,67 mV | −41,00 mV |
| 42,90 W | 0,187 A | 51,430 | 7,44 mV | 56,00 mV | +25,67 mV | −30,33 mV |
| 57 W | 0,265 A | 52,657 | 9,97 mV | 62,67 mV | +42,33 mV | −20,33 mV |
| 100 W | 0,468 A | 58,223 | 17,16 mV | 64,00 mV | +38,67 mV | −25,33 mV |
| 100 W, ikinci kayıt | 0,468 A | 56,078 | 17,35 mV | 76,67 mV | +42,33 mV | −34,33 mV |
| 101,10 W | 0,448 A | 2,5641 | 19,51 mV | 140,00 mV | +103,33 mV | −36,67 mV |
| 208,10 W | 0,916 A | 1,6426 | 33,70 mV | 100,00 mV | +50,00 mV | −50,00 mV |
| 750 W | 3,614 A | 50,015 | 134,66 mV | 376,67 mV | +140,00 mV | −236,67 mV |
| 1509,30 W | 6,712 A | 50,017 | 250,33 mV | 706,67 mV | +353,33 mV | −353,33 mV |

Vp-p kontrolü: Vp-p yaklaşık Vmax − Vmin'dir. 1509,30 W satırında 353,33 − (−353,33) = 706,66 mV; kaydedilen 706,67 mV ile 0,01 mV yuvarlama farkı vardır.

**Kullanıcının sinyal kalitesi teyidi:** Son yüksek akım kayıtları içinde 1509,30 W dalga şekli temiz/simetrik olarak teyit edildi. 750 W dalga şekli asimetriktir ve kullanıcı tarafından temiz kabul edilmedi. 208,10 W için temiz olduğu yönünde açık teyit yoktur. Düşük yük kayıtlarında otomatik frekans göstergeleri kararsızdır; 50 Hz dışı değerler geçerli frekans kanıtı sayılmaz.

## 4. Sonuçların ön yorumu

1. **BERO yazılımı:** Orta akım örneklerinde PZEM'e yakın sonuçlar üretmiştir. Özellikle 42,9 W, 57 W, 100 W ve 101,1 W satırlarında fark yaklaşık +%2,65 ile −%0,71 arasındadır. Bu, mevcut ölçüm koşullarında yazılımın işe yarar sonuç üretebildiğini gösteren olumlu bir gözlemdir; bütün aralıkta doğruluk kanıtı değildir.
2. **100 W altı:** 7,8–17,9 W noktalarında BERO akım farkı yaklaşık +%9,4 ile +%18,6 arasındadır. Kullanıcı, bu bölgenin mevcut SCT ile net olmadığını değerlendirmiştir. Düşük seviyeli sinyal, DMM'nin mV kademesi, sensör/analog zincir ve dalga şekli birlikte etkili olabilir; tek neden belirlenmemiştir.
3. **Yüksek akım:** 750 W ve 1509 W civarındaki önceki yazılım kayıtlarında BERO akımı PZEM'den düşük görünmektedir. Bu iki yazılım kaydı son osiloskop görüntüleriyle eşzamanlı olmadığından clipping veya doygunluk sonucu çıkarılamaz.
4. **1509,30 W osiloskop kaydı:** Temiz ve simetrik sinyal gözlemi, sensör çıkışının en az bu test koşulunda düzgün bir dalga biçimi üretebildiğini gösteren önemli bir ön bulgudur. Bu kayda eşzamanlı BERO ham ADC/IRMS kaydı eklenmediği için yazılım başarısı bu özel kayıtla doğrudan doğrulanmış değildir.
5. **PF ve görünür güç:** Önceki CSV özetinde BERO aktif güç/görünür güç oranı raporlanan PF ile yakındır. Bu, yazılım içindeki güç/PF aritmetiğinin kendi içinde tutarlı olabileceğini gösterir; doğru analog akım örneklemesi veya doğru faz eşlemesini tek başına kanıtlamaz.

## 5. Ön karar ve yeni deney yönü

**Kullanıcı ön kararı:** Mevcut yazılımı hemen değiştirmek yerine sinyal kaynağına ve SCT ölçüm aralığına odaklanılacak. Mevcut SCT ile 100 W altı bölgenin net olmadığı kabul edilerek bu bölge için daha uygun akım aralıkları denenecek.

### Yeni deney basamakları

- **Aşama A — mevcut düzeni referanslama:** Mevcut sensör, analog bağlantı, ADC, yazılım ve yük koşulları kaydedilecek. Önceki tablo karşılaştırma başlangıcıdır.
- **Aşama B — 5 A konfigürasyonu:** SCT 5 A aralığına uyarlandıktan sonra sıfır yük, düşük akım ve 100 W altındaki sabit yüklerde sinyal genliği/kararlılığı, DMM AC mV ve osiloskop dalga biçimi kaydedilecek.
- **Aşama C — 15 A konfigürasyonu:** Aynı ölçüm yöntemi ve mümkün olduğunca aynı yük basamakları 15 A konfigürasyonunda tekrarlanacak.
- **Aşama D — karşılaştırma:** 5 A, 15 A ve mevcut SCT sonuçları; aynı yük, PZEM referansı, DMM AC mV, osiloskop Vrms/Vp-p/tepe değerleri ve BERO IRMS ile yan yana incelenecek.
- **Aşama E — yazılım kontrolü:** Önce ham ADC/RMS davranışı karşılaştırılacak. Yazılım katsayısı ancak yeni sensör aralıklarıyla alınan tekrarlı verilerden sonra değerlendirilecek.

### Her basamakta kaydedilecekler

- Sensörün tam modeli ve fiziksel modifikasyon/bağlantı ayrıntısı.
- Yükün adı ve gerçek PZEM V/A/W/PF değerleri.
- DMM AC mV değeri ve ölçüm kademesi.
- Osiloskop CH/prob/AC-DC coupling/dikey kademe/zaman tabanı, Vrms, Vp-p, Vmax, Vmin ve dalga şekli gözlemi.
- BERO ham ADC örnekleri veya mevcut değilse açıkça IRMS sensör çıktısı; RMS penceresi ve filtre durumu.
- Yük değişiminden sonra kararlı hale gelme süresi ve geçersiz/kararsız kayıtlar.
- Gerçek log örneği ve satır satır yorumu. Bu rapor açılırken yeni firmware logu alınmadığından örnek log üretilmemiştir.

## 6. Sınırlamalar

- PZEM karşılaştırma referansıdır; mutlak doğruluk standardı değildir.
- DMM'nin düşük AC mV okumaları kendi kademe doğruluğu ve çözünürlüğüyle sınırlıdır.
- Osiloskop otomatik frekans okumaları bozuk/kararsız dalga biçimlerinde güvenilir kabul edilmez.
- BERO 750 W ve 1509 W CSV değerleri son osiloskop görüntüleriyle eşzamanlı değildir.
- 1509,30 W temiz dalga şekli kaydında eşzamanlı ham ADC/BERO logu yoktur.
- Yeni 5 A ve 15 A SCT konfigürasyonları henüz fiziksel olarak test edilmemiştir.
- Bu raporda sensörün kesin alt ölçüm sınırı, clipping noktası veya kalibrasyon katsayısı belirlenmemiştir.

## 7. Teknik karar

- Mevcut BERO yazılımı ve kabul edilmiş MOD2-GRV001 V1.6 kalibrasyon modeli bu gözlem nedeniyle değiştirilmez.
- Bu seri, MOD2-GRV001'in kapalı tarihsel kalibrasyon görevinden ayrı olarak MOD2-GRV003 altında yürütülür.
- Öncelik, 5 A ve 15 A SCT konfigürasyonlarıyla düşük akım sinyalini iyileştirip iyileştirmediğini gözlemlemektir.
- Mevcut bulgular “yazılım kesin doğru” veya “sensör kesin arızalı” sonucu vermez; yalnızca sinyal kalitesi hipotezini önceliklendirir.
- Deney serisi AÇIK kalır. Fiziksel 5 A/15 A testleri ve yeni ham kanıtlar geldikçe rapor güncellenecektir.

## 8. Kaynaklar

- BERO ana depo: https://github.com/bakbalik-win11/BERO
- Ölçüm stratejisi: `PREBERO/OLCUM-ALTYAPISI/OLCUM-STRATEJISI-V1.0.md`
- Mevcut SCT013 30A/1V donanım kaydı: `DONANIM/SCT013-30A-1V/README.md`
- Mevcut akım kalibrasyon görevi: `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/GOREV.md`
- PF/akım ölçüm görevi: `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md`
- Bu raporda kullanılan BERO yazılım karşılaştırma kaynağı: `history (100).csv` (sohbet yüklemesi; bu commit sırasında CSV'nin depo içine kopyası eklenmemiştir).
- Yeni seri görev kaydı: `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md`
