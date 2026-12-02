# MOD2-GRV002 — Adımlı Kod Deney Serisi

**Amaç:** BERO aktif güç/PF hesabını, her adımda tek teknik farkı deneyerek geliştirmek. Önceki kod sürümleri korunur; her STEP ayrı YAML ve ayrı sonuç kaydıdır.

## Kurallar
- Her STEP, taban YAML'dan kopyalanır; önceki kaynak dosyalar değiştirilmez.
- Her adımda yalnız deney sorusunu sınamak için gerekli değişken değiştirilir.
- ESPHome derleme, OTA yükleme, runtime ve fiziksel ölçüm durumları ayrı kaydedilir.
- Bir kodun veri üretmesi, ölçümün doğru olduğunu göstermez.
- Sonuç görülmeden sonraki kod farkı eklenmez.
- PF trim, K(x) veya ölçek ayarı deney sorusu değilse değiştirilmez.

## Adım durumu

| Adım | Kapsam | Durum |
|---|---|---|
| STEP-01 — Aynı pencerede iki güç/PF hesabı | 50 Hz Fit ve komşu ham gerilim ortalaması karşılaştırması | **Çalıştırıldı; iki hesap da PF/güç doğrulamasını geçemedi** |
| STEP-02 — PZEM referans kayıt kapsamı | Sabit yükte PZEM V/I/P/PF kayıtlarının birkaç dakika kesintisiz alındığını doğrulama | **Bekliyor** |
| STEP-03 — V-I örnek zaman ilişkisi | ADS1115 dönüşüm zamanlarını ve kanal arası zaman farklarını tanılamak; hesap formülünü değiştirmeden ölçüm zamanlamasını görünür kılmak | **STEP-02 sonrasına planlandı; YAML henüz yok** |

## Dosyalar
- [STEP-01 deney raporu ve sonuç](STEP-01-AYNI-PENCERE-Iki-HESAP.md)
- [STEP-01 tam ESPHome YAML](STEP-01-AYNI-PENCERE-Iki-HESAP.yaml)
- [STEP-02 PZEM kayıt kontrolü](STEP-02-PZEM-REFERANS-KAYIT-KAPSAMI.md)

RN-SCT-VI-PF-0.3 ve MOD2-GRV001 V1.6 kaynakları değiştirilmeden korunur. ZMPT101B ana PF deney planı ayrı yürür.
