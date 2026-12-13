# Waveshare ESP32-S3-Relay-6CH

## BERO donanım kaydı

- **Üretici / ürün:** Waveshare Industrial 6-Channel ESP32-S3 WiFi Relay Module
- **BERO envanter durumu:** Kullanıcı tarafından satın alındığı bildirildi.
- **Eldeki miktar:** 2 adet
- **Kayıt tarihi:** 2026-12-13
- **Planlanan kullanım:** Havalandırma klapeleri ve gerektiğinde benzer iki yönlü motorlu aktüatörlerin kontrolü.
- **İşlemci:** ESP32-S3 (ürün adı ve kart üzerindeki işaretleme)
- **Röle çıkışları:** 6 kanal
- **Haberleşme:** Kullanıcının ürün üzerinde RS485 bulunduğunu teyit ettiği bildirildi. RS485 transceiver, pin eşlemesi ve elektriksel özellikler kart dokümanı/incelemesiyle ayrıca doğrulanacak.
- **Kablosuz:** Wi-Fi donanım desteği var; BERO mimarisinde normal çalışma için Wi-Fi bağımlılığı öngörülmüyor.

## BERO'daki olası kullanım

Bir klape motoru açma ve kapama için iki ayrı röle çıkışı kullanıyorsa, bir kart teorik olarak üç bağımsız iki yönlü klapeyi kontrol edebilir. İki kartla teorik kapasite altı klapeye çıkar.

Bu kapasite, motorların elektriksel bağlantısı ve kart röle kontaklarının motor yüküne uygunluğu doğrulanmadan kesin tasarım/kabul sonucu değildir.

## Kontrol ve doğrulama notları

- Açma ve kapama yönleri yazılımda karşılıklı kilitlenecek; iki yön aynı anda enerjilenmeyecek.
- Motor çalışma süresi sınırlandırılacak.
- Konum geri bildirimi yoksa gerçek klape konumu değil, yalnızca komut ve tahmini hareket süresi izlenebilecek.
- Röle kontaklarının motorun gerilim, akım ve özellikle endüktif yük karakterine uygunluğu doğrulanacak.
- RS485 pinleri, transceiver modeli, izolasyon durumu, besleme aralığı ve röle kontak değerleri kartın üretici dokümanı ve fiziksel incelemeyle kayda geçirilecek.
- Henüz BERO firmware'i, RS485 haberleşme testi veya klape motoruyla fiziksel çalışma testi yapılmadı.

## Durum

**Satın alındı — BERO kullanımına aday.** Donanım envanterine iki adet olarak eklendi. Teknik doğrulama ve uygulama testleri bekliyor.
