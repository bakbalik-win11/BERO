# YAML / KOD DOSYASI BAŞLIK ŞABLONU

Aşağıdaki başlık, ilgili YAML veya kaynak kod dosyasının en üstüne uyarlanarak eklenir. Pinler ve bağlantılar gerçek düzene göre doldurulur; bilinmeyen bilgi tahmin edilmez.

```yaml
# PROJE       : BERO / PREBERO
# MODÜL       : MODN - [Modül adı]
# GÖREV        : MODN-GRVnnn - [Görev adı]
# KOD SÜRÜMÜ  : V1.0
# TEST DURUMU : GELİŞTİRME
#
# AMAÇ:
# - [Kodun yaptığı iş]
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

ESPHome YAML dosyalarında bu açıklama yorum satırı olarak kalır. Kodun davranışını değiştiren ayarlar ayrıca YAML içinde tanımlanır.
