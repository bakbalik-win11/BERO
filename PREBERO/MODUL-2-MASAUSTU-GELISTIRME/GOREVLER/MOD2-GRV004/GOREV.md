# MOD2-GRV004 — ESP32-S3 RS485/WLED çok kanallı LED kontrol araştırması

- **Açılış tarihi:** 2026-12-24
- **Durum:** AÇIK — donanım tedarik kararı verildi; satın alma/teslim alma ve fiziksel test henüz doğrulanmadı.
- **Geliştirme alanı:** PREBERO / Modül 2 – Masaüstü Geliştirme Laboratuvarı.
- **Donanım adayı:** 2 adet Waveshare ESP32-S3-RS485-WLED (SKU 35580).
- **Hedef kapasite:** Kart başına 2 LED veri çıkışı; toplam 2 kart ile 4 bağımsız LED veri kanalı hedefi.
- **Ürünleşme sınırı:** Bu görev yazılım, haberleşme ve masaüstü doğrulama çalışmasıdır. İki odanın tavan LED şeritleri, LED güç kaynakları, alüminyum profilleri ve saha montajı BERO ürün aşamasına bırakılmıştır.

## 1. Amaç

Waveshare ESP32-S3-RS485-WLED kartını BERO'nun ilerideki kablolu aydınlatma altyapısında kullanabilmek için PREBERO ortamında incelemek; RS485 üzerinden Wi-Fi gerektirmeyen merkezi kontrolü, iki kartın adreslenmesini ve toplam dört LED veri çıkışının yazılım tarafından bağımsız yönetilebilirliğini doğrulamak.

İlk kullanım hedefi iki ayrı odada bağımsız animasyonlu tavan aydınlatmasıdır. Ancak bu görev sırasında gerçek oda LED şeritleri satın alınmayacak veya tavana kurulmayacaktır. Önce kartların ve yazılım mimarisinin masaüstü testleri yapılacaktır.

## 2. Kullanıcı kararı ve kapsam

- Kullanıcı ilk aşamada **2 adet Waveshare ESP32-S3 RS485 & WLED geliştirme kartı** alma kararı bildirdi.
- Her kartta iki LED veri çıkışı bulunduğundan hedef toplam **4 LED kontrol çıkışıdır**. Dört çıkışın birbirinden bağımsız çalışması deneyle doğrulanacaktır.
- Haberleşme için ana tercih **RS485**; Wi-Fi aydınlatma kontrolünün çalışma şartı olmayacaktır.
- Kart üzerindeki ses giriş/çıkış donanımı da envantere alınacak; ses tabanlı efektler ancak temel RS485 ve LED testleri tamamlandıktan sonra ayrı deney olarak değerlendirilecektir.
- İlk aşamada gerçek LED şeritleri ve oda güç kaynakları alınmayacak. Gerekirse laboratuvar doğrulaması için akım sınırlı, kısa test LED'i/uygun test yükü kullanılacaktır.
- BERO'ya geçişte iki oda için LED şerit, bağımsız LED güç kaynakları, sigortalı güç dağıtımı, kablo ve profil seçimi ayrıca yapılacaktır.

## 3. Donanım bilgileri ve henüz doğrulanmamış noktalar

Üretici ürün sayfası: https://www.waveshare.com/esp32-s3-rs485-wled.htm

Üretici dokümantasyonunda belirtilen temel özellikler:
- ESP32-S3 çift çekirdekli 240 MHz.
- 16 MB Flash ve 8 MB PSRAM.
- Wi-Fi 2.4 GHz ve Bluetooth 5.
- RS485 arayüzü; dokümantasyonda TX GPIO17 ve RX GPIO18.
- İki LED veri çıkışı; dokümantasyonda GPIO2 ve GPIO16.
- LED veri lojik seviyesi 5 V.
- Üreticinin belirttiği LED besleme aralığı 5–24 V ve toplam LED çıkış akımı sınırı 8 A; bu sınır harici güç tasarımı yapılırken yeniden incelenecek.
- Ses giriş/çıkış devreleri.

**Dikkat:** Bu özellikler kartın veri sayfasındaki yetenekleridir; BERO firmware'iyle çalıştığı veya dört kanalın aynı anda bağımsız sürüldüğü henüz test edilmiş değildir. WLED'in standart sürümünde RS485 üzerinden BERO/Modbus kontrolünün hazır olduğu varsayılmayacaktır. RS485 protokol entegrasyonu ayrıca geliştirilecektir.

## 4. Deney aşamaları

### GRV004-D01 — Kart envanteri ve USB/firmware başlangıç testi
- İki kartın fiziksel teslimi, model/SKU ve revizyon fotoğrafları.
- USB bağlantısı, seri port tanıma, boot/flash erişimi.
- Üretici örneklerinin ve mevcut firmware seçeneklerinin incelenmesi.
- Her kartın benzersiz donanım kimliği ve test etiketi.

**Kabul:** İki kart ayrı ayrı tanınır; firmware yükleme ve seri log alma yöntemi belgelenir.

### GRV004-D02 — RS485 fiziksel katman testi
- USB–RS485 dönüştürücü ile masaüstü test hattı.
- A/B polaritesi, ortak referans/topraklama yaklaşımı ve sonlandırma.
- İki kartın aynı hatta bağlanması.
- Haberleşme hızı, timeout, CRC ve paket kaybı testleri.

**Kabul:** İki kart aynı RS485 hattında çakışmadan ayrı ayrı sorgulanır ve yanıt verir. Wi-Fi kapalıyken test tekrarlanır.

### GRV004-D03 — BERO Modbus RTU protokolü
- Master: PREBERO test bilgisayarı veya Home Assistant tarafındaki Modbus master.
- Slave adresleri: başlangıç önerisi Kart-1=1, Kart-2=2; test öncesi sabitlenecek.
- Başlangıç seri ayarı önerisi: 19200 baud, 8N1; gerçek donanım testiyle doğrulanacak.
- Register haritası, komut kodları, CRC, hata yanıtları, watchdog ve güvenli varsayılan durum tanımlanacak.
- Register adreslerinin protokolde sıfır tabanlı offset karşılıkları açıkça yazılacak.

**Kabul:** İki kart doğru adrese yanıt verir; yanlış CRC/adres ve timeout durumları doğru ele alınır.

### GRV004-D04 — LED veri çıkışları
- Önce tek kartta tek çıkış.
- Sonra aynı kartta iki çıkışın bağımsız kontrolü.
- Ardından iki kart ve toplam dört çıkış.
- Desteklenen LED protokolü/renk sırası/gerilim türü üretici dokümanı ve gerçek test ile doğrulanacak.
- Dört çıkışın eşzamanlı güncelleme, efekt ve parlaklık davranışı incelenecek.

**Kabul:** Her çıkış diğer üç çıkışın durumunu değiştirmeden bağımsız komut alır. Test edilmemiş kanal sayısı başarılı olarak raporlanmaz.

### GRV004-D05 — Animasyon ve yerel çalışma
- Animasyonlar kart üzerinde yerel yürütülecek; RS485 yalnızca sahne/parametre komutu taşıyacak.
- Sabit renk, beyaz kanal, parlaklık, geçiş, animasyon hızı ve preset davranışı test edilecek.
- RS485 kesilince son güvenli sahnenin korunması ve yeniden bağlantı davranışı belirlenecek.
- Wi-Fi kapalıyken bütün temel işlevler tekrarlanacak.

**Kabul:** Sürekli ağ bağlantısı veya sürekli komut akışı olmadan animasyon kart üzerinde devam eder.

### GRV004-D06 — Ses giriş/çıkış araştırması (ikincil)
- Ses donanımının pinleri, codec/ADC ve örnek firmware'i incelenecek.
- Ses reaktif efektlerin işlemci, bellek ve LED güncellemesine etkisi ölçülecek.
- Bu deney temel RS485/LED kontrol testlerini geciktirmeyecek.

## 5. Yazılım mimarisi seçenekleri

Aşağıdaki seçenekler karşılaştırılacak; karar deney kanıtından sonra verilecek:
1. Standart WLED ve desteklenen kontrol arayüzleri.
2. WLED üzerinde özel entegrasyon/uyarlama ile RS485 komut alımı.
3. ESP-IDF veya Arduino tabanlı BERO firmware'i; LED sürücü kütüphanesi ve Modbus RTU slave.

Öncelik, Wi-Fi gerektirmeyen RS485 komutu ile kart üzerinde yerel animasyon çalıştırmaktır. Standart WLED'in RS485/Modbus desteği varmış gibi varsayım yapılmayacaktır.

## 6. PREBERO test düzeni ve bağlantı notları

- Her iki kartın besleme gerilimi üretici şemasına göre doğrulanmadan enerji verilmeyecek.
- RS485 A/B bağlantısı dönüştürücü ve kart dokümanlarına göre eşleştirilecek; A/B isimlerinin üreticiler arasında farklı kullanımı olabileceği için yalnız isimden hareket edilmeyecek.
- Hat topolojisi zincir olacak; 120 Ω sonlandırma yalnız fiziksel hattın iki ucunda kullanılacak.
- USB-RS485 adaptörü ve test bilgisayarı ilk aşama master olacak.
- LED yükleri için kartın 8 A toplam sınırı aşılmayacak. Harici LED beslemesi ve ortak GND düzeni üretici şemasına göre ayrı tasarlanacak; farklı PSU pozitif çıkışları birbirine bağlanmayacak.
- Uzun tavan kablosu, güç enjeksiyonu, oda PSU'su ve montaj testleri bu PREBERO görevinin dışında; BERO ürün aşamasında yapılacak.

## 7. Kayıt standardı

Her deneyde:
- Deney kimliği, tarih, kart etiketi ve firmware sürümü.
- Tam kaynak kodu ve yapılandırma.
- Derleme komutu, gerçek derleme sonucu ve sürüm bilgisi.
- Gerçek seri logu; örnek log ise açıkça örnek olarak etiketlenecek.
- Log satırlarının teknik yorumu.
- Kablo/pin bağlantıları ve besleme koşulları.
- Başarısızlıklar, hata kodları, ham ölçümler ve karar.
- Bir sonraki deney ve kabul ölçütü.

Başarılı kod, gerçek log ve yorumuyla GitHub'da saklanacaktır. Fiziksel test veya derleme yapılmadıysa tamamlandı denmeyecektir.

## 8. İlk aşama satın alma ve tedarik durumu

- **Planlanan miktar:** 2 adet Waveshare ESP32-S3-RS485-WLED.
- **Ürün kodu:** ESP32-S3-RS485-WLED; satıcı SKU 35580.
- **Tedarik durumu:** Kullanıcı satın alma yönünde karar bildirdi; sipariş verildiği veya ürünlerin teslim alındığı henüz doğrulanmadı.
- **İlk aşamada alınmayacaklar:** Oda LED şeritleri, tavan profilleri ve saha LED güç kaynakları.
- USB–RS485 adaptörü ve masaüstü test için gerekli küçük yardımcı malzemeler, kartların dokümantasyonu incelendikten sonra belirlenecek.

## 9. Mevcut durum ve sonraki adım

- Görev açıldı; donanım henüz teslim alınmış/test edilmiş sayılmaz.
- İlk sonraki adım: iki kartın satın alma/teslim durumunu teyit etmek ve ürün revizyonu/üretici örnek dosyalarını arşivlemek.
- Kartlar geldiğinde D01 ile başlanacak; D01 kapanmadan D02'ye geçilmeyecek.
- BERO saha aydınlatmasına geçiş, PREBERO yazılım ve haberleşme testlerinin kabulünden sonra ayrı karar olarak verilecek.


## 10. Kullanıcının tedarik stratejisi kararı — 2026-12-24

Bu kartların satın alma gerekçesi yalnızca dört LED veri çıkışı değildir. Öncelikli gerekçe, Türkiye'de hazır ürün olarak bulunabilen, RS485 tabanlı ve BERO'nun diğer Modbus cihazlarıyla aynı fiziksel haberleşme mimarisinde kullanılabilecek bir kontrol donanımını olası gelecekteki ithalat/gümrük kısıtları ve tedarik belirsizliği artmadan temin etmektir.

- Satın alma değerlendirmesinde Türkiye içi stok/tedarik edilebilirlik, ürünün tam SKU'su, yerel garanti/iade ve tekrar tedarik olanağı ayrıca izlenecek.
- Kullanıcının hedefi, RS485'i BERO için ortak saha haberleşme omurgası olarak kullanmaktır. Waveshare kartının izole RS485 fiziksel arayüzü bu hedefle uyumludur.
- RS485 fiziksel arayüzü, tek başına Modbus RTU uyumluluğu anlamına gelmez. Kart üzerinde Modbus RTU slave uygulaması veya uygun firmware entegrasyonu geliştirilecek ve test edilecektir.
- İlk parti 2 adet karttır. İki kartın aynı ürün revizyonundan olması ve mümkünse aynı yerel tedarikçiden alınması tercih edilir.
- Güncel web kontrolünde Direnc.net'te SKU 35580 için 1.737,93 TL KDV dahil fiyat listelenmiştir; anlık stok teyidi yapılmamıştır. SAMM Market ürün sayfası 1.740,67 TL gösterirken "Stokta Yok" durumundadır. Bu fiyatlar anlık ve değişebilir; sipariş öncesi satıcıdan iki adet fiziksel stok, teslim süresi, fatura/garanti ve ürün revizyonu teyit edilmelidir.
- Bu kayıt bir tedarik gerekçesi ve kontrol listesidir; sipariş verildiği veya iki kartın rezerve edildiği anlamına gelmez.
