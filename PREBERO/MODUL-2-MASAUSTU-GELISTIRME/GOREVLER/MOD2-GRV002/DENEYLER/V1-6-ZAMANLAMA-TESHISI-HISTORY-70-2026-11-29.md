# MOD2-GRV002 — V1.6 zamanlama teşhisi / history (70)

- **Tarih:** 2026-11-29 (Türkiye saati)
- **Kaynak dosya:** Kullanıcının sağladığı `history (70).csv`
- **Yeni kod başlangıcı:** 01:04:00 (Türkiye saati; CSV UTC zaman damgası 2026-11-28 22:04:00Z)
- **Kapsam:** 01:04:00–01:07:11; 3 dakika 11 saniye
- **Kayıt:** 4.551 satır; 3 sütun (`entity_id,state,last_changed)); 193 ESP32D2 ölçüm çevrimi
- **Durum:** HAM CSV ÜZERİNDEN YENİDEN HESAPLANMIŞ ARA DENEY RAPORU. Kodun fiziksel olarak hangi tam YAML dosyasıyla eşleştiği ve firmware derleme/yükleme kanıtı bu CSV'de bulunmaz.
- **Kod yorumu:** V1.6 yalnız zamanlama teşhis sürümü olarak ele alınır. V1.5'in gerilim-akım eşlemesi ve filtreleri korunur; V1.6 doğrusal enterpolasyon yapmaz. Zaman damgaları ADC'nin gerçek örnekleme anı değil, dönüşüm sonucunun I²C üzerinden okunduğu andır.
- **Koruma:** MOD2-GRV001 V1.6 EXP/K(x) dosyaları ve modeli değiştirilmez.

## 1. Amaç ve sınır

01:04 itibarıyla yeni kod dönemi için örnekleme penceresi, akım örnek aralığı, ADC okuma süresi ve V-I eşleme teşhislerini; aynı kayıttaki RMS/PF değerleriyle birlikte incelemek. Amaç RMS sıçramalarının kaynağını belirlemek değil, örnekleme zamanlamasının gözlenen değişimleri tek başına açıklayıp açıklayamadığını değerlendirmektir.

Bu kayıt sinüs dalga biçimini içermez. Ekrandaki Vrms/Irms çizgileri 200 ms pencerelerinden hesaplanan sonuçlardır; ham ADC örnek dizisi veya gerçek örnekleme anı değildir.

## 2. Zamanlama sonuçları

Aşağıdaki istatistikler CSV'deki ilgili ESP32D2 varlıklarından yeniden hesaplanmıştır.

| Alan | n | Ortalama | Medyan | Min–maks |
|---|---:|---:|---:|---:|
| PF ölçüm penceresi (s) | 192 | 0.20116 | 0.20112 | 0.20003–0.20220 |
| Eşleşmiş örnek hızı (SPS) | 192 | 457.93 | 462.14 | 440.32–463.74 |
| Akım örnek aralığı ortalaması (µs) | 192 | 2184.10 | 2163.52 | 2156.09–2271.40 |
| ADC okuma süresi ortalaması (µs) | 193 | 1090.87 | 1080.73 | 1077.18–1135.02 |
| V-I eşleme oranı | 193 | 0.50106 | 0.50099 | 0.49767–0.50392 |
| V-I orta nokta sapması ortalaması (µs) | 193 | 2.35 | 2.17 | -8.51–13.88 |

### 2.1 Örnekleme penceresi

Ölçüm penceresi medyanı 201.12 ms, standart sapması yaklaşık 0.42 ms'dir. Bu veri kümesinde pencere süresi oldukça tutarlıdır.

### 2.2 Akım örnek aralığı ve eşleşmiş hız

Akım örnek aralığı ortalamasının medyanı 2163.52 µs; eşleşmiş hız medyanı 462.14 SPS'dir. Bu iki gösterge birbiriyle uyumludur. Pencere bazında hızın minimum 440.32, maksimum 463.74 SPS olması, hızın tamamen sabit olmadığını; ancak genel dağılımın dar olduğunu gösterir.

### 2.3 V-I konumu

V-I eşleme oranı medyanı 0.50099'dur. Bu, kodun iki gerilim okuması arasındaki zaman aralığına göre akım okumasının yaklaşık orta noktada raporlandığını gösterir. Orta nokta sapması ortalaması 2.35 µs, medyanı 2.17 µs'dir.

**Önemli sınırlama:** Bunlar kodun aldığı dönüşüm-sonucu/I²C-okuma zaman damgalarından türetilen teşhislerdir; ADS1115'in analog örnekleme aperture zamanını doğrudan ölçmez. Dolayısıyla gerçek analog örnekleme anlarının aynı hassasiyetle ortalandığı sonucu çıkarılamaz.

### 2.4 Teşhis varlıklarının kayıt kapsamı

Ana ölçüm varlıklarının çoğu 193 kayıt içerirken bazı ayrıntılı sayaçlar seyrek kaydedilmiştir: eşleşmiş örnek sayısı 31, ADC başarılı okuma sayacı 31, ADC busy sayacı 79 kayıt. Bu nedenle bu sayaçların tüm 193 çevrimi temsil ettiği varsayılmamıştır. Rapor, ilgili alanlarda mevcut kayıt sayısını ayrıca belirtir.

## 3. RMS ve PF sonuçları

| Ölçüm | n | Ortalama | Medyan | Min–maks |
|---|---:|---:|---:|---:|
| Vrms (V) | 193 | 217.2617 | 217.0965 | 208.6298–227.1445 |
| ZMPT ham RMS (V) | 193 | 0.33694 | 0.33669 | 0.32356–0.35227 |
| Irms (A) | 193 | 0.17463 | 0.17499 | 0.15484–0.19515 |
| Aktif güç (W) | 193 | 28.7234 | 28.6887 | 25.2772–32.4485 |
| PF | 193 | 0.75707 | 0.75829 | 0.72597–0.78670 |

Filtreli varlıklar daha dar dağılım gösterir; örneğin filtreli Vrms standart sapması yaklaşık 1.63 V, ham Vrms standart sapması yaklaşık 3.72 V'dir. Bu fark filtrelemenin dalgalanmayı azalttığını gösterir; analog girişteki değişimin kaynağını açıklamaz ve ham ölçümün doğruluğunu kanıtlamaz.

## 4. PZEM karşılaştırması

| PZEM alanı | n | Ortalama | Medyan | Min–maks |
|---|---:|---:|---:|---:|
| Gerilim (V) | 30 | 231.9633 | 232.0 | 231.4–232.4 |
| Akım (A) | 7 | 0.15457 | 0.155 | 0.154–0.155 |
| Güç (W) | 17 | 26.6235 | 26.6 | 26.5–26.7 |
| PF | 5 | 0.744 | 0.740 | 0.740–0.750 |

PZEM yayın sayıları alanlara göre farklı ve sınırlıdır. Bu nedenle yukarıdaki medyanlar aynı örnek sayısına veya kesin eşzamanlı ölçüm pencerelerine dayanmaz. Doğrudan kalibrasyon hatası gibi yorumlanmamalıdır. PZEM karşılaştırma referansıdır; mutlak ground truth değildir.

## 5. Teknik yorum

1. 200 ms ölçüm pencereleri kararlı görünmektedir.
2. Akım örnek aralığı ve eşleşmiş örnek hızı genel olarak dar bir aralıkta kalmaktadır.
3. V-I eşleme oranı 0.5 çevresindedir; kodun teşhis ettiği konum, iki gerilim okumasının orta noktasına yakındır.
4. Buna rağmen ham Vrms 208.63–227.14 V, Irms 0.1548–0.1952 A aralığında değişmektedir.
5. Bu kayıt, RMS değişimlerini yalnızca ölçüm penceresi süresi veya akım örnek aralığındaki düzensizlikle açıklamayı desteklememektedir.
6. Analog giriş gürültüsü/biası, ZMPT/SCT sinyalinin gerçek değişimi, ADC MUX/yerleşme davranışı ve hesaplama yolu bu CSV ile birbirinden ayrıştırılamaz.
7. PZEM ile ESP32D2 gerilim/akım/güç farkları gözlenmektedir; fakat PZEM kayıtları seyrek ve eşzamanlı pencere eşlemesi kanıtlanmış değildir.
8. PF doğruluğunda iyileşme kanıtı yoktur. V1.6'nın işlevi zamanlama teşhisidir.

## 6. Karar ve devam

- **V1.6 değiştirilmez.** Bu deney yalnız teşhis sürümü olarak kalır.
- Katsayı, filtre veya PF formülü bu veri nedeniyle değiştirilmez.
- Bir sonraki inceleme analog giriş zincirine yönelir: ZMPT ham RMS ile Vrms ilişkisi, SCT ham RMS ile Irms ilişkisi, bias ve ADC okuma davranışı birlikte incelenmelidir.
- Daha kesin ayrım için gerçek zaman damgalı ham ADC örnekleri ve/veya güvenli düşük gerilimli analog gözlem gerekir. Bu CSV ham dalga biçimi değildir.
- Ham CSV değiştirilmeden kaynak olarak korunur; bu rapor analiz çıktısıdır.

**Sonuç statüsü:** Zamanlama teşhisleri bu kayıtta genel olarak düzenli görünmektedir; RMS değişimlerinin nedeni belirlenmemiştir. Örnekleme kaynaklı tüm etkiler dışlanmış değildir. PF doğruluğu ve gerçek dalga biçimi hakkında doğrulama yapılmamıştır.
