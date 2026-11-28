# Modül 1B – PZEM Dış Referans Ünitesi

## Amaç

Modül 2 masaüstü geliştirme laboratuvarındaki V/I/P/PF gözlemlerini karşılaştırmak ve zaman içinde etiketlemek için PZEM tabanlı harici referans yayını sağlamak.

## Bilinen bileşenler

- Ölçüm cihazı: PZEM-004T V3.0.
- Yayıncı: ESP32-WROOM.
- Geçici fiziksel işlev kimliği: PZEM-REF-WROOM-01.
- Tarihsel firmware/node adı: bero-modul3-wroom.

## Rol ve sınırlar

- Modül 2 deneylerinde gerilim, akım, güç, enerji, frekans ve güç faktörü değerleri için karşılaştırma/etiket kaynağı olarak kullanılır.
- PZEM mutlak ground truth veya kalibrasyon standardı değildir.
- Tarihsel firmware adı güncel PREBERO Modül 3 – Çamaşır Makinesi ürün kimliğiyle aynı şey değildir.
- Bu dosya, bilinen işlev kimliğini açıklar; gerçek kablolama, izolasyon, koruma ve şebeke güvenliği kanıtı yerine geçmez.

## Bağlantı ve doğrulama durumu

PZEM ile ESP32-WROOM arasındaki kesin UART pin eşleşmesi, fiziksel kablo düzeni, besleme/izolasyon ayrıntıları ve mevcut firmware sürümünün güncel olup olmadığı bu kayıtta henüz doğrulanmış teknik şema olarak verilmemiştir. Bu bilgiler gerçek donanım ve kod incelenerek ayrı imalat/firmware kaydına eklenmelidir. Bilinmeyen bağlantı değerleri tahmin edilmez.

## İlgili kayıtlar

- [Modül 1 destek ve referans birimleri indeksi](README.md)
- [Modül 2 masaüstü geliştirme indeksi](../MODUL-2-MASAUSTU-GELISTIRME/README.md)
- [PZEM donanım ana kaydı](../../DONANIM/PZEM-004T/README.md)
