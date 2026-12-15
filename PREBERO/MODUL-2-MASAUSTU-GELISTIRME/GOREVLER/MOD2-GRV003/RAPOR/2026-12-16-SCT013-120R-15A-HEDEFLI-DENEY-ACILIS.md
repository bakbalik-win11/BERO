# SCT013 120 Ω — 15 A sınıfı hedefli modifikasyon deneyi

- **Deney tarihi:** 2026-12-16 (planlanan; fiziksel çalışma henüz yapılmadı)
- **Görev:** MOD2-GRV003
- **Durum:** AÇIK — hazırlık/deney planı
- **Başlangıç sensörü:** SCT013 100 A / 1 V
- **Planlanan değişiklik:** Kart üzerindeki mevcut 220 Ω ve 22 Ω dirençleri birlikte söküp yerine tek 120 Ω, 1206, ¼ W direnç takmak.
- **Hedef:** Aynı çekirdek ve sarım yapısını koruyarak yaklaşık 15–16 A kullanım hedefli prototip elde etmek. Bu hedef henüz doğrulanmış ölçüm aralığı değildir.

## 1. Önceki 5A deneyiyle ilişki

390 Ω takılan SCT013 prototipinin düşük akım algılama deneyi 2026-12-15 tarihinde kullanıcı kabul ölçütüne göre BAŞARILI/KAPALI olarak raporlandı. HA CSV'sinde 181 sayısal BERO Irms kaydı, 0,027526 A ortalama ve 0,022342–0,032617 A aralığı bulundu. Bu kapanış yalnız düşük akım algılaması içindir; 5–6 A / 1 V tam ölçek, doğruluk ve doğrusallık doğrulanmadı. Bu yeni 120 Ω deneyi ayrı bir alt çalışmadır; 5A deneyi yeniden açılmamaktadır.

## 2. Teorik ön hesap ve sınırı

Önceki 390 Ω prototip için konuşulan 5–6 A hedefi varsayımıyla direnç oranı:
- 5 A × 390/120 = 16,25 A
- 6 A × 390/120 = 19,5 A

Bu nedenle 120 Ω, yaklaşık 15–16 A hedefi için aday değer olarak seçildi. Ancak 390 Ω prototipin 5–6 A / 1 V tam ölçek davranışı ölçülerek doğrulanmadığından bu oran yalnız teorik ön kestirimdir. 120 Ω'un 15–16 A'da 1 V RMS üreteceği veya sensörün bu akımı güvenle/doğrusal ölçebileceği iddia edilmez.

## 3. Deneyin amacı

120 Ω ile modifiye edilen SCT013'ün:
1. Düşük ve orta yüklerde geçerli, tekrarlı akım verisi üretip üretmediğini,
2. Ütü gibi rezistif yükte PZEM ve ZMCT206-1500 ile tutarlı davranıp davranmadığını,
3. Akım yükselirken ADC clipping/doyum, ölçüm geçersizliği veya veri kesilmesi yaşayıp yaşamadığını,
4. Burden direnci ve sensör kartında anormal ısınma olup olmadığını
incelemek.

## 4. Yarınki fiziksel işlem ve test sırası

1. Deney için ayrılan SCT013 100 A / 1 V sensörün etiketini ve kartın mevcut durumunu fotoğraflayıp kaydet.
2. Sensör devreden ayrılmış ve enerjisizken mevcut 220 Ω + 22 Ω dirençleri doğrula.
3. İki direnci birlikte sök; tek 120 Ω, 1206, ¼ W direnç tak.
4. Lehim, pad, kısa devre ve gerçek direnç değerini enerjisiz durumda kontrol et.
5. Sekonder/burden yolunun kesintisiz olduğunu doğrula. Primerden akım geçerken CT sekonderi hiçbir koşulda açık devre bırakılmayacak.
6. İlk denemeyi uygun izolasyonlu, korumalı test düzeneğinde ve düşük akımdan başlayarak yap.
7. Ütü yükünde akımı kademeli artır; PZEM, ZMCT206-1500 ve BERO ölçümlerini mümkün olduğunca aynı zaman penceresinde kaydet.
8. Her kademede BERO Irms, ham ADC/RMS, örnek sayısı/SPS, geçerlilik, clipping/timeout/I²C hata tanılarını; PZEM akımını; süreyi ve sıcaklık/gözlemi kaydet.
9. 16 A civarına doğru test ancak önceki basamaklar güvenli ve doyumsuzsa ilerletilir. Sigorta değeri sensörün ölçüm kapasitesini veya devre güvenliğini tek başına kanıtlamaz.
10. Test sonunda dirençte/kartta ısınma, lehim ve kablo durumunu tekrar kontrol et.

## 5. Bağlantı ve güvenlik notları

- Mevcut BERO test platformu ve ADS1115 bağlantı düzeni, fiziksel pinler ve bağlantı fotoğrafı doğrulandıktan sonra kullanılacak; bu rapor yeni pin eşlemesi varsaymaz.
- CT yalnız tek bir yalıtılmış iletkeni çevrelemeli; faz ve nötr birlikte kelepçelenmemeli.
- Sekonder/burden devresi primer akımı varken açık bırakılmamalı.
- ADS1115 girişlerinde mutlak pin sınırları ve seçilen PGA aralığı aşılmamalı; clipping görülürse yük artırılmamalı.
- Şebeke testleri yalnız uygun koruma, izolasyon ve yetkin çalışma koşullarında yapılmalı. Osiloskop toprak klipsi şebeke/primer tarafına bağlanmamalı.

## 6. Kayıt ve kabul ölçütü

- Gerçek fotoğraflar, ölçülen direnç değeri, test yükü/kademesi, PZEM/ZMCT/BERO zaman damgalı değerleri, gerçek ESPHome logu ve varsa HA CSV arşivlenecek.
- Log örneği ancak cihazdan gerçekten alınırsa “gerçek log” olarak kaydedilecek; örnek/şablon log gerçek veri gibi sunulmayacak.
- İlk kabul: düşükten yüksek yüke doğru kesintisiz ve geçerli veri üretmesi, ADC doyumuna girmemesi ve anormal ısınma göstermemesi.
- 15–16 A / 1 V tam ölçek, doğrusallık, doğruluk ve sürekli çalışma onayı için ayrıca sekonder Vrms ölçümü ve tekrarlı yük noktaları gerekir.
- Deney tamamlanana kadar katsayı, BERO final YAML ve M2-REF-01 değiştirilmeyecek.

## 7. Başlangıç durumu

Bu kayıt yalnız deneyin açılış planıdır. 120 Ω fiziksel olarak takılmadı, ütü testi yapılmadı, YAML derlenmedi/yüklenmedi, runtime logu veya CSV üretilmedi. Deney sonucu henüz yoktur.
