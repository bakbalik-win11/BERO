# Modül 2 kod/YAML başlık standardı

Bu şablon her yeni Modül 2 kod sürümünde kullanılır. Kodun başına, kod yorumları olarak aktarılır; YAML'a Markdown başlıkları doğrudan yapıştırılmaz.

## Zorunlu açıklama alanları

- **Proje / modül / geliştirme kolu:** PREBERO / Modül 2 / ilgili hedef
- **Görev kimliği:** MOD2-GRVxxx
- **Kod sürümü ve test durumu:** Vx.y / GELİŞTİRME, TEST EDİLDİ, DOĞRULANDI veya KARARLI
- **Amaç:** Bu kod hangi sorunu çözüyor, hangi ölçümü veya kontrolü yapıyor?
- **Kapsam dışı:** Bu kodun yapmadığı veya henüz iddia etmediği işler
- **Fiziksel ESP kimliği ve sabit ESPHome adı:** Envanterdeki gerçek kimlik; bilinmiyorsa ATANMADI
- **Donanım:** Kart, sensör, ADC, dönüştürücü ve referans cihazların gerçek modeli
- **Bağlantılar:** GPIO, I²C/SPI/UART, ADC kanalları, RS485 A/B, besleme, GND ve sinyal yönü
- **Çalışma parametreleri:** SPS, pencere, güncelleme, kazanç, eşik, katsayı, filtre ve zaman aşımı
- **Beklenen davranış:** Gözlenebilir entity, paket, log veya çıkış davranışı
- **Güvenlik ve sınırlamalar:** Şebeke/izolasyon uyarıları, bilinen hatalar ve doğrulanmamış varsayımlar
- **İlgili kanıt:** Önceki sürüm, görev, deney, rapor ve ham veri bağlantıları

## YAML yorum başlığı örneği

Aşağıdaki örnek alanlar doldurulmadan kod teslim edilmez:

```yaml
# PROJE       : PREBERO / BERO
# MODÜL       : MODÜL 2 – MASAÜSTÜ GELİŞTİRME LABORATUVARI
# GELİŞTİRME  : [ÇAMAŞIR MAKİNESİ / BULAŞIK MAKİNESİ / GENEL ARAŞTIRMA]
# GÖREV       : MOD2-GRVXXX
# KOD SÜRÜMÜ  : V1.0
# TEST DURUMU : GELİŞTİRME
#
# AMAÇ:
#   [Kodun yaptığı iş ve cevapladığı teknik soru]
#
# DONANIM:
#   [ESP, sensör, ADC ve diğer gerçek bileşenler]
#
# BAĞLANTILAR:
#   [GPIO/I2C/SPI/UART/RS485 A-B/besleme/GND]
#
# PARAMETRELER:
#   [Örnekleme, pencere, kazanç, katsayı, filtre vb.]
#
# BEKLENEN DAVRANIŞ:
#   [Gözlenebilir çıktı ve normal çalışma]
#
# SINIRLAMALAR:
#   [Doğrulanmamış noktalar, bilinen hatalar, güvenlik]
#
# KANIT:
#   [İlgili log, rapor ve önceki sürüm yolları]
```

**Kural:** Bilinmeyen bağlantı, pin, parametre veya test sonucu uydurulmaz. Kod değiştiğinde yeni sürüm dosyası açılır; eski sürüm geriye dönük değiştirilmez.
