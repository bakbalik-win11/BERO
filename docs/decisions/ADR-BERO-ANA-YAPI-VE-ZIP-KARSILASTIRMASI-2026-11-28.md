# ADR — BERO ana proje yapısı ve ZIP karşılaştırması

- **Tarih:** 2026-11-28
- **Durum:** KABUL EDİLDİ
- **Kapsam:** BERO GitHub deposu, PREBERO klasör mimarisi ve BERO_YENI.zip karşılaştırması
- **Karşılaştırma başlangıcı:** ZIP içindeki Git HEAD `937c76ee3a0df105efdce7bf40dfdb55da391dc4`
- **Karşılaştırma hedefi:** GitHub main `7db10ea756207713c06fe49c833fd79db8791be8`

## 1. Karar

BERO deposunun mevcut ana kök yapısı korunur. Yeni ve gelecekteki modüller, PREBERO altında ortak bir şablon ve standart modül iskeleti üzerinden açılır. Henüz ihtiyaç oluşmamış modüller boş klasörler halinde önceden oluşturulmaz.

Ana kök alanları:

- `DONANIM/`: Sensör, kart, bileşen ve ekipman teknik kayıtları.
- `ENVANTER/`: Fiziksel varlıklar, miktarlar, yaşam döngüsü ve cihaz kimlikleri.
- `OGRENME/`: Ekipman ve teknik konularda bağımsız öğrenme kayıtları.
- `PREBERO/`: Modül, görev, imalat, deney, kod sürümü, veri, log ve rapor hazırlık alanı.
- `docs/decisions/`: Depo genelini etkileyen mimari ve teknik karar kayıtları.
- Kök `README.md`: Depo haritası ve çalışma başlangıç noktası.

## 2. PREBERO modül standardı

Her modül kökünde şu giriş ve çalışma alanları bulunur:

```text
MODUL-N-...
├── README.md
├── HEDEFLER.md
├── GOREVLER/
│   └── MODN-GRVnnn/
│       ├── GOREV.md
│       ├── VERI/
│       └── V1.0/
│           ├── [kod veya YAML]
│           ├── LOG/
│           └── RAPOR/
├── IMALAT/
│   └── IMALAT.md
└── TARIHCE.md
```

Bu iskelet başlangıç standardıdır; görev ve donanımın gerçek ihtiyacına göre ek alt klasörler açılabilir. Eski kayıtlar sırf yeni standarda benzemiyor diye silinmez veya zorla taşınmaz. Yeni kayıtlar standart sürüm klasörlerinde açılır.

Ortak şablonlar `PREBERO/SABLONLAR/` altında tutulur. Modül 2'nin özel şablonları `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/SABLONLAR/` içinde korunur. Böylece Modül 2'ye özgü rapor ayrıntıları diğer modüllere zorunlu kılınmaz.

## 3. Modül giriş dosyaları ve bağlantı düzeltmesi

- Modül 1, 3, 4 ve 5 için `README.md` indeks dosyaları eklendi.
- Modül 2 README'si ortak PREBERO şablon merkezine bağlandı.
- PREBERO README'sine ortak şablon merkezi ve yeni modül açılış kuralı eklendi.
- Envanterde artık mevcut olmayan `../GOREVLER/GRV-003/RAPOR/README.md` bağlantısı, var olan Modül 1 imalat kaydına yönlendirildi.
- Yeni ve güncellenen 15 temel Markdown dosyasının göreli bağlantıları kontrol edildi; kontrol sonunda kopuk iç bağlantı bulunmadı.

## 4. ZIP karşılaştırması

ZIP arşivinin içindeki Git deposu şu commit'teydi:

`937c76ee3a0df105efdce7bf40dfdb55da391dc4`

Karşılaştırma anındaki GitHub main:

`7db10ea756207713c06fe49c833fd79db8791be8`

GitHub, ZIP'in commit'inden **75 commit ilerideydi**; geride commit yoktu. GitHub compare sonucu 119 dosya yolu değişikliği gösterdi:

- 84 yeniden adlandırma/taşıma,
- 24 ekleme,
- 9 değiştirme,
- 2 silme.

Önemli taşıma: `PREBERO/MODUL-2-AKIM-TESTLERI/` içeriği `PREBERO/MODUL-2-MASAUSTU-GELISTIRME/` altına taşınmış; GRV001 sürüm geçmişi korunmuş ve GRV002 PF çalışmaları eklenmiştir. ZIP eski klasör adını içerdiğinden güncel çalışma kaynağı olarak kullanılmamalıdır.

## 5. ZIP paketleme bulguları

- ZIP içinde 168 Git tarafından izlenen dosya bulunuyor.
- Arşiv toplam 691 kayıt içeriyor; buna `.git/` içeriği ve macOS `__MACOSX/` metadata kayıtları da dahil.
- ZIP'in osiloskop klasör adında Türkçe büyük İ karakteri ayrışmış Unicode biçimde yer alıyor. Arşiv Linux ortamında açıldığında Git, bu klasördeki üç firmware dosyasını silinmiş ve ayrışmış karakterli klasörü yeni dosya gibi algıladı.
- Bu durum firmware içeriğinin GitHub'dan silindiğini göstermez. Güncel GitHub ağacında firmware dosyaları mevcuttur.
- Yeni paylaşım ZIP'leri hazırlanırken `.git/` ve `__MACOSX/` dışarıda bırakılmalı; Unicode dosya adı tutarlılığı ayrıca doğrulanmalıdır.

## 6. Koruma ilkeleri

- MOD2-GRV001 V1.0–V1.6 geçmişi ve mevcut V1.6 referansı korunur.
- MOD2-GRV002 PF araştırması ayrı görevdir; GRV001'in kalibrasyonuna doğrudan yazılmaz.
- Ham CSV ve log kayıtları değiştirilmez; analiz çıktıları ayrı saklanır.
- Başarılı kod sürümlerinin gerçek log örneği ve log yorumları raporda tutulur.
- Başarısız/sonuçsuz deneyler de tarihsel kanıt olarak saklanır.
- Yeni modül açılışında önce PREBERO ortak şablonları kullanılır; ihtiyaç yokken boş modül/alt klasör üretilmez.

## 7. Sonraki bakım işleri

1. Depodaki tüm Markdown dosyaları için kapsamlı iç bağlantı taraması ayrı bakım işi olarak tamamlanmalıdır. Bu ADR'de 15 temel yapı belgesi kontrol edilmiştir; 127 Markdown dosyasının tamamı taranmış değildir.
2. Osiloskop klasörünün ASCII adla yeniden adlandırılması gerekip gerekmediği, Mac üzerinde gerçek clone/pull ve ZIP açma testiyle kararlaştırılmalıdır. Mevcut dosya yolları topluca değiştirilmeden önce referans taraması yapılmalıdır.
3. Yeni modül açıldığında modül indeksi, hedef, görev, imalat ve tarihçe bağlantıları birlikte kontrol edilmelidir.
