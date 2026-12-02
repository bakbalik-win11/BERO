# MOD2-GRV002 — LUT10 akım düzeltme adayı: ayrı tanı sensörü ve test planı

- **Kayıt zamanı:** 2026-12-02, 22:51 Türkiye saati
- **Planlanan uygulama:** 2026-12-03
- **Durum:** PLAN KAYDI — YAML henüz hazırlanmadı; derleme, yükleme ve fiziksel test yapılmadı.
- **Kaynak yaklaşım:** Kullanıcının History 97/98 değerlendirmesi sonrasında belirlediği geçici 10 düğümlü LUT adayı. Bu belge test planını ve karar sınırlarını kaydeder; ham CSV'nin bağımsız yeniden analizi değildir.

## 1. Amaç ve kapsam

History 97/98'den çıkarılan geçici akım düzeltme oranlarını, mevcut ana ölçüm zincirini etkilemeden ayrı bir Home Assistant tanı sensöründe sınamak.

**Değiştirilmeyecekler:**
- MOD2-GRV001 V1.6 referans YAML'ı ve K(x) modeli.
- Ana `BERO Irms` sensörü.
- Ana aktif güç ve PF hesapları.
- Mevcut ana sensöre uygulanan katsayılar ve filtreler.

LUT10 bu aşamada yalnızca karşılaştırma/diagnostic çıktısıdır. Tekrarlı testler ve bağımsız değerlendirme olmadan ana akıma aktarılmayacaktır.

## 2. Girdi ve hesap zinciri

LUT adayının girdisi, aynı 200 ms ölçüm penceresinden elde edilen **K(x) öncesi SCT RMS gerilimidir**: `v_sct_rms`.

Bu alan:
- ham ADC örneği/ham ADC gerilimi değildir;
- K(x) uygulanmış akım değildir;
- `0.9144` uygulanmış akım değildir.

Hesap sırası:

1. `i_lin = v_sct_rms × 27.59`
2. `k_eff = 26.89 + 5.39 × exp(-i_lin / 0.882)`
3. `i_v16 = i_lin × (k_eff / 27.59)`
4. `i_v16 < 0.030 A` ise yayımlanan LUT sonucu 0 A olur.
5. Diğer noktalarda, düğüm oranı `target / i_v16_node` doğrusal interpolasyonla hesaplanır ve `i_lut10 = i_v16 × scale` uygulanır.

Burada interpolasyon **hedef akım üzerinde değil, düzeltme oranı (scale) üzerinde** yapılacaktır.

## 3. Geçici LUT10 düğümleri

| V1.6 akımı (A) | Hedef akım (A) | Düzeltme oranı |
|---:|---:|---:|
| 0.070 | 0.061 | 0.8714 |
| 0.177 | 0.156 | 0.8814 |
| 0.299 | 0.265 | 0.8863 |
| 0.512 | 0.466 | 0.9102 |
| 0.739 | 0.696 | 0.9418 |
| 0.785 | 0.733 | 0.9338 |
| 0.951 | 0.918 | 0.9653 |
| 4.220 | 4.245 | 1.0059 |
| 7.180 | 7.367 | 1.0260 |
| 16.480 | 16.859 | 1.0230 |

Düğümler geçici deney girdileridir; nihai kalibrasyon tablosu veya tüm yükler için doğrulanmış eğri değildir.

## 4. Aralık dışı davranış ve bayrak

- İlk düğümün altında sabit akım değeri kullanılmayacak; ilk düğümün oranı `0.061 / 0.070 ≈ 0.8714` kullanılacaktır.
- Son düğümün üzerinde son düğümün oranı `16.859 / 16.480 ≈ 1.0230` kullanılacaktır.
- Düğüm aralığının dışında kalan tüm değerlerde `out_of_range = true` olacaktır.
- 30 mA altındaki ölçüm LUT çıkışında 0 A yayımlanır; aynı zamanda `out_of_range = true` işaretlenir.
- 30–70 mA aralığında ilk düğüm oranı uygulanır ve `out_of_range = true` olur.
- `out_of_range` yalnızca lambda içinde kalan bir değişken olmayacak; Home Assistant'ta ayrı bir tanı binary sensor/entity olarak yayımlanacaktır.

Kod sıralamasında aralık bayrağı, 30 mA erken dönüşünden önce belirlenmelidir. Böylece 30 mA altı örnekler bayrağı yanlışlıkla kapalı bırakmaz.

## 5. Karşılaştırmalı izleme

Aynı zaman ekseninde aşağıdaki değerler izlenecektir:

1. V1.6 K(x) akımı.
2. Mevcut `0.9144` katsayılı karşılaştırma akımı.
3. LUT10 tanı akımı.
4. LUT10 `out_of_range` bayrağı.
5. PZEM referans akımı.

Kaynak ayrımı açık tutulacaktır: K(x) öncesi `v_sct_rms`, K(x) sonrası `i_v16`, 0.9144 uygulanmış karşılaştırma ve LUT10 çıktısı birbirinin yerine kullanılmayacaktır.

Ayrıca tüm test boyunca:
- `bero_i2c_hata_sayisi` başlangıç/bitiş değerleri ve farkı,
- `bero_ads_donusum_timeout_sayisi` başlangıç/bitiş değerleri ve farkı,
- mevcutsa `voltage_min` / `voltage_max` clipping/limit gözlemleri,
- ölçüm penceresi ve örnek sayısı/zamanlama bilgileri
kaydedilecektir. Sayaçların yalnızca tek bir anda sıfır görünmesi, tüm test boyunca hata olmadığını kanıtlamaz.

## 6. 2026-12-03 test sırası

1. Ayrı tanı sensörüne bağlanan YAML hazırlanır; ana sensör zincirine müdahale edilmez.
2. ESPHome derlemesi yapılır. Derleme başarılı olmadan cihaza yükleme yapılmaz.
3. Entity'ler ve kaynak ayrımları kontrol edilir.
4. 100 W akkor yükte birkaç dakikalık kararlı tekrar alınır.
5. LED yükleriyle düşük akım/düşük PF bölgesi incelenir.
6. İmkân varsa yaklaşık 1.5 A ve 2.5–3 A orta akım bölgeleri test edilir.
7. En son yüksek akım basamakları denenir.
8. Her yük değişiminden sonraki ilk 15 saniye kararlı pencere istatistiğine alınmaz.

Yük ve donanım güvenliği, uygun korumalı test düzeni ve cihaz limitleri doğrulanmadan yüksek akım basamağına geçilmez.

## 7. Her basamakta raporlanacaklar

- BERO K(x), 0.9144 karşılaştırması, LUT10 ve PZEM akım medyanları.
- BERO–PZEM medyan farkı (A ve yüzde).
- Saçılım/tekrarlanabilirlik.
- PZEM'in ilgili kararlı aralıkta güncellenme sayısı.
- LUT10 aralık dışı örnek sayısı/oranı.
- I²C hata ve ADS dönüşüm timeout sayaçlarının başlangıç/bitiş/fark değerleri.
- Test süresi, kararlı pencere sınırları, yük tanımı ve notlar.

Sonuçlar ilgili tarihli deney raporuna ve `rapor.md` kaydına işlenecektir. Başarılı/başarısız/sonuçsuz denemeler korunacak; yalnızca başarılı sonuçlar değil, bunların log örnekleri ve yorumları da saklanacaktır.

## 8. Kabul ve karar kapısı

LUT10'un ana ölçüme taşınması bu planın parçası değildir. Bunun için farklı akım bölgelerinde tekrarlı ve tutarlı sonuç, yeterli PZEM güncellemesi, düşük saçılım ve hatasız/izlenebilir ölçüm pencereleri gerekir. Tek bir yükte veya tek bir düğümde iyileşme yeterli kabul edilmeyecektir.

**Mevcut karar:** LUT10 ayrı tanı sensöründe sınanacak; ana `BERO Irms`, aktif güç ve PF korunacak. Katsayı veya PF hesabı ana sensöre aktarılmayacak.
