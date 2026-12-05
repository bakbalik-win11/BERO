# 2026-12-05 — FNIRSI ile SCT / gerilim trafosu dalga ve yük gözlemleri

## 1. Amaç ve kapsam

Bu kayıt, 2026-12-05 tarihli masaüstü çalışmasında FNIRSI 2D15P osiloskop ekranlarından yapılan görsel gözlemleri ve kullanıcının deney sırasında verdiği açıklamaları korur.

Amaç bu aşamada ADS1115 ölçümü yapmak, faz açısı hesaplamak, PF üretmek, formül/katsayı çıkarmak veya yazılımı değiştirmek değildir. Amaç, gerilim referansı olarak kullanılan izole trafonun sinyali ile SCT akım sensörünün çıkışını aynı zaman ekseninde görerek dalga biçimlerini ve aralarındaki görünür zaman ilişkisini incelemektir.

## 2. Deney düzeneği ve kullanıcı açıklamaları

- Cihaz: FNIRSI 2D15P osiloskop.
- İki kanal aynı ekranda izlenerek gerilim trafosu sinyali ile SCT çıkış sinyali karşılaştırıldı.
- Kullanıcı, osiloskopta görülen kablonun ADS1115'e gidecek kablo olduğunu; bu aşamada ADS1115 ile ölçüm yapılmadığını açıkça belirtti.
- Bu çalışma sırasında ADC'ye veri aktarımı, ESP32 ölçümü, yazılım hesabı, PF hesabı veya formül uygulaması yapılmadı.
- Kullanıcı bir aşamada kettle yükünün yaklaşık **0,682 A** olduğunu bildirdi. Kettle'ın elektronik devre içeren bir yük olduğu belirtildi.
- Daha sonra aynı düzenekte ek bir ampul bağlanarak yük artırıldı. Kullanıcı, önceki görüntüdeki düzenek ile bu sonraki görüntünün aynı temel düzenek olduğunu, yalnızca ampul eklendiğini açıkladı.
- Kullanıcı SCT probunu yeniden konumlandırıp/çevirip görüntüyü tekrar aldı. Bu nedenle görüntüler arasında prob teması/konumu değişmiş olabilir.
- Bir noktada probun çıktığı/düzgün temas etmediği düzeltildi. Bu uyarı, o görüntüden çıkarılabilecek genlik ve şekil sonuçlarının dikkatli yorumlanmasını gerektirir.

## 3. Osiloskop ekranlarından korunan gözlemler

- Ekranlarda yaklaşık 50 Hz temel şebeke frekansına karşılık gelen dalga görüntüleri görüldü. Bazı ekranlarda otomatik frekans ölçümü yaklaşık 49,98–50,02 Hz bandında gösterildi.
- Gerilim referansı ve SCT çıkışı arasında görünür bir zaman/faz farkı olduğu kullanıcı tarafından özellikle incelendi. Bu çalışma sırasında faz farkı sayısal bir sonuca dönüştürülmedi.
- Görüntülerde sinyal genlikleri ve şekilleri yük/prob koşuluna göre değişiyor. Birden fazla yakalamada dalga şekli sinüse yakın; bazı yakalamalarda tepe çevresinde sivrilme, küçük bozulma veya düzensizlikler görülüyor.
- Osiloskopun otomatik frekans ölçümü bazı yakalamalarda 50 Hz dışı değerler gösterdi. Ekran görüntüsündeki kanal/sinyal ve ölçüm koşulları her seferinde aynı olmadığından bu otomatik değerler doğrudan sensörün gerçek frekansı olarak kabul edilmedi.
- Bir yakalamada imleçler arasında 1,40 ms fark; başka bir yakalamada 6,40 ms fark gösterildi. Bunlar farklı ekran/prob/kurulum anlarına aittir; tek bir faz gecikmesi sonucu olarak birleştirilmemeli veya PF hesabına taşınmamalıdır.
- Kullanıcı, SCT dalgasının önceki görüntüye göre farklı göründüğünü belirtti; probun yeniden çevrilmesi/yerleştirilmesi sonrasında yeni görüntü alındı.
- Son yük artışı görüntüsünden sonra kullanıcı, önceki yorumun doğru olduğunu teyit etti: yük arttıkça SCT dalgası gerilim referansı dalgasına daha çok yaklaşıyor görünmektedir. Bu, şimdilik yalnızca görsel bir ön gözlemdir; sayısal doğrulama değildir.

## 4. Yük değişimi sırasındaki gözlem

1. Kettle elektronik devresi bulunan yük olarak kullanıldı; kullanıcı akımı yaklaşık 0,682 A olarak bildirdi.
2. Aynı temel düzenekte bir ampul daha eklendi ve yük artırıldı.
3. Yük artışından sonraki osiloskop görüntüsünde iki dalganın şekillerinin birbirine daha çok yaklaştığı izlenimi oluştu.
4. Kullanıcı sonradan bu gözlemin doğru olduğunu teyit etti.
5. Bu gözlem, SCT'nin düşük akım koşullarında daha farklı/bozuk görünmesi ve akım yükseldikçe daha düzenli görünmesi hipotezini destekleyebilir; ancak prob yerleşimi, yükün elektronik yapısı ve dalga şeklinin yükle değişmesi gibi etkenler ayrıştırılmış değildir.

## 5. Bu çalışmadan çıkarılabilecek tecrübe

- Osiloskop, yalnızca RMS veya DMM sayılarıyla fark edilmeyen dalga şekli ve zaman ilişkisini görmeyi sağlıyor.
- SCT çıkışının değerlendirilmesinde yalnızca genliğe değil; dalga şeklinin simetrisine, tepe biçimine, sıfır geçişlerine ve gerilim referansına göre zaman konumuna da bakılmalı.
- Probun teması ve konumu ölçümün parçasıdır. Probun çıkması veya yeniden çevrilmesi, görüntüler arasında doğrudan karşılaştırmayı bozabilir.
- Kettle gibi elektronik devre içeren yükler, dirençsel ampul yükünden farklı akım dalga biçimi oluşturabilir. Yük değişirken yalnız akım genliği değil dalga şekli de değişebilir.
- Yük artırıldığında SCT dalgasının referansa yaklaşması, daha yüksek sinyal seviyesinde görünürlüğün/şekil kararlılığının artabileceği hipotezini güçlendiriyor; tek başına sensörün faz hatasının azaldığını kanıtlamıyor.
- Bu aşamada faz farkını düzeltmek için yazılıma katsayı veya ampirik formül eklemek için kanıt yoktur.

## 6. Ölçüm ve yorum sınırları

- Ekran fotoğraflarının tümünde kanal ölçekleri, prob konumu, prob x1/x10 ayarı ve ölçüm bağlantıları kesin biçimde aynı olarak doğrulanmış değildir.
- Görsellerden okunan otomatik RMS/frekans değerleri farklı kanallara ve farklı ölçeklere aittir; kanal kimliği ve prob çarpanı kesinleştirilmeden sensör çıkış değeri olarak kullanılmamalıdır.
- Bu nedenle bu raporda görüntülerden yeni bir akım-gerilim oranı, faz açısı, PF veya kalibrasyon katsayısı hesaplanmamıştır.
- Kettle akımı olan 0,682 A, kullanıcı tarafından bildirilen yük bilgisidir; osiloskop fotoğrafından türetilmiş değildir.
- Sonuçlar ön gözlem statüsündedir. Aynı yükte tekrarlı ve sabit prob bağlantılı yakalamalar gereklidir.

## 7. Kararlar

- ADS1115 bu gözlem serisinin parçası değildir; ADC okuması yapılmadı.
- ESP32/ESPHome kodu, ADS1115 yapılandırması, SCT kalibrasyonu, V1.6 K(x), PF hesabı veya herhangi bir katsayı değiştirilmedi.
- Şu aşamada amaç yalnızca ham dalga biçimlerini karşılaştırmaktır; hesap/formül/kalibrasyon aşamasına geçilmemiştir.
- Bir sonraki gözlemde prob bağlantıları ve CH1/CH2 sinyal eşlemesi ekran fotoğrafıyla birlikte açıkça kaydedilmeli; aynı yükte prob sabit tutularak tekrar alınmalıdır.
- Sonrasında aynı düzenekte yük basamağı değiştirilerek SCT dalga biçiminin tekrarlanabilir biçimde nasıl değiştiği gözlenebilir.

## 8. Durum

**Durum: Ön gözlem kaydedildi; deney serisi açık.**

Bu rapor, kullanıcının açıklamaları ve osiloskop fotoğraflarından yapılan görsel okumaları belgelendirir. Ham osiloskop dosyası, otomatik ölçüm dışa aktarımı veya eşzamanlı DMM/PZEM veri seti bu rapora eklenmemiştir. Bu nedenle sayısal faz/PF veya kalibrasyon sonucu iddia edilmez.
