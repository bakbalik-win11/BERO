# ZMCT206-1500 — akım trafosu donanım kaydı

## Kimlik ve envanter

- **Bileşen:** ZEMING ZMCT206-1500 akım trafosu.
- **Adet:** 2 adet.
- **Stok durumu:** Mevcut / elde; kullanıcı bildirimi (2026-12-12).
- **Envanter kimlikleri:** ZMCT206-1500-01 ve ZMCT206-1500-02.
- **Montaj:** PCB montaj, THT; iki sekonder bağlantı pini.
- **Kullanım amacı:** BERO akım ölçüm zincirinde alternatif akım trafosu olarak ham sekonder sinyal karakterizasyonu ve SCT/ZMCT116A sensörleriyle karşılaştırma.
- **Üretici:** ZEMING / Qingxian Zeming Langxi Electronic Devices Co., Ltd.

> İki adet bilgisi kullanıcı bildirimiyle kaydedilmiştir. Fiziksel teslim, üst işaretleme, gövde revizyonu ve pin yönü ayrıca doğrulanmalıdır.

## Tedarikçi kaydı — Direnc.net

Kullanıcının paylaştığı ürün bağlantısı, envanterdeki ZMCT206-1500 model adıyla eşleşmektedir:

- **Tedarikçi:** Direnc.net
- **Tedarikçi stok kodu / barkod:** DSTK6008
- **Marka / menşei alanı:** Zeming
- **Ürün sayfasında belirtilen primer nominal akım:** 10 A
- **Ürün sayfasında belirtilen izolasyon gerilimi:** 4000 V
- **Montaj:** THT
- **Çalışma sıcaklığı:** −40 °C … +85 °C
- **Tedarikçi ürün sayfası:** https://www.direnc.net/zmct206-1500-akim-trafosu
- **Sayfaya bağlı veri sayfası:** https://pdf.direnc.net/upload/zmct206-1500-akim-trafosu-datasheet.pdf

Direnc.net bağlantısındaki veri sayfası, ZMCT206-1500 için 10 A primer akımda 75 Ω yük üzerinde 500 mV ±1 çıkış gerilimi belirtir. Aynı çizimde sekonder uçlar 1 ve 3 olarak gösterilir. Bu tedarikçi kaydı, envanterdeki iki fiziksel parçanın aynı parti/revizyon olduğunun tek başına kanıtı değildir; üst baskı, gövde ve pin yönü fiziksel olarak eşleştirilmelidir.

## Üretici dokümanlarından teknik bilgiler

ZMCT206-1500 için bulunan üretici dokümanlarında 1500:1 dönüşüm oranı, 50/60 Hz çalışma ve 4 kV primer-sekonder izolasyon bilgileri yer almaktadır. Aynı model ailesi için yayımlanan doküman revizyonlarında yük direnci ve nominal çalışma noktası sunumu farklılaşabildiğinden, gerçek parça ve kullanılacak veri sayfası eşleştirilmeden tek bir burden değeri kesin kabul edilmemelidir.

| Özellik | Üretici dokümanlarında görülen bilgi |
|---|---|
| Dönüşüm oranı | 1500:1 |
| Frekans | 50/60 Hz |
| Primer akım | 10 A nominal / bazı dokümanlarda 0,05–10 A aralığı |
| Sekonder örnek | 10 A primerde 500 mV, 75 Ω yük (bir veri sayfası revizyonu) |
| Alternatif doküman | 6 A primerde 4 mA sekonder; 50 Ω örnekleme direnciyle belirtilen varyant |
| Faz hatası | Doküman revizyonuna göre ≤0,5° veya 6 A / 50 Ω koşulunda ≤35 yay dakikası |
| Genlik hatası / doğrusallık | Doküman revizyonuna göre ≤0,2% veya belirtilen test aralığında %0,5 |
| İzolasyon | 4000 VAC, 50 Hz, 60 s |
| Çalışma sıcaklığı | −40 °C … +85 °C |
| Yapı | Epoksi gövde, PCB montaj, iki terminal |

**Varyant kontrolü:** Üretici dokümanları arasında elektriksel parametre farkları bulunduğu için ZMCT206-1500 ve ZMCT206-1500A dokümanları birbirinin yerine otomatik kullanılmamalıdır. Envanterdeki parçanın tam işaretlemesi ve tedarik edilen partiye ait veri sayfası esas alınacaktır.

## Pin, polarite ve primer bağlantısı

- Üretici mekanik çiziminde sekonder terminaller 1 ve 3 olarak işaretlenmiştir.
- Primer, ölçülecek tek iletkenin transformatörün merkez deliğinden geçirilmesiyle oluşturulur.
- Üretici çiziminde L/K yön işareti bulunur; primer akım yönü ve sekonder uç polaritesi faz ölçümü öncesinde fiziksel çizimle eşleştirilmelidir.
- Pin numarası ve gövde yönü, parçanın gerçek görünüşü ile veri sayfasındaki ön/alt görünüş karşılaştırılarak doğrulanmalıdır.

## Burden ve BERO bağlantı sınırları

Akım trafosunun sekonderi uygun burden (örnekleme) direnciyle yüklenmelidir. Sekonder akımı, burden üzerinde ölçülebilir gerilime dönüşür. Üretici dokümanındaki 10 A / 500 mV / 75 Ω örneği yalnızca ilgili doküman revizyonu ve test koşulu için referanstır; bu değer, envanterdeki parçanın gerçek kart/devre koşulunu kanıtlamaz.

**Güvenlik:** Primerden akım geçerken sekonderi açık devre bırakma. Burden direnci, güç/gerilim sınırı, ADC giriş aralığı, bias ve koruma devresi hesaplanmadan sekonderi ADS1115'e doğrudan bağlama. ADS1115 ortak-mod ve mutlak giriş sınırları ayrıca kontrol edilmelidir.

## BERO deney bağlantısı

ZMCT206-1500, MOD2-GRV003 karşılaştırmalı sensör deneyi kapsamına daha önce alınmıştır. Amaç, mevcut BERO kodu ve ADS1115 ölçüm zincirinde güvenli analog ön koşullandırma sonrasında ham çıkış davranışını incelemek ve SCT/ZMCT116A ile karşılaştırılabilir veri toplamaktır. Görev kaydında yer alması, fiziksel bağlantı veya testin tamamlandığı anlamına gelmez.

İlgili görev: [MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md)

## Kabul ve karakterizasyon kaydı

| Kimlik | Fiziksel işaret/pinout | Veri sayfası revizyonu | Burden doğrulaması | Ham sinyal testi | ADS1115 uyumluluğu |
|---|---|---|---|---|---|
| ZMCT206-1500-01 | Bekliyor | Bekliyor | Bekliyor | Yapılmadı | Bekliyor |
| ZMCT206-1500-02 | Bekliyor | Bekliyor | Bekliyor | Yapılmadı | Bekliyor |

Her sensör ayrı kimlikle test edilmelidir. Kayıtlarda primer referans akımı, burden değeri ve toleransı, sekonder RMS gerilimi/akımı, frekans, faz ilişkisi, ölçüm cihazı, analog ön koşullandırma ve gerçek ESPHome logları saklanmalıdır. Tek nokta katsayısı nihai kalibrasyon kabul edilmemelidir.

## Üretici ve teknik kaynaklar

- [Direnc.net — ZMCT206-1500 ürün sayfası, stok kodu DSTK6008](https://www.direnc.net/zmct206-1500-akim-trafosu)
- [Direnc.net — ZMCT206-1500 veri sayfası (10 A / 75 Ω / 500 mV)](https://pdf.direnc.net/upload/zmct206-1500-akim-trafosu-datasheet.pdf)

- [ZEMING — ZMCT206-1500A üretici veri sayfası](https://www.megasan.com/Product/DownloadFile?downloadId=465446)
- [ZEMING — ZMCT206-1500 veri sayfası (Özdisan)](https://cdn.ozdisan.com/ETicaret_Dosya/473372_8973998.pdf)
- [LCSC — ZMCT206-1500 ürün kaydı ve parça bilgisi](https://www.lcsc.com/product-detail/Current-Transformers_Qingxian-Zeming-Langxi-Elec_C3034717.html)

**Kayıt sınırı:** İki adet stok bilgisi kullanıcı bildirimidir. Teknik parametreler üretici dokümanlarından derlenmiştir; doküman revizyonları arasındaki farklılıklar özellikle korunmuştur. Fiziksel pin doğrulaması, burden devresi, ADS1115 uyumluluğu ve BERO ölçüm performansı henüz test edilmemiştir.