# Modül 2 deney ve test raporu standardı

Her deney raporu aşağıdaki yapıyı kullanır. İlgili alan için veri yoksa tahmin yazılmaz; "alınmadı", "bilinmiyor" veya "henüz doğrulanmadı" denir.

## 1. Deney kimliği ve amacı

- Tarih/saat:
- Geliştirme kolu:
- Görev kimliği:
- Deney adı:
- Teknik soru / hipotez:
- Deneyin amacı:
- Başarı ölçütü önceden ne olarak belirlendi?

## 2. Kod ve donanım

- Test edilen kod/YAML dosyası:
- Kod sürümü:
- Test durumu:
- Fiziksel ESP kimliği ve sabit cihaz adı:
- Kart, sensör, ADC ve referans cihazları:
- Gerçek pin/hat bağlantıları:
- Besleme, GND ve güvenlik koşulları:
- Ölçüm/örnekleme/pencere/kazanç/katsayı parametreleri:

## 3. Deney yöntemi ve koşulları

- Yük/cihaz/program:
- Başlangıç koşulu:
- Bağlantı ve uygulama adımları:
- Ölçüm süresi ve zaman penceresi:
- Karşılaştırma kaynağı ve bunun sınırları:
- Veri kalite etiketleri / dışlanan pencereler:

## 4. Ham kanıt ve log

- Ham veri dosyası/yolu:
- ESPHome/seri/HA log dosyası/yolu:
- İlgili ekran görüntüsü veya osiloskop kaydı:
- Temsili gerçek log satırları:
- Her satırın alan alan açıklaması:

Log örneği gerçek kaynaktan aynen alınır; örnek satır üretilmez. Ham veri korunur, filtrelenmiş/işlenmiş veri ayrı dosyada tutulur.

## 5. Sonuç ve analiz

- Ölçülen sayısal sonuçlar:
- Hesaplama yöntemi:
- Grafik/tablo bağlantıları:
- Log ve veri yorumu:
- Başarı / başarısızlık / sonuçsuz:
- Önceden tanımlanan başarı ölçütü karşılandı mı?

## 6. Sınırlamalar ve teknik karar

- Sonucun geçerli olduğu koşullar:
- Kanıtlamadığı hususlar:
- Belirsizlikler ve olası hata kaynakları:
- Alınan karar:
- Önceki kod/sürüm üzerindeki etkisi:
- Sonraki deney / açık iş:

## 7. Kaynaklar ve sürüm bağlantıları

Kod, log, ham veri, analiz, önceki sürüm ve ilgili görev dosyalarının depo içi yolları yazılır.

**Kapanış kuralı:** Başarılı kodun yanında en az bir temsili gerçek çıktı/log ve bu çıktının yorumu bulunur. Başarısız veya sonuçsuz deney de aynı açıklıkta kaydedilir. Rapor, yalnızca "çalıştı" demekle kapanmaz; hangi koşulda, neyin çalıştığını ve neyin henüz kanıtlanmadığını açıklar.
