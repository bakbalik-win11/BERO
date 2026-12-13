# Waveshare Modbus PoE ETH Relay 30CH

## BERO donanım kaydı

- **Üretici / ürün:** Waveshare 30-Channel Ethernet Relay Module
- **Kart üzerindeki tanım:** Modbus PoE ETH Relay 30CH
- **Tedarikçi kodu:** 27928
- **SKU:** MP03235
- **Envanter miktarı:** 1 adet
- **Envanter kaynağı:** Kullanıcının 2026-12-13 tarihli bildirimi ve paylaştığı ürün görseli
- **Durum:** Kullanıcı tarafından elinde olduğu / envantere eklenmesi istendiği bildirildi.
- **Röle çıkışları:** 30 kanal (ürün adından ve kart üzerindeki tanımdan)
- **Ağ bağlantısı:** Ethernet
- **Besleme:** Ürün adında PoE ibaresi bulunuyor; PoE standardı ve alternatif besleme seçenekleri üretici dokümanından doğrulanacak.
- **Kontrol protokolü:** Kart üzerinde Modbus ibaresi bulunuyor; Ethernet üzerinden Modbus TCP desteği ve diğer çalışma modları doğrulanacak.

## BERO'daki olası kullanım

Makro katmanından yerel Ethernet ağı üzerinden çok sayıda röle çıkışını yönetmek için aday. Aydınlatma grupları, yardımcı kontaktör bobinleri, sinyalizasyon ve uygun elektriksel özelliklere sahip diğer aç/kapat yükleri için değerlendirilebilir.

## Mimari notlar

- Bu cihaz Ethernet tabanlı bir saha modülüdür; BERO'nun RS485 ana omurgasına doğrudan bağlanan bir RS485 modülü olarak kaydedilmemiştir.
- Yerel Ethernet segmentinde kullanılabilir; internet erişimi BERO'nun normal çalışması için tasarım gereği zorunlu değildir.
- Makrodan komut alması, mikro birimlerin yerel karar verme yeteneğini ortadan kaldırmamalıdır.
- Yüksek güçlü veya endüktif yükler doğrudan bağlanmadan önce röle kontak değerleri ve uygun ara kontaktör/sürücü gereksinimi kontrol edilmelidir.

## Doğrulama bekleyenler

- Röle kontaklarının AC/DC gerilim ve akım sınırları; dirençli ve endüktif yük değerleri.
- Kontakların NO/NC/COM düzeni ve kanal izolasyonu.
- PoE standardı (802.3af/at/bt), gerçek güç ihtiyacı ve PoE dışı besleme seçeneği.
- Ethernet protokolü: Modbus TCP, TCP/UDP komut arayüzü veya üreticiye özgü protokol.
- Modbus register haritası, cihaz IP yapılandırması ve kimlik/adres ayarları.
- Güç veya haberleşme kaybında rölelerin varsayılan/fail-safe durumu.
- Henüz BERO yerel ağına bağlanmadı; röle, ağ ve yük testleri yapılmadı.

## Durum

**Envantere 1 adet eklendi — Ethernet/PoE, protokol ve röle elektriksel özellikleri doğrulaması bekliyor.**
