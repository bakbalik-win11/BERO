# Waveshare Modbus RTU IO 8CH — Endüstriyel 8DI / 8DO Modülü

## BERO donanım kaydı

- **Üretici / ürün:** Waveshare Industrial 8-Channel Digital Input and Output Module
- **Kart üzerindeki tanım:** Modbus RTU IO 8CH
- **Tedarikçi kodu:** 26244
- **SKU:** MP03000
- **Envanter miktarı:** 2 adet
- **Envanter kaynağı:** Kullanıcının 2026-12-13 tarihli bildirimi ve paylaştığı ürün görseli
- **Durum:** Kullanıcının elinde olduğu / envantere eklenmesi istendiği bildirildi.
- **Dijital giriş:** 8 kanal (DI1–DI8)
- **Dijital çıkış:** 8 kanal (DO1–DO8)
- **Haberleşme:** RS485, Modbus RTU (ürün görselindeki cihaz etiketine göre)
- **Besleme etiketi:** Görselde 7–36 V olarak işaretlenmiş.

## BERO'daki olası kullanım

- RS485 omurgasına doğrudan bağlanan endüstriyel dijital giriş/çıkış genişletme modülü.
- Kuru kontak, limit anahtarı ve uygun elektriksel seviyedeki saha sinyallerini toplamak.
- Uygun elektriksel özellikleri doğrulandıktan sonra röle/aktüatör sürme veya diğer dijital çıkış görevleri.
- ESP32 mikro hub'larının yanında, belirli saha noktalarında bağımsız I/O modülü olarak kullanmak.

## Doğrulama bekleyenler

- Dijital girişlerin kabul ettiği gerilim aralığı, ortak uç bağlantısı ve izolasyon yapısı.
- Dijital çıkışların tipi (transistör/MOSFET vb.), kanal başına akım/gerilim sınırları ve ortaklama biçimi.
- Besleme akımı ve saha beslemesi gereksinimleri.
- Modbus RTU varsayılan baud hızı, parity, slave adresi ve adres/parametre değiştirme yöntemi.
- RS485 hat sonlandırma ve bias gereksinimleri.
- Henüz BERO RS485 ağına bağlanmadı; Modbus sorgulama, I/O ve yük testi yapılmadı.

## Mimari not

Bu modül RS485/Modbus RTU üzerinden haberleşen hazır bir saha I/O birimidir. BERO'nun mikro birimlerinin tamamının ESP32 olması gerekmez; uygun işlerde bu tür endüstriyel I/O modülleri de kullanılabilir. Modbus RTU'nun BERO genel protokolü olarak kesinleştirildiği anlamına gelmez; bu ürünün kendi haberleşme arayüzü olarak kaydedilmiştir.

## Durum

**Envantere 2 adet eklendi — bağlantı, Modbus ve elektriksel I/O doğrulaması bekliyor.**
