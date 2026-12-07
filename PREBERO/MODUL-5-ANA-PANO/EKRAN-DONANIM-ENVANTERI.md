# MOD5 — Ekran Donanım Envanteri

## Amaç

BERO ana pano ve masaüstü gözlem arayüzlerinde kullanılacak ekran donanımlarını, doğrulanmış model bilgilerini ve planlanan kullanım rollerini kaydetmek.

## Mevcut ekran stoğu

Kullanıcının bildirdiği toplam stok:

- 2 adet 4,3 inç ekran
- 2 adet 7 inç ekran

Modellerin tamamı henüz tanımlanmadı.

## Tanımlanan 4,3 inç ekran — 1. cihaz

- **Ürün tanımı:** Waveshare ESP32-S3 Geliştirme Kartı — 4.3" Kapasitif Dokunmatik LCD Ekran (800×480), kasalı
- **Satıcı ekranındaki SKU:** MP03392
- **Tedarikçi kodu:** 28141
- **Görüntüden doğrulanan özellikler:** ESP32-S3, 4,3 inç kapasitif dokunmatik ekran, 800×480 çözünürlük, kasa ve yan kenarda fiziksel düğmeler/güç anahtarı.
- **Görsel kanıt:** 2026-12-07 tarihinde kullanıcı tarafından paylaşılan ürün sayfası ekran görüntüsü. Görselde üç fiziksel düğme ve bir güç anahtarı seçilebiliyor.
- **Planlanan kullanım:** BERO ana panosunda temel durum/özet ekranı olarak değerlendirilmesi. AC giriş bilgileri, DC hat bilgileri, kritik yükler ve uyarılar gibi kaba/özet bilgilerin sunulması düşünülüyor.
- **Fiziksel düğme işlevleri:** Henüz atanmadı. GPIO eşlemesi ve düğme bağlantıları kartın resmi şeması/dokümanı üzerinden doğrulanmadan işlev ataması yapılmayacak.
- **Yazılım/donanım doğrulama durumu:** Kart üzerinde test, GPIO doğrulaması ve ekran sürücüsü doğrulaması yapılmadı.

## Henüz tanımlanmayan ekranlar

- İkinci 4,3 inç ekranın tam model ve donanım özellikleri bekleniyor.
- İki adet 7 inç ekranın tam model/revizyon bilgileri bekleniyor. Kullanım konuşmasında ESP32-P4-LCD-7 ana pano/masaüstü ekranı olarak anıldı; her iki 7 inç cihazın aynı model olduğu henüz teyit edilmedi.

## Ön tasarım yaklaşımı

Ekranlar ayrı donanım hedefleri olabilir; buna rağmen BERO'nun ortak kanal/veri modeli ve görsel tasarım dili korunabilir.

- 7 inç ekran(lar): çalışma masasında ayrıntılı gözlem, kanal detayları ve geçmiş grafikler için değerlendirilir.
- 4,3 inç ekran: ana panoda hızlı durum/özet ve DC hat bilgileri için değerlendirilir.
- İkinci 4,3 inç ekranın rolü, modeli öğrenildikten sonra belirlenir.

Bu dağılım bir ön tasarım kararıdır; fiziksel montaj ve yazılım uygulaması tamamlanmış değildir.
