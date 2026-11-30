# MOD5-GRV001 — RN trafo sekonder boşta gerilim doğrulaması

- **Tarih:** 2026-11-30
- **Deney:** İzole trafo sekonderinde boşta AC geriliminin multimetre, osiloskop ve üretici tablosuyla karşılaştırılması
- **Durum:** **Ölçüm uyumu başarılı; model/etiket eşleşmesi ayrıca teyit edilmeli.**

## 1. Amaç

FNIRSI 2D15P ile görüntülenen sinyalin gerçek AC gerilim seviyesini bağımsız multimetre ölçümü ve paylaşılan trafo teknik veri tablosundaki boşta sekonder değeriyle karşılaştırmak. Bu aşama ADS1115 bağlantısı veya BERO gerilim ölçüm zincirinin doğrulanması değildir.

## 2. Kaynak ve bağlantı bilgisi

- Kaynak: RN serisi, 230 V AC primerli, 12 V nominal sekonderli izolasyon trafosu.
- Ölçüm noktası: Sekonder A-B uçları arası (kullanıcının bildirdiği bağlantı).
- Ölçüm koşulu: Boşta sekonder; sekondere nominal yük bağlandığına dair kayıt yok.
- Osiloskop: FNIRSI 2D15P, CH1, prob fiziksel anahtarı 1X, kanal ayarı X1 olarak bildirildi.
- Multimetre: FNIRSI multimetre modu, AC Volt ölçümü; kullanıcı HOLD'un açık olmadığını belirtti.

**Kimlik notu:** Trafonun fiziksel etiketi önceki incelemede RN130024 olarak okunmuştu. Kullanıcının paylaştığı teknik veri tablosunda ise RN130424 / 12 V varyantı satırı esas alınarak 18,60 V boşta değeri okundu. Bu iki model kodunun aynı ürün/aynı varyant olduğunu doğrulayan belge henüz yoktur. Bu nedenle tablo karşılaştırması güçlü bir teknik uyumdur; kesin parça eşleşmesi olarak değerlendirilmemelidir.

## 3. Ölçüm sonuçları

### 3.1 FNIRSI osiloskop — CH1

| Parametre | Ölçülen/görüntülenen değer |
|---|---:|
| Frekans | 50.008 Hz |
| Vrms | 19.34 V |
| Vp-p | 53.33 V |
| Vmax | +27.00 V |
| Vmin | -26.33 V |
| CH1 dikey ölçek | 10 V/div |
| Prob katsayısı | 1X (fiziksel prob ve kanal ayarı kullanıcı tarafından doğrulandı) |

Tepe-tepe kontrolü: 27.00 - (-26.33) = 53.33 V; ekrandaki Vp-p ile tutarlıdır.

### 3.2 FNIRSI multimetre — AC Volt

| Parametre | Değer |
|---|---:|
| Sekonder A-B AC ölçümü | 18.683 V |

Kullanıcı HOLD'un açık olmadığını bildirdi; değer canlı ölçüm olarak kaydedildi.

### 3.3 Paylaşılan teknik veri tablosu

| Parametre | Veri tablosunda görülen |
|---|---:|
| Primer nominal gerilimi | 230 V AC |
| Sekonder nominal gerilimi | 12 V AC |
| Sekonder nominal akımı | 0.167 A |
| Boşta sekonder gerilimi | 18.60 V AC |

12 V değeri nominal yük koşulundaki sekonder değeridir; boşta beklenen gerilim olarak kullanılmamalıdır. Bu deneyde karşılaştırılması gereken değer 18.60 V AC boşta gerilimidir.

## 4. Sayısal karşılaştırma

### Multimetre – veri tablosu

- Ölçüm: 18.683 V
- Tablo boşta değeri: 18.600 V
- Mutlak fark: 0.083 V
- Bağıl fark: 0.083 / 18.600 × 100 = **%0.45**

Bu, multimetre okumasının tabloda verilen boşta gerilim değerine çok yakın olduğunu gösterir.

### Osiloskop – multimetre

- Osiloskop Vrms: 19.34 V
- Multimetre AC: 18.683 V
- Mutlak fark: 0.657 V
- Multimetreye göre bağıl fark: yaklaşık **%3.52**

İki cihaz aynı gerilim seviyesini gösteriyor; ancak aradaki fark sıfır değil. Osiloskop RMS hesabı, dalga biçimi, prob/kanal ölçeklemesi ve cihaz doğrulukları sonraki aşamada ayrıca kontrol edilmelidir.

### Sekonderden primere oranlayarak hesap

Tablo boşta sekonder geriliminin 230 V primerde 18.60 V olduğu varsayımıyla:

V_primer eşdeğeri = 230 × (18.683 / 18.600) = **231.03 V AC**

Bu değer doğrudan şebeke ölçümü değildir. Trafo oranı ve tablo referansı kullanılarak elde edilmiş yaklaşık eşdeğer primer gerilimidir; regülasyon, frekans ve ölçüm toleranslarından etkilenir.

## 5. Sonuç ve yorum

1. Sekonder A-B arasında multimetreyle okunan 18.683 V AC, paylaşılan tabloda görülen 18.60 V boşta değerine yaklaşık %0.45 yakındır.
2. Bu nedenle 18.6 V civarındaki boşta sekonder gerilimi beklenen bir sonuçtur; 12 V nominal sekonder değeriyle çelişmez.
3. Osiloskop 19.34 Vrms göstermiştir. Multimetreyle aynı mertebededir; fakat yaklaşık %3.52 farkın nedeni henüz açıklanmış değildir.
4. Yaklaşık 231.03 V primer eşdeğeri yalnızca oranlama hesabıdır; şebekenin doğrudan ölçümü olarak raporlanamaz.
5. Bu deney, trafo sekonderinin boşta AC seviyesinin bağımsız ölçüm ve veri tablosuyla karşılaştırılmasında **başarılı** kabul edilmiştir. ADS1115 girişine doğrudan bağlantı için onay değildir.

## 6. Güvenlik ve sonraki adım

- 18.6 V AC RMS sekonder doğrudan ADS1115 girişlerine bağlanmayacaktır.
- ADS1115 öncesinde uygun zayıflatma, AC dalga için bias/offset, giriş koruması ve ADC ortak-mod/giriş sınırları tasarlanıp doğrulanmalıdır.
- Bir sonraki deneyde prob katsayısı tekrar kontrol edilerek osiloskop RMS değeri multimetreyle karşılaştırılmalı; mümkünse dalga şekli ve RMS hesap yöntemi de kaydedilmelidir.
- Trafonun fiziksel etiketindeki model kodu ile veri tablosundaki model/varyant kodu eşleştirilmelidir.

## 7. Kanıt ve kayıt sınırı

Bu rapor 2026-11-30 tarihinde konuşmada paylaşılan FNIRSI osiloskop ve multimetre fotoğrafları ile teknik veri tablosu ekran görüntülerine dayanır. Görseller bu commit kapsamında Git deposuna ikili dosya olarak eklenmemiştir; okunan değerler ve hesaplamalar metin olarak korunmuştur.
