# Waveshare Modbus RTU Analog Input 8CH

## BERO donanım kaydı

- **Üretici / ürün:** Waveshare Industrial 8-Channel Analog Signal Acquisition Module
- **Kart üzerindeki tanım:** Modbus RTU Analog Input 8CH
- **Tedarikçi kodu:** 25821
- **SKU:** MP03375
- **Envanter miktarı:** 2 adet
- **Envanter kaynağı:** Kullanıcının 2026-12-13 tarihli bildirimi ve paylaştığı ürün görseli
- **Durum:** Kullanıcı tarafından elinde olduğu / envantere eklenmesi istendiği bildirildi.
- **Analog giriş:** 8 kanal (AI1–AI8)
- **Görselde belirtilen giriş modları:** 0–5 V, 1–5 V, 0–20 mA ve 4–20 mA
- **Haberleşme:** RS485, Modbus RTU (cihaz üzerindeki etikete göre)
- **Besleme etiketi:** Görselde 7–36 V olarak işaretlenmiş.

## BERO'daki olası kullanım

RS485 üzerinden makroya raporlanacak analog sensör ölçümlerini toplamak. Özellikle 4–20 mA veya 0–20 mA endüstriyel transmitterler; uygun aralıkta çalışan basınç, debi, seviye ve diferansiyel basınç sensörleri için adaydır. 0–5 V veya 1–5 V çıkışlı sensörler de giriş modu ve elektriksel uyumluluk doğrulanırsa bağlanabilir.

## Doğrulama bekleyenler

- Her kanalın giriş modu seçiminin nasıl yapıldığı (donanımsal anahtar/jumper/yazılım konfigürasyonu).
- Giriş empedansı, izin verilen maksimum gerilim/akım ve kanal koruması.
- Kanal-kanal ve giriş-RS485/besleme izolasyonu.
- Akım girişinde loop beslemesinin harici mi olduğu; modülün transmitter besleyip beslemediği.
- ADC çözünürlüğü, doğruluk, örnekleme hızı ve ölçüm filtreleme özellikleri.
- Modbus RTU baud hızı, parity, slave adresi, register haritası ve ham değer ölçekleme.
- Görseldeki 7–36 V besleme etiketinin üretici dokümanıyla doğrulanması.
- Henüz BERO RS485 ağına bağlanmadı; akım/gerilim kalibrasyonu veya sensör testi yapılmadı.

## Mimari not

Bu modül BERO'nun RS485 omurgasına bağlanabilecek hazır bir analog veri toplama birimidir. 4–20 mA endüstriyel sensörler için özellikle kullanışlı olabilir. Ancak sensörün iki telli/dört telli yapısı, loop beslemesi ve modül giriş bağlantısı doğrulanmadan saha bağlantısı yapılmayacaktır. Bu ürünün Modbus RTU kullanması, BERO'nun tüm haberleşme protokolünün kesin olarak Modbus RTU seçildiği anlamına gelmez.

## Durum

**Envantere 2 adet eklendi — giriş konfigürasyonu, Modbus ve analog ölçüm doğrulaması bekliyor.**
