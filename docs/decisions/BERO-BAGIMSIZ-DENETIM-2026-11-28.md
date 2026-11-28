# BERO — Bağımsız Denetim Sonucu ve Düzeltme Kaydı

**Tarih:** 2026-11-28  
**Copilot denetiminde incelenen commit:** `531c82039f892830658c777cae435f7c12d28b8a`  
**Denetim kapsamı:** Mimari, MOD2-GRV001/GRV002, 15 ESPHome YAML, bütünlük denetimi, kanıt arşivi ve açık riskler.

## 1. Bağımsız doğrulanan sonuçlar

- Ana klasör sorumlulukları ve PREBERO modül ayrımları tutarlıdır.
- Modül 2 genel amaçlı masaüstü geliştirme alanıdır.
- Modül 3 çamaşır makinesi ürün hedefidir; ürün kabulü tamamlanmış değildir.
- Modül 4 bulaşık makinesi ürün hedefidir; ön geliştirme Modül 2'de sürer, Modül 4 fiziksel ürün kabulü başlamamıştır.
- MOD2-GRV001 kapalı, V1.6 referans sürümüdür. Yeni PF çalışması MOD2-GRV002'de tutulur.
- ADS1115 No.1 tarihsel taslak/ayrı deney birimi; ADS1115 No.10 V1.6 ölçüm zinciridir. Katsayılar birimler arasında aktarılmaz.
- PZEM karşılaştırma referansıdır; mutlak ground truth değildir.
- GRV002'de PF katsayısı, bağımsız BERO PF yazılımı ve fiziksel deney sonucu henüz doğrulanmamıştır.

## 2. CI denetimi ve bulunan gerçek yazılım kusuru

İlk bütünlük denetimi run #8 için GitHub Actions sonucu ve iş logu doğrudan doğrulandı:

- 140 Markdown dosyası
- 150 göreli Markdown bağlantısı
- 16 YAML dosyası (15 ESPHome YAML + 1 workflow)
- Sonuç: PASS

Copilot'un işaret ettiği YAML merge anahtarı riski ayrıca küçük bir PyYAML 6.0.3 deneyiyle yeniden üretildi. İlk denetim betiği `flatten_mapping()` çağrısını yinelenen anahtar kontrolünden önce yaptığı için, YAML standardına göre geçerli olan `<<: *defaults` ile miras alınan bir anahtarın açıkça geçersiz kılınmasını hatalı biçimde yinelenen anahtar sayabiliyordu.

**Düzeltme:** `scripts/check_repo_integrity.py` artık önce yalnızca açıkça yazılmış anahtarları denetliyor; sonra YAML merge davranışını uyguluyor. Böylece gerçek açık anahtar tekrarları reddedilirken geçerli merge/override kullanımı kabul edilir.

**Regresyon testleri:** `tests/test_repo_integrity.py` içine şu beş durum eklendi:

1. Aynı mapping içinde açık yinelenen anahtar reddedilir.
2. Merge ile gelen değer açık anahtarla geçerli biçimde değiştirilebilir.
3. Birden fazla merge kaynağı kabul edilir.
4. Merge anchor'ının kendi içindeki açık yinelenen anahtar reddedilir.
5. ESPHome `!secret` ve `!lambda` özel etiketleri kabul edilir.

GitHub Actions workflow'u artık bu testleri YAML ve Markdown denetiminden önce çalıştırır. Yeni CI çalışması tamamlanmadan bu düzeltme için PASS iddiası kurulmaz.

## 3. Ham veri ve kanıt arşivi

GRV001 görev kaydında aşağıdaki özgün Home Assistant dışa aktarımları kaynak olarak anılıyor; bunların özgün dosya adları GitHub ağacında bulunmuyor:

- `history (9).csv`
- `history (10).csv`
- `history (25).csv`
- `history (27).csv`
- `history (28).csv`
- `history (30).csv`

Bazı türetilmiş özet CSV'ler ve raporlar depoda bulunur. Bunlar özgün ham dosyanın yerine geçmez.

Ayrıca kullanıcının ChatGPT Library alanında `history (39)(1).csv`, `history (41)(1).csv` ve `history (42).csv` adlı ham CSV dosyaları bulundu. Bu üç dosya sırasıyla 456, 1.069 ve 23.473 veri satırı içerir. Dosyalar Home Assistant entity kimlikleri ve zaman damgaları barındırır.

**Yayın kararı:** GitHub deposu herkese açıktır. Bu nedenle ev kullanımına ilişkin zaman serisi ham CSV'leri, kullanıcı açıkça onaylamadan herkese açık depoya yüklenmedi. Bu üç dosya ChatGPT Library'de mevcut; GitHub'a aktarım için ayrıca kullanıcı onayı gerekir. `history (9)/(10)/(25)/(27)/(28)/(30)` dosyaları da mevcut Library CSV listesinde bulunamadı; yeniden yüklenmeleri gerekebilir.

## 4. Tarihsel YAML kimlik alanları

15 ESPHome YAML dosyasının çoğunda fiziksel ESP envanter kimliği ve sabit ESPHome cihaz adı yoktur. Bu, yeni sürümlerde önlenmesi gereken tarihsel metadata eksikliğidir; geçmişe dönük kimlik uydurularak düzeltilmemelidir.

Yeni YAML sürümleri `PREBERO/SABLONLAR/KOD-BASLIK-SABLONU.md` şablonunu kullanmalı; fiziksel kart eşlemesi yapılmadıysa `ATANMADI` yazmalıdır. Tarihsel dosyalar arşiv olarak korunur.

## 5. Kapanmamış doğrulamalar

1. Kullanıcının Mac ortamında osiloskop klasörünün Unicode normalizasyonu için gerçek clone/pull ve ZIP açma testi.
2. V1.6 raporundaki konuşma PNG'si ile depodaki JPG'nin aynı görsel olduğunun doğrulanması.
3. SSR Faz A PZEM UDP alıcısına ait ham logun bulunması veya eksik olduğunun kesin olarak kapatılması.
4. Eksik eski history CSV dosyalarının kullanıcı kaynağından yeniden elde edilmesi.
5. ESPHome firmware derlemesi, cihaza yükleme ve fiziksel donanım testi.

CI PASS sonucu yalnızca Markdown göreli bağlantıları, YAML ayrıştırması ve bu betiğin regresyon testleri için geçerlidir. ESPHome semantiği, pin güvenliği, derleme ve fiziksel davranış için PASS anlamına gelmez.

## 6. ZIP başlangıç noktasıyla son depo karşılaştırması

Son doğrulama ağacında GitHub `main`, ZIP başlangıç commit'i `937c76ee3a0df105efdce7bf40dfdb55da391dc4` noktasından **114 commit ileride**, geride commit yoktur. Karşılaştırmada 129 dosya yolu değişikliği vardır: 84 rename, 30 ekleme, 13 değişiklik ve 2 silme. Güncel ağaçta 196 dosya bulunur: 141 Markdown, 16 YAML, 2 Python ve 1 test dosyası.

## 7. Son değerlendirme

**Mimari yeni modüller için hazırdır.** Görev/sürüm/kanıt şablonları ve modül sınırları tanımlıdır. Yeni modül açılışında fiziksel ESP kimliğinin atanması, ham dosyanın arşivlenmesi ve dosya-hash/rapor/yazılım sürümü bağının kurulması zorunlu başlangıç kontrolü olmalıdır.

**Kod-log-ham veri-rapor zinciri büyük ölçüde sürdürülebilir; ancak ham kaynak eksikleri nedeniyle henüz eksiksiz değildir.** Bu eksikler türetilmiş raporların geçerliliğini otomatik olarak ortadan kaldırmaz, fakat aynı analizlerin bağımsız biçimde yeniden üretilmesini sınırlar.
