# Waveshare Modbus RTU Analog Output 8CH

## BERO donanım kaydı

- **Üretici / ürün:** Waveshare Industrial 8-Channel Analog Output Module
- **Kart üzerindeki tanım:** Modbus RTU Analog Output 8CH (B)
- **Tedarikçi kodu:** 26211
- **SKU:** MP03002
- **Envanter miktarı:** 1 adet
- **Envanter kaynağı:** Kullanıcının 2026-12-13 tarihli bildirimi ve paylaştığı ürün görseli
- **Durum:** Kullanıcı tarafından elinde olduğu / envantere eklenmesi istendiği bildirildi.
- **Analog çıkış:** 8 kanal (AO1–AO8)
- **Çıkış aralığı:** 0–10 V (cihaz üzerindeki etikete göre)
- **Haberleşme:** RS485, Modbus RTU (cihaz üzerindeki etikete göre)
- **Besleme etiketi:** Görselde 7–36 V olarak işaretlenmiş.

## BERO'daki olası kullanım

Makro tarafından RS485/Modbus RTU üzerinden komutlanabilen analog gerilim çıkışları sağlamak. Özellikle 0–10 V kontrol girişi kabul eden uygun fan sürücüleri, motor sürücüleri, damper aktüatörleri veya diğer HVAC ekipmanları için adaydır.

## Doğrulama bekleyenler

- Her kanalın çıkış gerilim aralığı, çözünürlüğü ve doğruluğu.
- Kanal başına izin verilen çıkış akımı ve yük empedansı.
- Çıkışların birbirinden ve RS485/beslemeden izolasyon durumu.
- Analog çıkışların güç kesilmesi, haberleşme kaybı ve yeniden başlatma sırasındaki varsayılan davranışı.
- Modbus RTU baud hızı, parity, slave adresi, register haritası ve ölçekleme.
- Ürün dokümanında desteklenen çıkış aralığı ve donanım revizyonu.
- Henüz BERO RS485 ağına bağlanmadı; gerilim ölçümü, register yazma ve gerçek yük testi yapılmadı.

## Mimari not

Bu modül BERO'nun RS485 ana omurgasına bağlanabilecek hazır bir 8 kanallı analog çıkış birimidir. 0–10 V girişli ekipmanların devir veya konum komutlarında kullanılabilir; ancak bağlı cihazın giriş empedansı, izolasyon ve fail-safe davranışı doğrulanmadan doğrudan saha uygulamasına alınmayacaktır. Bu ürünün Modbus RTU kullanması, BERO'nun bütün haberleşme protokolünün kesin olarak Modbus RTU seçildiği anlamına gelmez.

## Durum

**Envantere 1 adet eklendi — Modbus ve analog çıkış doğrulaması bekliyor.**
