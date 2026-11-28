# YAML / KOD DOSYASI BAŞLIK ŞABLONU

Aşağıdaki başlık, ilgili YAML veya kaynak kod dosyasının en üstüne uyarlanarak eklenir. Pinler ve bağlantılar gerçek düzene göre doldurulur; bilinmeyen bilgi tahmin edilmez.

```yaml
# PROJE       : BERO / PREBERO
# MODÜL       : MODN - [Modül adı]
# GÖREV       : MODN-GRVnnn - [Görev adı]
# FİZİKSEL ESP ENVANTER KİMLİĞİ : [ENV-... / ATANMADI]
# SABİT ESPHOME CİHAZ ADI      : [cihaz-adı / ATANMADI]
# KOD SÜRÜMÜ  : V1.0
# TEST DURUMU : GELİŞTİRME
#
# AMAÇ:
# - [Kodun yaptığı iş ve cevapladığı teknik soru]
#
# KAPSAM DIŞI:
# - [Bu kodun yapmadığı veya henüz iddia etmediği işler]
#
# DONANIM:
# - Kontrol kartı: [Model]
# - Sensör/ADC: [Model]
#
# BAĞLANTILAR:
# - [Kaynak pin] -> [Hedef pin] : [Sinyal]
#
# PARAMETRELER:
# - [Örnekleme, eşik, katsayı vb.]
#
# KALİBRASYON:
# - [Katsayı/formül, kaynak veri ve geçerlilik sınırı; yoksa UYGULANMIYOR]
#
# HABERLEŞME / ARAYÜZ:
# - [API, UART, I2C, RS485, UDP, HA entity vb.; yoksa UYGULANMIYOR]
#
# BEKLENEN DAVRANIŞ:
# - [Kod çalıştığında beklenen gerçek çıktı/davranış]
#
# SINIRLAR:
# - [Bilinen sınırlamalar ve doğrulanmamış noktalar]
#
# TEST KANITI:
# - LOG: [İlgili sürüm klasörü]
# - RAPOR: [İlgili sürüm klasörü]
```

ESPHome YAML dosyalarında bu açıklama yorum satırı olarak kalır. Kodun davranışını değiştiren ayarlar ayrıca YAML içinde tanımlanır. Fiziksel ESP henüz atanmadıysa kimlik alanları açıkça `ATANMADI` yazılır; tahmin edilmez. Bu şablon yeni sürümler içindir. Tarihsel sürüm dosyaları, kanıt ve sürüm geçmişini korumak amacıyla geriye dönük değiştirilmez; eksik kimlik bilgisi ilgili denetim/tarihçe kaydında belirtilir.
