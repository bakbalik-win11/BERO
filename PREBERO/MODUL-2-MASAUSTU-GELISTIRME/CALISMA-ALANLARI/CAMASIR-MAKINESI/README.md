# Çamaşır Makinesi – Modül 3 ürün geliştirme alanı

**Durum:** Modül 3 ürün hedefi tanımlı; geliştirme şu anda Masaüstü Modül 2 laboratuvarında sürüyor. Modül 3 henüz ürün olarak kabul edilmedi ve saha yaşamına açılmadı.

## Amaç

Çamaşır makinesinin program ve çalışma aşamalarını elektriksel davranıştan başlayarak; doğrulanırsa ses ve titreşim gibi ek kanallarla tanımak ve uygun bildirimler üretmek.

## Geliştirme kapsamı

- Akım ölçüm zinciri ve kalibrasyonun geliştirilmesi.
- PF/ZMPT etkisinin araştırılması; kanıtlanmadan nedensellik veya düzeltme iddiası yapılmaması.
- Ses/titreşim kanallarının bağımsız toplanması ve zaman eşlemesi.
- Veri penceresi, özellik çıkarımı ve program/aşama sınıflandırma yaklaşımı.
- Donanım, ESP32 kaynakları, haberleşme ve saha güvenilirliği.

## Kod dosyası zorunlu başlıkları

Her kod/YAML dosyası; amaç, beklenen çıktı, görev kimliği, sürüm/test durumu, fiziksel ESP kimliği, sensör/ADC modeli, gerçek GPIO/I²C/SPI/UART bağlantıları, besleme/GND, örnekleme ve pencere parametreleri, katsayı/filtre, beklenen davranış ve bilinen sınırlamaları açıklamalıdır.

## Test raporu zorunlu içeriği

Her rapor; deney sorusu, kod sürümü ve dosyası, donanım/bağlantı düzeni, makine programı/yük/koşul, yöntem, gerçek log ve veri kaynakları, temsili log satırları, satırların yorumu, ölçüm/analiz sonucu, başarı veya başarısızlık kararı, belirsizlikler ve sonraki adımı içermelidir.

## Ürünleştirme kapısı

Geliştirme tamamlandığında Modül 2'deki kod sürümleri, ham veriler, loglar, deneyler, başarısız denemeler, raporlar ve kararlar ayrı bir **Modül 3 Gelişim Raporu** içinde derlenecek. Kaynak dosyalar taşınmadan bağlantılarla izlenebilir kalacak. Ürün ancak önceden tanımlanmış kabul kriterleri ve tekrarlanabilir testler sağlandığında Modül 3 ürün/saha yaşamına açılacak.

## Tarihsel kaynaklar

Eski MOD3-AKM001 görev kimliği ve rapor yolu değiştirilmez. Eski kayıt, 2026-11-22 tarihli V1.6 uzun pamuklu program deneyinin tarihsel izidir; ürünleşme onayı değildir.

- [Tarihsel MOD3-AKM001 görev kaydı](../../../../MODUL-3-CAMASIR-MAKINESI/GOREVLER/MOD3-AKM001/GOREV.md)
- [Modül 3 hedefleri ve yaşam döngüsü](../../../../MODUL-3-CAMASIR-MAKINESI/HEDEFLER.md)
- [Modül 2 ana indeks](../../README.md)
