# MOD6-GRV002 — Waveshare USB–RS485 ile Modbus RTU laboratuvar testi

- **Durum:** AÇIK / yalnız plan
- **Donanım:** Waveshare USB TO RS485 USB adaptörü; Raspberry Pi 4 2 GB test istasyonu
- **Terminal etiketleri:** Fotoğrafta GND, A/+, B/- okunuyor; terminal yönü ve bağlı cihazın A/B isimlendirmesi üretici/datasheet ile teyit edilecek.
- **USB-serial yonga:** Bilinmiyor; Linux USB kimliğiyle tespit edilecek.

## Amaç

USB–RS485 adaptörünün Linux tarafından tanınmasını ve güvenli bir test slave'iyle Modbus RTU haberleşmesini doğrulamak.

## Sıra

1. Adaptörü Pi'ye bağla; `lsusb`, `dmesg` ve `/dev/ttyUSB*`/`/dev/ttyACM*` çıktısını kaydet.
2. VID/PID, USB-serial sürücüsü ve port adını belirle.
3. Adaptör terminal etiketlerini ve test cihazı A/B/GND pinout'unu doğrula.
4. Önce düşük baud, bilinen parity ve tek slave ile okuma testi yap.
5. CRC, timeout, yanıt süresi ve tekrar deneme kayıtlarını topla.
6. Başarılı/başarısız ham logları ve yorumunu kaydet.

## Kabul ölçütleri

- Linux adaptörü kararlı şekilde tanır.
- Port izinleri ve sürücü tespit edilir.
- Bilinen slave adresinden tekrarlı geçerli Modbus RTU yanıtı alınır.
- CRC/timeout sayıları ölçülür ve raporlanır.

## Güvenlik ve mimari sınır

Bu laboratuvar adaptörü mevcut BERO saha RS485 omurgasına bağlanmayacaktır. P4 merkezli mimari belgesindeki tek-master kuralı korunur. Önce izole/bağımsız test slave'i kullanılır. A/B polaritesi ve ortak referans gereksinimi doğrulanmadan bağlantı yapılmaz.
