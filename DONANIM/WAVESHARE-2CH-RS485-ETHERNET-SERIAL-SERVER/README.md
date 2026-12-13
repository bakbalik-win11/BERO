# Waveshare 2-Channel RS485 to RJ45 Ethernet Serial Server

## BERO donanım kaydı

- **Üretici / ürün:** Waveshare 2-Channel RS485 to RJ45 Ethernet Serial Server
- **Cihaz üzerindeki tanım:** 2-CH RS485 TO ETH (B)
- **Tedarikçi kodu:** 24962
- **SKU:** MP02812
- **Envanter miktarı:** 1 adet
- **Envanter kaynağı:** Kullanıcının 2026-12-13 tarihli bildirimi ve paylaştığı ürün görseli
- **Durum:** Kullanıcı tarafından elinde olduğu / envantere eklenmesi istendiği bildirildi.
- **Seri arayüz:** 2 kanal RS485 (ürün adı ve cihaz etiketi)
- **Ağ arayüzü:** RJ45 Ethernet

## BERO'daki olası kullanım

RS485 saha cihazlarını Ethernet üzerinden yerel makro bilgisayara veya yerel ağa erişilebilir kılmak için seri-Ethernet ağ geçidi adayıdır. Özellikle RS485 hattındaki saha ekipmanlarının merkezi bilgisayar tarafından ağ üzerinden izlenmesi için değerlendirilebilir.

## Mimari notlar

- BERO'nun saha haberleşmesinde RS485 ana omurga olarak planlanıyor.
- Bu cihaz RS485'i ortadan kaldırmaz; RS485 seri hattını Ethernet tarafına taşımaya yarayan bir geçit olarak değerlendirilir.
- Ethernet bağlantısı yerel ağ içinde kullanılabilir; internet erişimi BERO'nun normal çalışması için zorunlu değildir.
- Cihazın iki RS485 kanalının birbirinden bağımsız çalışma biçimi ve kanal başına seri ayarları doğrulanmalıdır.

## Doğrulama bekleyenler

- Cihazın tam donanım revizyonu ve besleme gereksinimi.
- Desteklenen çalışma modları (ör. TCP sunucu/istemci, UDP, sanal COM veya varsa Modbus TCP/RTU geçiş biçimi); ürün dokümanından doğrulanacak.
- İki RS485 kanalının izolasyon durumu, A/B terminal pinlemesi ve hat sonlandırma/bias gereksinimleri.
- Baud hızı, parity, stop bit ve ağ yapılandırma seçenekleri.
- BERO yerel ağında bağlantı, seri veri aktarımı ve eşzamanlı iki kanal testi.
- Henüz BERO ağına kurulmadı; haberleşme testi yapılmadı.

## Durum

**Envantere 1 adet eklendi — ağ/seri haberleşme yapılandırması ve saha testi bekliyor.**
