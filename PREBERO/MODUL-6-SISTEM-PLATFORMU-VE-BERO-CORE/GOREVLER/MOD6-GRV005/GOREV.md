# MOD6-GRV005 — ESP32-S3 SuperMini tekli sesli asistan prototipi

- **Durum:** AÇIK / hazırlık ve donanım teyidi bekliyor
- **Öncelik:** Orta
- **Prototip adedi:** 1
- **Kullanım kararı:** Oda veya fiziksel konum atanmadı; yalnız masaüstü laboratuvar prototipi
- **İlk entegrasyon hedefi:** Home Assistant Assist / ESPHome Voice Assistant
- **BERO ilişkisi:** İlk prototip HA üzerinden çalışır. İleride BERO Core ses API'sine geçiş ayrıca tasarlanır; bu görevde HA bağımlılığı kaldırılmış sayılmaz.

## Amaç

ESP32-S3 SuperMini tabanlı, harici mikrofon ve hoparlör sürücüsü bulunan tek bir sesli asistan uydusunun uygulanabilirliğini gerçek donanımla sınamak. Önce ses giriş/çıkışı ve ağ bağlantısı doğrulanacak; ardından Assist oturumu ve uyandırma kelimesi ayrı aşamalarda denenecek.

## Örnek prototip donanımı

| Bileşen | Örnek / görev | Durum |
|---|---|---|
| Denetleyici | ESP32-S3 SuperMini | Kullanılacak kartın tam modeli/revizyonu ve bellek özellikleri teyit edilecek |
| Mikrofon | INMP441 I²S MEMS | Aday; modül üzerindeki pin etiketleri teyit edilecek |
| Ses çıkışı | MAX98357A I²S mono amplifikatör | Aday; breakout kartı ve besleme sınırları teyit edilecek |
| Hoparlör | Uyumlu küçük hoparlör | Empedans ve güç değeri seçilecek |
| Besleme | Kararlı 5 V USB besleme | Akım kapasitesi ve kablo düşümü test edilecek |
| Yazılım | ESPHome Voice Assistant | Sürüm, derleme ve runtime sonucu henüz yok |
| İlk ses işleme | Home Assistant Assist pipeline | Mevcut HA platformu üzerinde test edilecek |

Bu tablo bir prototip önerisidir; kullanıcının elinde bu parçaların bulunduğu veya bağlantıların kurulduğu anlamına gelmez.

## Donanım doğrulama kapısı — YAML öncesi zorunlu

1. Kartın ön/arka fotoğrafı, tam ürün adı ve üzerindeki ESP32-S3 modül kodu kaydedilecek.
2. Flash ve PSRAM kapasitesi üretici bilgisi veya güvenilir donanım tespitiyle doğrulanacak. PSRAM varlığı varsayılmayacak.
3. Kart pinout'u üzerinden kullanılabilir GPIO'lar belirlenecek; USB, strapping, dahili LED ve kart üzerindeki diğer işlevlerle çakışma kontrol edilecek.
4. INMP441 ve MAX98357A breakout kartlarının pin etiketleri ve besleme gereksinimleri teyit edilecek.
5. I²S saat/veri hatları, mikrofon L/R seçimi, ortak GND ve hoparlör çıkış topolojisi şemaya işlenecek.
6. Ancak bu bilgiler tamamlandıktan sonra tam ve tek parça ESPHome YAML sürümü hazırlanacak.

## Geliştirme aşamaları

### A — Kart ve elektriksel bağlantı doğrulaması
- Kart modeli, flash/PSRAM ve GPIO eşlemesi kaydedilir.
- INMP441 yalnız 3,3 V besleme ile değerlendirilir; modülün gerçek besleme etiketi/dokümanı kontrol edilir.
- MAX98357A beslemesi breakout kartı dokümanına göre yapılır.
- Amplifikatörün SPK+ / SPK- çıkışları köprü çıkıştır; hoparlör uçlarından hiçbiri GND'ye bağlanmaz.
- Enerji kapalıyken kablolama yapılır; ilk açılışta besleme ve ısınma kontrol edilir.

### B — Ses giriş/çıkış temel testi
- Önce mikrofon I²S yakalama ve hoparlör I²S oynatma ayrı ayrı doğrulanır.
- Girişte sessizlik, konuşma ve ortam gürültüsü loglanır.
- Çıkışta düşük ses seviyesinden başlanır; bozulma, reset ve aşırı ısınma izlenir.
- Aynı I²S çevre biriminin RX/TX paylaşımı veya iki ayrı I²S birimi kullanımı, gerçek kartın ESP32-S3 yetenekleri ve ESPHome sürümü üzerinden seçilir. Pin örnekleri doğrudan kopyalanmaz.

### C — Home Assistant Assist entegrasyonu
- ESPHome API bağlantısı ve HA cihaz kaydı doğrulanır.
- Push-to-talk / kontrollü başlatma ile ilk Assist oturumu denenir.
- Konuşma algılama, HA tarafı STT/konuşma yanıtı ve hoparlör TTS dönüşü ayrı ayrı loglanır.
- Ağ kesintisi, HA erişim kaybı ve yeniden bağlanma davranışı kaydedilir.

### D — Uyandırma kelimesi değerlendirmesi
- Yalnız A–C aşamaları kararlıysa Micro Wake Word denenir.
- PSRAM ve boş bellek, derleme/runtime loglarıyla doğrulanır.
- Yanlış tetikleme, kaçırılan tetikleme, hoparlör geri beslemesi ve konuşma sonrası yeniden dinlemeye dönüş test edilir.
- Bellek veya ses kalitesi yetersizse push-to-talk prototip olarak korunur; sürekli dinleme başarılı kabul edilmez.

## Beklenen gözlenebilir davranış

1. Cihaz Wi-Fi ağına bağlanır ve ESPHome API üzerinden HA'da çevrimiçi görünür.
2. Mikrofon konuşmayı alır ve Assist oturumuna aktarır.
3. HA Assist yanıtı üretir; yanıt MAX98357A üzerinden hoparlörden duyulur.
4. Hata/bağlantı kaybı durumları loglarda ayırt edilebilir.
5. Uyandırma kelimesi aşaması başarılı olursa tetikleme ve yeniden dinlemeye dönüş davranışı tekrarlanabilir biçimde gözlenir.

## Güvenlik ve teknik sınırlar

- GPIO numaraları, kart revizyonu ve şema doğrulanmadan atanmaz.
- INMP441 sinyal/besleme uçlarına 5 V uygulanmaz.
- MAX98357A hoparlör çıkışları GND'ye veya başka bir amplifikatör çıkışına bağlanmaz.
- ESP32-S3 SuperMini kartlarının bellek ve pin yerleşimleri üretici/klon varyantına göre değişebilir.
- Mikrofon ve hoparlör aynı gövdede olduğunda akustik geri besleme/echo oluşabilir; ilk testte düşük ses ve fiziksel mesafe kullanılır.
- ESPHome ses bileşenleri RAM/CPU tüketir. PSRAM bulunmayan kartta sürekli wake-word performansı garanti edilmez.
- İlk prototip Home Assistant'a bağlıdır. HA kapalıyken BERO Core üzerinden sesli asistan çalıştığı iddia edilmeyecektir.
- HomePod/Siri entegrasyonu bu görevin kapsamı dışındadır.

## Kayıt yapısı

- `GOREV.md`: kapsam, donanım doğrulama kapıları ve kabul ölçütleri.
- `LOG/`: gerçek derleme, seri konsol, ESPHome ve HA logları.
- `RAPOR/`: bağlantı şeması, test yöntemi, sonuç ve kararlar.
- `SURUMLER/`: her yeni YAML sürümü ayrı dosya olarak saklanır; önceki sürüm üzerine yazılmaz.

Henüz gerçek donanım logu, derleme çıktısı veya fiziksel test sonucu yoktur. Bu nedenle görev hazırlık aşamasındadır.

## Kabul ölçütleri

- [ ] Tam kart modeli/revizyonu ve flash/PSRAM bilgisi kayıtlı.
- [ ] GPIO eşlemesi ve gerçek bağlantı şeması doğrulanmış.
- [ ] Tam YAML derlenmiş ve derleme logu saklanmış.
- [ ] Cihaza yükleme ve ESPHome API bağlantısı doğrulanmış.
- [ ] Mikrofon girişi ve hoparlör çıkışı ayrı ayrı test edilmiş.
- [ ] HA Assist uçtan uca sesli oturumu başarılı ve tekrarlanabilir.
- [ ] Hata/yeniden bağlanma davranışı raporlanmış.
- [ ] Wake-word denenmişse bellek, tetikleme ve geri besleme sonuçları raporlanmış.
- [ ] Test durumu yalnız gerçek kanıta göre yükseltilmiş.

## Sonraki somut adım

Kullanılacak ESP32-S3 SuperMini kartın ön/arka fotoğrafı ve üzerindeki modül yazısı alınacak. Bu bilgiyle kart varyantı, bellek ve güvenli GPIO haritası kesinleştirilmeden YAML yazılmayacak.

## Teknik kaynaklar

- ESPHome Voice Assistant: https://esphome.io/components/voice_assistant/index.html
  - Mikrofon sesini Home Assistant Assist'e aktarır; ses ve voice bileşenlerinin RAM/CPU tüketimi yüksektir.
- ESPHome I²S Audio: https://esphome.io/components/i2s_audio/
  - I²S aynı port üzerinde varsayılan olarak eşzamanlı mikrofon + hoparlör çalıştırmaz; full-duplex için açık yapılandırma ve uyumlu format gerekir.
- ESPHome I²S Microphone: https://esphome.io/components/microphone/i2s_audio/
- ESPHome I²S Speaker: https://esphome.io/components/speaker/i2s_audio/
- ESPHome Micro Wake Word: https://esphome.io/components/micro_wake_word/
  - Model belleği PSRAM mevcutsa varsayılan olarak PSRAM'de ayrılabilir; PSRAM yoksa dahili RAM kullanımı ve kapasite sınırı ayrıca değerlendirilmelidir.

Bu bağlantılar yazılım kabiliyetlerini açıklar; belirli SuperMini kartının GPIO veya bellek özelliklerini doğrulamaz.
