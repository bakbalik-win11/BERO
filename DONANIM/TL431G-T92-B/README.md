# TL431G-T92-B — ayarlanabilir şönt voltaj referansı donanım kaydı

## Kimlik ve envanter

- **Bileşen:** UTC TL431G-T92-B programlanabilir hassas şönt voltaj referansı.
- **Adet:** 4 adet.
- **Stok durumu:** Mevcut / elde; kullanıcı bildirimi (2026-12-12).
- **Paket:** TO-92, 3 bacaklı THT.
- **Envanter kimlikleri:** TL431G-T92-B-01 … TL431G-T92-B-04.
- **Üretici:** Unisonic Technologies (UTC); ürün kodu kullanıcı tarafından bildirildi.
- **Kullanım amacı:** BERO analog devrelerinde ayarlanabilir referans, eşik/karşılaştırma referansı ve uygun akım sınırlamasıyla şönt regülasyon deneyleri.

> Dört adet bilgisi kullanıcı bildirimiyle kaydedilmiştir. Üst baskı, parti/lot ve üretici orijinalliği fiziksel incelemeyle doğrulanmadı.

## İşlev ve temel elektriksel bilgiler

TL431, REF girişindeki gerilimi dahili hassas referansla karşılaştırarak KATOT-ANOT akımını düzenleyen üç uçlu ayarlanabilir şönt referanstır. Sabit üç bacaklı regülatör gibi doğrudan 3,3 V üretmez; çıkış seviyesi harici direnç bölücüsü ve katot akımını sınırlayan seri dirençle belirlenir.

| Özellik | TL431G-T92-B için ürün bilgisi |
|---|---|
| Referans gerilimi | Yaklaşık 2,495 V nominal; ürün sayfasında 2,483–2,507 V aralığı |
| Ayarlanabilir çıkış | Yaklaşık 2,5–36 V; uygun direnç bölücüsüyle |
| Referans toleransı | ±0,5 % ürün listeleme bilgisi |
| Katot akımı | 100 mA sınıfı üst değer; tasarım çalışma akımı veri sayfası koşullarına göre seçilmeli |
| Çalışma sıcaklığı | −40 °C … +85 °C ürün listeleme bilgisi |
| Paket | TO-92-3, THT |
| Çalışma tipi | Şönt referans / ayarlanabilir regülatör |

## Pin bağlantısı — kritik yön kontrolü

UTC veri sayfasındaki TL431G-T92-B pin sıralaması K-A-R olarak verilir: KATOT, ANOT, REF. Paket yönü ve bacak numaraları mutlaka üretici çizimiyle karşılaştırılmalıdır. Üstten/önden görünüş ile alttan görünüşü karıştırmak pinleri ters bağlamaya neden olabilir.

| Pin işlevi | Devredeki görevi |
|---|---|
| K (Cathode / Katot) | Seri direnç üzerinden pozitif besleme/yük hattına bağlanan kontrol ucu |
| A (Anode / Anot) | Referans alınan ortak/negatif hat |
| R (REF) | Çıkış seviyesini belirleyen direnç bölücünün orta noktası |

## BERO'da olası kullanım ve bağlantı beklentisi

Bu kayıt bir bağlantı şeması veya kurulmuş devre değildir. TL431'in temel şönt kullanımında katot, pozitif kaynağa seri direnç üzerinden bağlanır; anot ortak hatta bağlanır; REF ise direnç bölücüsüyle izlenen gerilime bağlanır. Katot akımı, seri direnç ve yük koşullarıyla güvenli çalışma aralığında tutulmalıdır.

İki dirençli ayarlanabilir bağlantıda, REF giriş akımı ihmal edildiğinde çıkış yaklaşık olarak VOUT = VREF × (1 + Rüst / Ralt) bağıntısıyla belirlenir. Gerçek tasarımda REF giriş akımı, minimum katot akımı, dinamik kararlılık, kapasitif yük ve direnç toleransları hesaba katılmalıdır.

TL431 bir op-amp değildir; yüksek empedanslı analog tampon veya sinyal yükselteci olarak kullanılmamalıdır. ESP32/ADS1115 ile kullanılacak referans/eşik devresinde çıkış gerilimi ve katot akımı devre bazında hesaplanmalı, ESP32 girişlerine 3,3 V üstü gerilim uygulanmamalıdır.

## Kabul ve test kaydı

| Kimlik | Üst baskı / lot kontrolü | REF gerilimi | Şönt çalışma testi | Isınma / kararlılık | BERO entegrasyonu |
|---|---|---|---|---|---|
| TL431G-T92-B-01 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |
| TL431G-T92-B-02 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |
| TL431G-T92-B-03 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |
| TL431G-T92-B-04 | Bekliyor | Yapılmadı | Yapılmadı | Yapılmadı | Yapılmadı |

İlk testte akım sınırlı kaynak kullanılmalı; pin sırası doğrulanmalı; seri dirençle katot akımı sınırlandırılmalı; REF-ANOT gerilimi ve katot gerilimi ölçülmelidir. Dört parça ayrı ayrı karakterize edilmelidir.

## Kaynaklar

- [UTC — TL431 veri sayfası](https://dtsheet.com/doc/1369686/unisonic-technologies-co.--ltd-tl431)
- [Özdisan — TL431G-T92-B ürün bilgisi](https://www.ozdisan.com/p/voltaj-referans-entegreleri-287/utc-tl431g-t92-b-513309?catSequenceId=287)

**Kayıt sınırı:** Envanter miktarı kullanıcı bildirimidir. Teknik ürün bilgileri üretici/tedarikçi kaynaklarından derlenmiştir; parçaların fiziksel doğrulaması ve BERO devresinde çalışması henüz yapılmamıştır.