# BERO Ana Sürüm ve Tek Rapor Yapısı — Taslak

> **Durum: TASLAK — onaylanmadı, mevcut depo standardının yerine geçirilmedi.**
>
> Bu belge, BERO'nun çalışma kimliği, kod gelişimi, rapor ve deney kanıtlarını daha az kayıt noktasıyla takip etmek için önerilen yapıyı tanımlar. Amaç mevcut kayıtları hemen taşımak veya yeniden adlandırmak değildir.

## 1. Çıkış noktası ve hedef

BERO'da bugünkü temel sorun; çalışma akışı, kilometre taşları, kod sürümleri, raporlar ve deney kanıtlarının birbirine karışabilmesidir. Kayıt sayısı arttıkça hangi kodun hangi çalışmadan doğduğu, hangi sürümün son kabul edilen sürüm olduğu ve gerçek log/verinin nerede bulunduğu zorlaşır.

Önerilen yaklaşım:

- **Ana sürüm**, kronolojik sıra numarası değil, bağımsız bir çalışma/araştırma kimliğidir.
- Her ana sürümün **tek bir ana raporu** bulunur.
- Alt sürümler, aynı ana çalışma içindeki kod veya teknik çözüm gelişimini gösterir.
- Kod, log ve ham veri raporun içine yığılmaz; sürüm ve deney kimliğiyle ayrı klasörlerde saklanır.
- Rapor, gelişimin özetini ve kanıtların adreslerini tutar.
- Akış, kilometre taşı ve kod kendi anlamlarını korur; ana sürüm kimliği üzerinden ilişkilendirilir.

Bu modelde bugün V4 üzerinde, yarın V8 üzerinde çalışılabilir. V8'in V4'ten sonra yapılmış olması gerekmez. V4 ve V8 farklı konulara ait bağımsız çalışma kimlikleridir.

## 2. Kimliklerin anlamı

| Kimlik | Anlamı | Örnek |
|---|---|---|
| Görev kimliği | Mevcut PREBERO görev numarası; görev kimliği sabit kalır | `MOD2-GRV003` |
| Ana sürüm | Bağımsız çalışma/araştırma alanı | `V4`, `V8` |
| Alt sürüm | Ana sürüm içindeki kod/teknik çözüm revizyonu | `V4.1`, `V4.2`, `V4.3` |
| Deney/kanıt paketi | Belirli alt sürümle ilişkili tek test çalışmasının log ve veri grubu | `V4.3.1`, `V4.3.2` |
| Kilometre taşı | Ulaşılması gereken hedef ve kabul koşulu | `KM-04` |
| Akış kaydı | Kronolojik olarak ne yapıldığını ve hangi kararın alındığını gösteren kısa kayıt | `AK-018` |

**Önemli ayrım:** `V4.3.1` klasörü kodun yeni bir sürümü anlamına gelmez. Bu taslakta `V4.3` kod/çözüm sürümüne bağlı birinci deney veya kanıt paketini ifade eder. İkinci tekrar `V4.3.2` olabilir. Böylece kod sürümü ile test tekrarı birbirine karıştırılmaz.

Ana sürüm numarası tarih, sıra veya önem derecesi belirtmez. Yeni bir konu için V8 kullanılabilir; V5, V6 ve V7'nin önceden açılmış olması gerekmez. Numaralar benzersiz çalışma kimliği olarak seçilir.

## 3. Önerilen klasör düzeni

Örnek bir görev altında:

```text
MOD2-GRV003/
├── GOREV.md
├── ANA-SURUMLER/
│   ├── V4/
│   │   ├── V4-RAPOR.md
│   │   ├── KOD/
│   │   │   ├── V4.1/
│   │   │   │   └── MOD2-GRV003_V4.1.yaml
│   │   │   ├── V4.2/
│   │   │   │   └── MOD2-GRV003_V4.2.yaml
│   │   │   └── V4.3/
│   │   │       └── MOD2-GRV003_V4.3.yaml
│   │   └── VERI/
│   │       ├── V4.1.1/
│   │       │   ├── LOG/
│   │       │   ├── HAM-VERI/
│   │       │   └── NOTLAR.md
│   │       ├── V4.2.1/
│   │       │   ├── LOG/
│   │       │   ├── HAM-VERI/
│   │       │   └── NOTLAR.md
│   │       ├── V4.3.1/
│   │       │   ├── LOG/
│   │       │   ├── HAM-VERI/
│   │       │   └── NOTLAR.md
│   │       └── V4.3.2/
│   │           ├── LOG/
│   │           ├── HAM-VERI/
│   │           └── NOTLAR.md
│   └── V8/
│       ├── V8-RAPOR.md
│       ├── KOD/
│       └── VERI/
└── ...
```

Bu ağaç bir örnektir; nihai klasör isimleri ve mevcut görev ağacına entegrasyonu henüz kararlaştırılmamıştır. Mevcut `GOREV.md`, `TARIHCE.md`, `DURUM.md`, `GOREVLER/`, `RAPOR/` ve sürüm klasörleri bu taslak onaylanmadan taşınmaz veya silinmez.

### Klasörlerin sorumluluğu

- `V4-RAPOR.md`: V4'ün tek ana raporu. Amaç, kapsam, kararlar, V4.1 → V4.2 → V4.3 gelişimi, sonuç, sınırlamalar ve kanıt bağlantıları burada bulunur.
- `KOD/V4.x/`: Her alt sürümün değiştirilmeyen kaynak kodu. Yeni revizyon yeni klasör/dosya oluşturur; eski kodun üzerine yazılmaz.
- `VERI/V4.x.y/`: İlgili kod alt sürümüne ait deney/test paketi. Gerçek loglar, ham CSV/veri, ölçüm fotoğrafları ve kısa test notu burada saklanır.
- `GOREV.md`: Görevin genel tanımı ve ana sürümlere giriş noktaları. Her deneyin ayrıntılı raporuna dönüşmez.

Büyük dosyalar veya çok sayıda ham örnek varsa ilgili kanıt paketi içinde alt klasörlere ayrılır. Rapor içinde ham veri kopyalanmaz; yalnızca sonuç özeti ve dosya bağlantısı bulunur.

## 4. Tek ana raporun içeriği

Her ana sürüm için yalnızca bir ana rapor oluşturulur. Örnek: `V4-RAPOR.md`.

Raporun önerilen bölümleri:

1. **Kimlik ve durum:** Görev kimliği, ana sürüm, konu, sorumlu/karar sahibi (biliniyorsa), durum ve son kabul edilen alt sürüm.
2. **Amaç ve problem:** Bu çalışma neden açıldı, hangi soruya cevap arıyor?
3. **Kapsam ve sınırlar:** Neler bu çalışmanın içinde/dışında?
4. **Donanım ve bağlantı:** Kullanılan parçalar, modeller, fiziksel bağlantılar ve ölçüm düzeni. Ortak donanım kayıtlarına bağlantı verilir; gereksiz kopya oluşturulmaz.
5. **Gelişim çizgisi:** V4.1, V4.2, V4.3 gibi her alt sürüm için kısa olarak:
   - Ne değişti?
   - Neden değişti?
   - Hangi deney/kanıt paketiyle sınandı?
   - Sonuç ne oldu?
   - Hangi karar alındı?
6. **Deney sonuçlarının özeti:** Ölçümler, karşılaştırmalar, başarılı/başarısız/sonuçsuz testler ve yorumları.
7. **Son karar ve kabul:** Hangi alt sürüm kabul edildi, hangi koşullarda kabul edildi?
8. **Bilinen sınırlar ve açık işler:** Doğrulanmamış noktalar, başarısız testler ve sonraki çalışma ihtiyacı.
9. **Kanıt dizini:** İlgili kod ve `VERI/` paketlerine doğrudan bağlantılar.

Rapor yaşayan tek ana belgedir; çalışma ilerledikçe yeni alt sürüm özeti aynı dosyaya eklenir. Her alt sürüm için yeni bir rapor açılmaz. Raporun eski gelişim kayıtları silinmez; gerekli düzeltmeler izlenebilir biçimde yapılır.

## 5. Alt sürüm ve final kuralı

Örnek:

- `V4.1`: İlk çalışan/denenen çözüm.
- `V4.2`: Aynı ana çalışma içinde geliştirme.
- `V4.3`: Sonraki geliştirme ve kabul edilen son çözüm.

Bir ana sürümün raporunda şu alanlar açıkça gösterilir:

- **Ana sürüm:** V4
- **Son kabul edilen alt sürüm:** V4.3
- **Ana sürüm durumu:** FINAL / DEVAM EDİYOR / DURDURULDU / ARŞİV
- **Final gerekçesi:** Hangi kabul koşulları sağlandı, hangi sınırlamalar kaldı?

`FINAL` sürüm numarasının parçası değildir; durum bilgisidir. V4.3'ün FINAL olması, V4.1 ve V4.2'nin geçmiş kayıtlarını geçersiz kılmaz. V4.4 gibi yeni bir geliştirme açılırsa rapordaki son durum ve final bilgisi yeniden değerlendirilir. Önceki kabul edilmiş durumun geçmişi korunur.

Yeni bir teknik konu veya bağımsız araştırma için yeni ana sürüm açılır. Ana sürüm numarasının art arda gelmesi şart değildir.

## 6. Akış, kilometre taşı ve kodun birbirinden ayrılması

Bu model bunları tek dosyada eritmez:

- **Akış:** Ne zaman ne yapıldı, ne gözlendi, hangi karar alındı? Kronolojik ve kısa kayıt. İlgili ana sürüm ve kanıt paketine referans verir.
- **Kilometre taşı:** Hangi hedefe ulaşılacak, kabul kriteri nedir, durumu nedir? Bir veya birden fazla ana sürüme bağlanabilir.
- **Kod:** Çalışan uygulamanın tam sürümü ve kendi teknik açıklaması. Kod başlığında amaç, donanım, bağlantı, parametreler, beklenen davranış ve bilinen sınırlar bulunur.
- **Ana sürüm raporu:** Bu çalışmanın gelişimini ve teknik sonucunu tek yerde anlatır.
- **Log/veri:** Gerçek test kanıtıdır; raporun yerine geçmez ve rapora kopyalanmaz.

Böylece aynı kilometre taşı farklı ana sürümlerde yapılan çalışmalardan beslenebilir; bir ana sürüm de birden fazla kilometre taşına katkı sağlayabilir. Bağlantı kurulur, fakat kavramlar birbirinin yerine kullanılmaz.

## 7. Güncelleme yükünü azaltan asgari iş akışı

Kayıt sistemi unutulduğunda çalışmaz. Bu nedenle her küçük işlemde çok sayıda belge güncelleme zorunluluğu getirilmemelidir.

Bir kod/deney döngüsünde önerilen asgari adımlar:

1. Çalışılacak ana sürümün `V4-RAPOR.md` gibi tek raporu açılır; amaç, son durum ve bekleyen adım buradan görülür.
2. Kod değişirse yeni alt sürüm klasörü açılır ve kodun kendi açıklama başlığı güncellenir. Eski kod korunur.
3. Gerçek test yapıldıysa o alt sürüme bağlı yeni bir kanıt paketi açılır: ör. `VERI/V4.3.1/`.
4. Log ve ham veri bu pakete kaydedilir. Test notunda tarih, donanım/bağlantı, yük/koşul, kullanılan kod alt sürümü, gerçek çıktı, yorum ve sonuç bulunur.
5. Ana rapora yalnızca kısa gelişim özeti, karar ve kanıt paketi bağlantısı eklenir.
6. Kilometre taşı veya genel çalışma akışı gerçekten değiştiyse ilgili mevcut kayıt güncellenir; her kod revizyonunda ilgisiz belgeler tekrar yazılmaz.

**Kapanış koşulu:** Bir değişiklik/test, kod kimliği ve gerçek kanıtı ilgili yere kaydedilmeden tamamlanmış sayılmaz. Test yapılmadıysa test sonucu uydurulmaz; alt sürüm durumu açıkça geliştirme/bekliyor olarak kalır.

## 8. Kod başlığı ile ana rapor bağlantısı

Kodun kendi açıklama standardı korunur. Kod dosyası kendi başına okunabilir olmalı; ana rapor ise kodun neden ve nasıl geliştiğini açıklamalıdır.

Kod başlığında uzun tarihçe tekrarlanmaz. En az şu kısa bağlantı bilgileri bulunur:

- Proje/modül/görev kimliği
- Ana sürüm kimliği (ör. V4)
- Kod alt sürümü (ör. V4.3)
- Ana rapor yolu
- Amaç, donanım ve gerçek bağlantılar
- Beklenen davranış ve bilinen sınırlar
- Test durumu ve varsa ilgili kanıt paketi kimliği

Bu şekilde kod dosyasını açan kişi teknik uygulamayı; raporu açan kişi gelişim gerekçesini; veri klasörünü açan kişi gerçek test kanıtını bulur.

## 9. Mevcut BERO yapısıyla ilişki ve geçiş notu

Mevcut PREBERO standardında kod revizyonları, loglar ve raporlar her alt sürüm klasöründe ayrı ayrı tutulacak şekilde tarif edilmiştir. Bu taslak ise her ana sürüm için tek rapor ve alt sürüm bazında kanıt paketleri önerir. Dolayısıyla iki yaklaşım arasında gerçek bir yapısal fark vardır.

Bu belge **taslak** olduğu için:

- Mevcut klasörler taşınmaz, silinmez veya yeniden adlandırılmaz.
- `PREBERO/README.md`, görev şablonları, modül tarihçeleri ve mevcut görev kayıtları değiştirilmez.
- Mevcut görevlerin geçmişi yeni modele göre varsayımla yeniden etiketlenmez.
- Önce model onaylanır; ardından küçük ve temsilî bir görev üzerinde pilot uygulanır.
- Pilot sırasında raporun tek dosyada yönetilebilirliği, kanıt paketlerinin bulunabilirliği ve güncelleme yükü sınanır.
- Pilot başarılı olursa mevcut kayıtlar için kontrollü geçiş planı hazırlanır. Başarısız olursa taslak revize edilir.

## 10. Açık kararlar

Aşağıdaki noktalar pilot öncesinde veya pilot sırasında karara bağlanmalıdır:

1. Ana sürüm kimliği görev altında mı kalacak, yoksa görevler arasında ortak bir çalışma kimliği olarak mı kullanılacak?
2. Alt sürüm numarası yalnızca kod değişikliğinde mi artacak, yoksa kod dışı teknik konfigürasyon revizyonları da aynı alt sürüm çizgisinde mi tutulacak?
3. `V4.3.1` biçimi kanıt paketi kimliği olarak yeterince açık mı, yoksa `V4.3-TEST-001` gibi daha belirgin bir ad mı tercih edilmeli?
4. Log, ham veri, fotoğraf ve analiz dosyalarının tümü kanıt paketinde mi bulunmalı; büyük dosyalar için ayrı saklama kuralı gerekli mi?
5. Bir ana sürüm birden fazla kilometre taşına bağlandığında ilişki nerede gösterilmeli?
6. Mevcut `TARIHCE.md` ve `DURUM.md` görevleri bu modelde aynen mi kalacak, yoksa görev/ana sürüm giriş noktalarına mı dönüşecek?

## 11. Taslağın başarı ölçütleri

Pilot ancak aşağıdaki sorulara kolay ve doğru cevap verebiliyorsa başarılı kabul edilmelidir:

- V4 nedir, neden açılmıştır?
- V4'ün son kabul edilmiş alt sürümü hangisidir?
- V4.2 ile V4.3 arasında ne değişmiştir ve neden?
- İlgili kod dosyası nerede?
- Gerçek test logu ve ham veri nerede?
- Test hangi donanım ve koşullarda yapılmıştır?
- Hangi sonuç doğrulanmıştır, hangisi yalnızca gözlem veya varsayımdır?
- Bugün V4'e geri dönüldüğünde sıradaki somut iş nedir?

En önemli kabul ölçütü: Bu sorulara ulaşmak için onlarca rapor veya dağınık tarihçe taramak gerekmemelidir. Bir ana rapor, ilgili kod klasörü ve ilgili kanıt paketi yeterli olmalıdır.

---

**Taslak ilkesi:** Ana sürüm bir çalışma kimliğidir; tek rapor o çalışmanın gelişimini anlatır; alt sürümler kod gelişimini gösterir; alt sürüme bağlı kanıt paketleri gerçek log ve veriyi saklar. Akış ve kilometre taşları kendi işlevlerini korur. Bu model onaylanmadan mevcut BERO dosyalama standardı değiştirilmez.
