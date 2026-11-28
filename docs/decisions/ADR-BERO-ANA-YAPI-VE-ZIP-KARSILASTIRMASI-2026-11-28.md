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

1. **Tamamlandı:** 140 Markdown dosyasındaki 148 göreli bağlantı GitHub Actions ile tarandı; kopuk yerel dosya/klasör bağlantısı bulunmadı. Harici URL ve başlık (#anchor) doğrulaması bu kontrolün kapsamında değildir.
2. Osiloskop klasörünün ASCII adla yeniden adlandırılması gerekip gerekmediği, Mac üzerinde gerçek clone/pull ve ZIP açma testiyle kararlaştırılmalıdır. Mevcut dosya yolları topluca değiştirilmeden önce referans taraması yapılmalıdır.
3. Yeni modül açıldığında modül indeksi, hedef, görev, imalat ve tarihçe bağlantıları birlikte kontrol edilmelidir.


## 8. Sonraki denetim ve güncel ZIP karşılaştırması — 2026-11-28

Bu ADR ilk yazıldığında karşılaştırma hedefi `7db10ea756207713c06fe49c833fd79db8791be8` idi. Daha sonra yapılan depo düzenleme commit'leri nedeniyle karşılaştırma güncel `main` üzerinde tekrarlandı.

- **ZIP başlangıç commit'i:** `937c76ee3a0df105efdce7bf40dfdb55da391dc4`
- **Güncel karşılaştırma hedefi:** `e6b20b3037408599ab96aaf7374a35669e1d63e8`
- **Commit farkı:** GitHub 77 commit ileride; ZIP başlangıcından geride commit yok.
- **Dosya yolu değişikliği:** 121 toplam; 84 yeniden adlandırma/taşıma, 26 ekleme, 9 değiştirme, 2 silme.
- **Güncel ağaç:** 192 dosya (blob); 140 Markdown ve 15 YAML dosyası.

Bu rakamlar dosya yolu karşılaştırmasıdır; 121 farklı dosyanın tamamının içeriği bağımsız olarak satır satır yeniden incelendiği anlamına gelmez.

### Denetimde yapılan ek düzeltmeler

- Ortak YAML başlık şablonuna fiziksel ESP envanter kimliği ve sabit ESPHome cihaz adı alanları eklendi. Eski sürüm dosyaları tarihsel kanıtı korumak için geriye dönük değiştirilmedi.
- Modül 3 ve Modül 4 hedef belgelerindeki belirsiz “kaba yazılım taslağı” ifadeleri, depoda bulunan gerçek firmware/arşiv durumuna göre netleştirildi.
- Modül 4'ün ürün hedefi kimliği ile henüz başlamamış fiziksel ürünleştirme ve saha kabulü birbirinden ayrıldı.
- Modül 2 imalat kaydında ADS1115 No.1 tarihsel deney planı ile GRV001 V1.6 ve GRV002'nin ADS1115 No.10 ölçüm zinciri ayrıştırıldı.
- GRV001 görev kökündeki eski `KOD/`, `LOG/`, `RAPOR/`, `RAPORLAR/`, `TESTLER/` ve V1.6 `LOGS/` alanlarının tarihsel kayıt olduğu; yeni sürüm kanıtlarının sürüm klasöründe tutulacağı belgelendi.
- Markdown bağlantı taramasında GitHub kod aramasının döndürdüğü 47 Markdown dosyası incelendi. Bir gerçek kopuk PZEM UDP log bağlantısı bulundu; ham alıcı logunun depoda olmadığını belirtecek şekilde bağlantı kaldırıldı. Aynı taramada bir YAML dosyasındaki C/C++ benzeri kod metni regex tarafından yanlışlıkla bağlantı gibi algılandı; bu iki eşleşme gerçek Markdown bağlantısı değildir.
- V1.6 raporundaki ham CSV atfı, depoda bulunan `VERI/V1.6/kalibre-yeni-formul-karma-2026-11-22.csv` dosyasına bağlandı. Dosyada 1.793 veri satırı doğrulandı. İlk konuşma ekindeki dosyayla bayt düzeyinde özdeşlik kontrolü yapılmadı.

### Açık kalan doğrulamalar

1. GitHub kod aramasının bulduğu 47 Markdown dosyasındaki göreli bağlantılar tarandı; bir kopuk bağlantı düzeltildi. Bu yöntem 140 Markdown dosyasının tamamı üzerinde yerel bir linker çalıştırmakla aynı kapsamda değildir. Tam ağaç taraması hâlâ açık bakım işidir.
2. Osiloskop klasörünün Unicode normalizasyonu, kullanıcının Mac ortamında gerçek `git clone`, `git pull` ve ZIP açma testiyle doğrulanmadı. Klasör adı bu nedenle değiştirilmedi.
3. Tarihsel YAML dosyalarının ESP envanter kimliği ve sabit ESPHome adı alanları eksik olabilir. Eski sürümlere geriye dönük kimlik uydurulmayacak; bu alanlar yeni sürümlerde zorunlu olacaktır.
4. V1.6 raporunda konuşma eki olarak belirtilen PNG'nin depodaki JPG ile aynı görsel olduğu doğrulanmadı; bu eşdeğerlik iddia edilmez.

Bu denetim kodun ESPHome derlemesini veya fiziksel donanım davranışını yeniden test etmemiştir. Depodaki test durumu, mevcut kayıtların kanıt seviyesiyle sınırlıdır.


### 8.1. Denetim değişiklikleri sonrası son karşılaştırma

Yukarıdaki 77 commit / 121 yol değişikliği, ara denetim anının sayılarıdır. 8.2 bölümündeki daha yeni sayılar güncel karşılaştırmanın yerine geçer. Son bakım düzeltmeleri commit edildikten sonra ZIP başlangıç commit'iyle karşılaştırma tekrarlandı:

- **Denetim içeriği tamamlandıktan sonraki karşılaştırma hedefi:** `702d276bbdd7306199150cd01934245f9282317a`
- **Commit farkı:** 93 ileride, 0 geride.
- **Dosya yolu değişikliği:** 123 toplam; 84 yeniden adlandırma/taşıma, 26 ekleme, 11 değiştirme, 2 silme.
- **Ağaç sayımı:** 192 blob; 140 Markdown ve 15 YAML.

Bu son sayılar, denetim sırasında yapılan dokümantasyon düzeltmelerini de içerir. ZIP hâlâ eski başlangıç anlık görüntüsüdür; güncel çalışma kaynağı GitHub main'dir.


### 8.2. Son bütünlük kontrolü ve güncel ZIP karşılaştırması

Son dokümantasyon ve otomatik denetim düzeltmeleri sonrasında GitHub `main` yeniden okundu ve ZIP başlangıç commit'iyle karşılaştırıldı.

- **Güncel GitHub main (bu karşılaştırma anı):** `5aa362c72e65cc93cccf454bddb0c3c9cc0dd6ce`
- **ZIP başlangıç commit'i:** `937c76ee3a0df105efdce7bf40dfdb55da391dc4`
- **Commit farkı:** GitHub 107 commit ileride; ZIP başlangıcından geride commit yok.
- **Dosya yolu değişikliği:** 127 toplam; 84 yeniden adlandırma/taşıma, 28 ekleme, 13 değiştirme, 2 silme.
- **Güncel depo ağacı:** 194 dosya; 140 Markdown, 16 YAML (15 ESPHome yapılandırması + 1 GitHub Actions workflow), 1 Python denetim betiği.

#### GitHub Actions bütünlük denetimi

- Workflow: `.github/workflows/repository-integrity.yml`
- Denetim betiği: `scripts/check_repo_integrity.py`
- Son çalışma: [Repository integrity — başarılı](https://github.com/bakbalik-win11/BERO/actions/runs/46168861011)
- Sonuç: 140 Markdown dosyası, 150 göreli bağlantı ve 16 YAML dosyası kontrol edildi; kopuk göreli bağlantı veya YAML sözdizimi hatası bulunmadı.

Bu CI kontrolü yerel Markdown dosya/klasör hedeflerini ve YAML sözdizimini doğrular. Harici URL erişilebilirliği, Markdown başlık (#anchor) hedefleri, ESPHome firmware derlemesi, OTA yükleme veya fiziksel donanım davranışını doğrulamaz.

#### Bu turda giderilen belge tutarsızlıkları

- Ana `README.md` dosyasına otomatik depo bütünlük denetiminin kapsamı ve sınırları eklendi.

- Modül 4'ün ürün hedefi kimliği ile Modül 2'de devam eden ön geliştirme durumu tüm ana durum belgelerinde aynı hale getirildi.
- MOD2-GRV001'in kapalı durumu ile eski görev taslağındaki “henüz tamamlanmış değildir” ifadesi arasındaki çelişki giderildi; eski plan bölümleri tarihsel olarak etiketlendi.
- DS3231 NTP referans YAML dosyasına amaç, bağlantı, beklenen davranış ve test sınırını açıklayan yorum başlığı eklendi; çalıştırılabilir yapılandırma değiştirilmedi.
- YAML başlık standardı dışındaki tarihsel dosyalara fiziksel ESP kimliği uydurulmadı.

#### Hâlâ açık doğrulamalar

1. Osiloskop klasör adının Unicode normalizasyonu, kullanıcının Mac ortamında gerçek `git clone`, `git pull` ve ZIP açma testiyle doğrulanmalı.
2. Harici web URL'lerinin erişilebilirliği ve Markdown başlık bağlantıları ayrıca denetlenmeli.
3. Tarihsel YAML dosyalarında eksik olan fiziksel ESP envanter kimliği ve sabit cihaz adı geçmişe dönük tahmin edilmemeli; yeni sürümlerde doldurulmalı.
4. V1.6 raporunda belirtilen konuşma PNG'si ile depodaki JPG'nin aynı görsel olduğu doğrulanmadı.
5. SSR Faz A PZEM UDP alıcısına ait ham log dosyası GitHub'da bulunamadı; raporda kanıt eksikliği açıkça belirtiliyor.
6. ESPHome YAML dosyaları derlenmedi ve fiziksel cihazlarda yeniden test edilmedi. CI'nin PASS sonucu yalnızca YAML sözdizimi kontrolüdür.

Bu karşılaştırma, ZIP arşivinin eski başlangıç anlık görüntüsü olduğunu; devam eden çalışma kaynağının GitHub `main` olduğunu teyit eder.
