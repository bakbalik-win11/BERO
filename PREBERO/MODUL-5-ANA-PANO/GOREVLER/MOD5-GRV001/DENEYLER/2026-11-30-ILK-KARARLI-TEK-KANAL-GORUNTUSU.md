# MOD5-GRV001 — İlk kararlı tek kanal osiloskop görüntüsü

- **Tarih:** 2026-11-30
- **Deney aşaması:** Osiloskop deney planı / Aşama A kapsamında ilk görüntü
- **Cihaz:** FNIRSI 2D15P
- **Kanal:** CH1 açık; CH2 kapalı
- **Durum:** İlk kararlı görüntü elde edildi; mutlak genlik doğrulaması bekliyor.

## 1. Amaç

Osiloskopta kararlı ve periyodik bir elektriksel sinyal elde etmek; temel zaman/frekans ve gerilim ölçümlerini ekranda okuyabilmek. Bu kayıt, henüz SCT013 akım testi veya iki kanal faz deneyi değildir.

## 2. Fotoğraftan okunan ekran değerleri

| Parametre | Ekranda görülen |
|---|---:|
| Frekans | 49.996 Hz |
| Periyot (frekansın karşılığı) | yaklaşık 20.00 ms |
| Örnekleme hızı | 625 kSa/s |
| Yatay zaman tabanı | H 20 ms |
| CH1 dikey ölçek | 20 V/div |
| CH1 prob katsayısı (osiloskop menüsü) | X1 |
| Vrms | 19.53 V |
| Ortalama (Avg) | 333.33 mV |
| Vp-p | 53.67 V |
| Vmax | 27.00 V |
| Vmin | -26.67 V |

## 3. Gözlem

- Ekranda düzenli ve tekrarlanan yaklaşık 50 Hz sinyal görüntülendi.
- Tetikleme (Trig'd) kararlı görüntü sağlayacak şekilde yakalandı.
- Pozitif ve negatif tepe değerleri birbirine yakın: +27.00 V ve -26.67 V.
- Ekrandaki Vp-p değeri, tepe değerlerinden hesaplanan 53.67 V ile tutarlıdır: 27.00 - (-26.67) = 53.67 V.
- Görüntü, kullanıcının FNIRSI ile elde ettiği ilk temiz/kararlı tek kanal osiloskop görüntüsüdür.

## 4. Önemli doğrulama notu — prob katsayısı

Fotoğraftaki fiziksel prob üzerinde **10X** işareti görülürken FNIRSI CH1 menüsünde **X1** seçili görünüyor. Bu uyumsuzluk çözülmeden ekrandaki Vrms, Vp-p, Vmax ve Vmin değerleri gerçek prob ucundaki mutlak gerilim olarak kesin kabul edilmeyecektir. Bir sonraki ölçümde fiziksel prob anahtarı/katsayısı ile osiloskop kanalındaki prob katsayısı aynı değere ayarlanmalı; ardından bilinen düşük gerilimli bir sinyalle ölçek doğrulanmalıdır.

Bu nedenle 19.53 Vrms ve 53.67 Vp-p değerleri **fotoğrafta görünen cihaz göstergeleridir; kalibre edilmiş gerçek sinyal genliği olarak onaylanmış değildir.**

## 5. Bu deneyin kapsamı dışındaki sonuçlar

- Sinyal kaynağı ve bağlantı düzeni bu fotoğraflardan kesin olarak tanımlanamıyor; trafo sekonderi olduğu varsayılmayacaktır.
- CH2 kapalı olduğundan gerilim-akım faz farkı gözlenmedi.
- SCT013 çıkışı, gerçek akım, Irms, aktif güç veya PF ölçülmedi.
- Bu kayıt bir osiloskop kullanım/kararlı görüntü başarısıdır; MOD5 enerji ölçer Vrms doğrulaması veya PF deneyi tamamlandı anlamına gelmez.

## 6. Sonraki adım

1. Prob üzerindeki 10X ayarı ile FNIRSI CH1 prob katsayısını eşleştir.
2. Aynı sinyali tekrar görüntüle; frekans ve genlik göstergelerini yeniden kaydet.
3. Sinyal kaynağını ve bağlantı noktalarını deney notuna açıkça yaz.
4. Daha sonra SCT013 sinyalini ayrı ve güvenli biçimde gözlemle.
5. İki kanalı birlikte bağlamadan önce FNIRSI kanal ground yapısını ve iki ölçüm noktasının referanslarını doğrula.

## 7. Kanıt

Bu kayıt, 2026-11-30 tarihinde kullanıcı tarafından konuşmada paylaşılan iki FNIRSI ekran fotoğrafına dayanmaktadır. Fotoğraflar bu commit kapsamında Git deposuna ikili dosya olarak eklenmemiştir; ekran değerleri ve yorumları bu raporda korunmuştur.
