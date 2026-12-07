# BERO için 3 Hafif Dokümantasyon ve Deney Takip Yapısı — Araştırma Teklifi

> **Durum: TEKLİF — karar verilmedi, uygulanmadı.**
>
> Bu belge, BERO'nun mevcut yapısını değiştirmez. Üç uygulanabilir modeli karşılaştırır ve pilot için önerilen yönü sunar. Amaç daha fazla belge üretmek değil; doğru kodu, tek ana raporu ve gerçek test kanıtını az adımla bulabilmektir.

## 1. Araştırma sonucu: BERO'nun ihtiyacı ne?

BERO sıradan bir yazılım deposu değil. Aynı depoda:
- ESPHome/YAML ve gömülü yazılım,
- fiziksel donanım ve bağlantı revizyonları,
- sensör/ADC/ölçüm deneyleri,
- gerçek cihaz logları ve ham ölçüm verileri,
- kalibrasyon/karşılaştırma sonuçları,
- kilometre taşları ve ürünleşme kararları

bir arada bulunuyor.

Bu nedenle yalnızca yazılım sürümleme modeli yeterli değil. Deneyin hangi kodla, hangi fiziksel düzenekte ve hangi gerçek veriyle yapıldığı da izlenmeli. Öte yandan her deneye ayrı rapor açmak ve her küçük değişiklikte çok sayıda dosya güncellemek sürdürülebilir değil.

Araştırmada üç farklı yaklaşım ailesi incelendi:
1. Git tabanlı sürüm ve karar kaydı,
2. veri/deney odaklı değiştirilemez ham veri ve kanıt paketleri,
3. her çalışma için tek yaşayan ana rapor ve alt sürüm arşivi.

Bunlar birbirinin aynısı değildir; farklı sorunları çözer.

---

## 2. Model A — Ana sürüm dosyası + tek yaşayan rapor + kanıt paketleri

**Özet:** Her bağımsız teknik konu bir ana sürüm kimliği alır (V4, V8 gibi). Her ana sürümün yalnızca bir ana raporu olur. Alt sürümler kod gelişimini, alt sürüme bağlı test paketleri ise gerçek log/veriyi tutar.

### Örnek yapı

```text
MOD2-GRV003/
└── ANA-SURUMLER/
    ├── V4/
    │   ├── V4-RAPOR.md
    │   ├── KOD/
    │   │   ├── V4.1/
    │   │   ├── V4.2/
    │   │   └── V4.3/
    │   └── KANIT/
    │       ├── V4.2-TEST-001/
    │       ├── V4.3-TEST-001/
    │       └── V4.3-TEST-002/
    └── V8/
        ├── V8-RAPOR.md
        ├── KOD/
        └── KANIT/
```

### Kurallar

- V4 ve V8 kronolojik sıra değildir; bağımsız çalışma kimlikleridir.
- V4 raporu V4.1 → V4.2 → V4.3 gelişimini tek yerde açıklar.
- Raporda her alt sürüm için yalnızca değişiklik, gerekçe, test sonucu, karar ve kanıt bağlantısı bulunur.
- Kod dosyası kendi teknik açıklamasını taşımaya devam eder.
- Kanıt paketinde gerçek log, ham veri, fotoğraf/ölçüm notu ve test koşulları bulunur.
- Rapor ham veriyi kopyalamaz; kanıt paketine bağlanır.
- FINAL, numaranın parçası değil ana sürümün durumudur. Örneğin V4'ün son kabul edilmiş hali V4.3 olabilir.

### Güçlü yanları

- Kullanıcının istediği “bir konu = tek ana rapor” ilkesini doğrudan karşılar.
- V4'e aylar sonra dönüldüğünde tek rapor başlangıç noktası olur.
- Kod, rapor ve gerçek kanıt birbirinden ayrıdır.
- Yeni bir konu için V5/V6 sırasını izlemek gerekmez; V8 gibi başka kimlik açılabilir.
- İlave bir servis veya yazılım gerektirmez; Markdown ve klasörlerden ibarettir.

### Zayıf yanları / dikkat

- Tek rapor çok büyürse gezinmek zorlaşabilir; kısa özet ve bağlantı disiplini gerekir.
- Ana rapor güncellenmezse gelişim görünmez hale gelir. Bu nedenle kapanış iş akışı basit tutulmalıdır.
- `V4.3.1` gibi üç parçalı adlar kod sürümü ile test tekrarını karıştırabilir. Test paketinde `V4.3-TEST-001` biçimi daha açık olabilir.

### BERO uyumu

**Çok yüksek.** Kullanıcının ana sürüm ve tek rapor beklentisini temel alır. BERO'nun fiziksel deney ve gerçek log ihtiyacına kanıt paketi ekler.

---

## 3. Model B — Git sürümü/release + kısa değişiklik günlüğü + ADR karar kayıtları

**Özet:** Kodun kesin sürümü Git commit/tag ile belirlenir. Yayın veya kabul edilmiş sürüm için GitHub Release kullanılabilir. Değişiklik özeti tek CHANGELOG içinde tutulur. Yalnızca önemli teknik kararlar kısa ADR belgelerine yazılır.

### Örnek yapı

```text
MOD2-GRV003/
├── README.md
├── CHANGELOG.md
├── decisions/
│   ├── ADR-001-burden-secimi.md
│   └── ADR-002-ornekleme-yontemi.md
├── firmware/
│   └── esp32d2.yaml
└── evidence/
    └── test-001/
        ├── test-notes.md
        └── log.txt
```

Git tarafında:
- Her anlamlı kod durumu commit ile saklanır.
- Kabul edilen belirli bir kod noktası Git tag ile işaretlenir.
- Gerekliyse GitHub Release notu o sürümün ne sunduğunu açıklar.
- CHANGELOG yalnızca kullanıcı/teknik açıdan anlamlı değişiklikleri listeler.
- ADR, “neden bu teknik karar alındı?” sorusunu kaydeder; her küçük denemeyi rapora dönüştürmez.

### Güçlü yanları

- Git geçmişi kodun gerçek değişimini ve ebeveyn ilişkisini gösterir.
- Tag belirli bir kod durumuna sabit referans verir; GitHub Releases tag üzerinden sürüm notu ve dosya sunabilir.
- ADR'ler teknik kararların gerekçesini kısa ve aranabilir tutar.
- Tekrarlı kod kopyaları azalabilir; commit geçmişi kaynak kodun değişimini gösterir.

### Zayıf yanları / dikkat

- Git geçmişi tek başına fiziksel deney koşullarını, cihaz bağlantısını veya ham ölçümün yorumunu anlatmaz.
- CHANGELOG zamanla kronolojik bir listeye dönüşebilir; bağımsız çalışma kimliği V4/V8 yaklaşımının yerini tek başına tutmaz.
- Çok sık/dağınık commit yapılırsa teknik karar ile kod değişikliği arasındaki bağ yine zor bulunabilir.
- Log/CSV/fotoğraf gibi kanıtlar Git deposunu gereksiz büyütebilir; büyük dosyalar için ayrı depolama veya LFS/DVC gibi ek mekanizma gerekebilir.

### BERO uyumu

**Orta-yüksek.** Kodun geçmişini ve kabul edilmiş sürümünü iyi izler. Ancak tek ana rapor ve deney paketi ihtiyacını tek başına karşılamaz. Model A'ya yardımcı katman olarak daha uygundur.

---

## 4. Model C — Deney odaklı kayıt + değiştirilmeyen ham veri + yeniden üretilebilir sonuç

**Özet:** Her deney bir kimlik alır. Ham veri ilk alındığı haliyle korunur; analiz veya dönüştürülmüş veri ayrı yerde üretilir. Deney kaydı, kullanılan kod sürümünü, parametreleri, donanımı, ham veri kaynağını ve sonucu birbirine bağlar.

### Örnek yapı

```text
V4/
├── V4-RAPOR.md
├── code/
│   ├── V4.1/
│   └── V4.2/
└── experiments/
    ├── EXP-001/
    │   ├── experiment.md
    │   ├── raw/
    │   ├── processed/
    │   └── output/
    └── EXP-002/
        ├── experiment.md
        ├── raw/
        ├── processed/
        └── output/
```

Deney notunda asgari alanlar:
- Deney kimliği ve tarih,
- kullanılan kod sürümü / Git commit,
- kart, sensör ve fiziksel bağlantı,
- yük ve test koşulları,
- ham veri dosyası,
- analiz/işleme yöntemi,
- gerçek çıktı ve yorum,
- sonuç: başarılı / başarısız / sonuçsuz.

### Güçlü yanları

- Ham veri ile işlenmiş veriyi ayırır.
- Ham verinin üzerine yazılmasını engelleyen basit bir disiplin kurar.
- Bir sonuçtan geriye giderek hangi kod ve hangi girdilerle üretildiği izlenebilir.
- Çok sayıda sensör, yük, örnekleme ve kalibrasyon deneyinde bilimsel izlenebilirliği güçlendirir.

### Zayıf yanları / dikkat

- Her deney için ayrı not dosyası oluşturmak kullanıcıya ek iş yükü getirebilir.
- BERO'nun her küçük kod denemesi için tam deney kaydı gerektirmesi aşırı kayıt üretir.
- Ham veri hacmi büyüyebilir. DVC, büyük veri dosyalarını Git'te doğrudan tutmak yerine küçük metadata/pointer dosyalarıyla sürümlemeyi ve ayrı cache/remote depolamayı sağlar; fakat yeni araç ve iş akışı yükü getirir.
- Tek ana rapor ihtiyacını tek başına karşılamaz; deneyler ana rapora bağlanmalıdır.

### BERO uyumu

**Deney yoğun çalışmalar için yüksek; genel depo düzeni olarak tek başına orta.** Özellikle SCT, ZMCT, ADC, osiloskop ve PZEM karşılaştırmalarında yararlıdır. Her denemeyi ayrı rapor haline getirmeden yalnızca ham veri/kanıt paketi olarak uygulanmalıdır.

---

## 5. Karşılaştırma

| Ölçüt | Model A: Ana rapor | Model B: Git + ADR | Model C: Deney/veri |
|---|---|---|---|
| Tek raporla konuyu anlama | Çok iyi | Zayıf-orta | Orta |
| Kod geçmişi | İyi; kod kopyaları/commit ile desteklenmeli | Çok iyi | Kod referansı gerekir |
| Fiziksel test izlenebilirliği | Kanıt paketiyle iyi | Ek yapı gerekir | Çok iyi |
| Ham veriyi koruma | Kural eklenirse iyi | Tek başına zayıf | Çok iyi |
| Güncelleme yükü | Düşük-orta | Orta | Orta-yüksek |
| Ek araç ihtiyacı | Yok | Git/GitHub özellikleri | Basit klasör; büyük veride DVC |
| BERO'ya genel uyum | **En yüksek** | Destekleyici | Deneyler için destekleyici |

---

## 6. Önerim — Model A'nın omurgası, B ve C'nin yalnızca gerekli parçaları

BERO için üç modeli ayrı ayrı ve eksiksiz uygulamayı önermiyorum. Bu, üç ayrı kayıt sistemi kurmak olur ve kullanıcının özellikle kaçınmak istediği takip yükünü artırır.

Önerdiğim birleşim:

1. **Ana kimlik ve tek rapor (Model A):** Her bağımsız teknik çalışma için V4/V8 gibi ana kimlik; her biri için bir ana rapor.
2. **Kod geçmişi (Model B'den):** Kodun eski hali korunur; mümkün olduğunda Git commit/tag ile tam kod noktası sabitlenir. Her küçük değişiklik için Release açılmaz. Yalnızca gerçekten kabul edilen önemli sürümlerde tag/release düşünülür.
3. **Karar kaydı (Model B'den, seçici):** Her küçük değişiklik için ADR yok. Yalnızca ileride neden hatırlanması gereken önemli mimari/ölçüm kararları kısa şekilde ana raporda veya gerekiyorsa tekil ADR'de tutulur.
4. **Deney kanıtı ve ham veri (Model C'den):** Her test için yeni rapor yok. Gerekli olduğunda küçük bir kanıt paketi açılır. Ham veri ilk haliyle korunur; işlenmiş veri ayrı tutulur. Ana rapor kanıt paketini bağlar.
5. **Güncelleme yükünü sınırlama:** Kod değişti ama fiziksel test yapılmadıysa yalnızca kod alt sürümü ve ana rapordaki kısa gelişim satırı güncellenir. Test yapıldıysa kanıt paketi eklenir. Kilometre taşı yalnızca hedef/kabul durumu değiştiğinde güncellenir. Akış yalnızca anlamlı kronolojik olay/karar olduğunda eklenir.

### Önerilen asgari kapatma kartı

Ana rapordaki her alt sürüm satırı şu kadar kısa olabilir:

| Alt sürüm | Değişiklik | Test/kanıt | Sonuç | Durum |
|---|---|---|---|---|
| V4.1 | İlk uygulama | TEST-001 | İlk gözlem | Denendi |
| V4.2 | Örnekleme iyileştirmesi | TEST-002 | Tekrarlı test gerekli | Bekliyor |
| V4.3 | Hata kontrolü | TEST-003 | Kabul kriterleri sağlandı | Kabul |

Kanıt paketi yoksa test sonucu alanına “test edilmedi” yazılır; tahmin başarı gibi kaydedilmez.

---

## 7. Önerilen pilot

Tüm depoyu taşımak yerine tek bir tamamlanmış veya sınırları belli çalışma üzerinde pilot yapılmalı. Pilotun amacı eski dosyaları yeniden adlandırmak değil, modelin iş yükünü sınamaktır.

Pilot şu soruları cevaplamalı:

- Tek ana rapordan çalışmanın amacı, gelişimi ve son durumu 2–3 dakikada anlaşılabiliyor mu?
- V4.2'nin hangi koda karşılık geldiği bulunabiliyor mu?
- Gerçek log ve ham ölçüm verisi tek bağlantıyla açılabiliyor mu?
- Kodun hangi donanım/bağlantı düzeninde denendiği belli mi?
- Test yapılmayan kod ile başarılı test edilmiş kod ayrılıyor mu?
- Bir sonraki oturumda ne yapılacağı rapordan bulunabiliyor mu?
- Her oturum sonunda güncelleme birkaç dakikada tamamlanabiliyor mu?

Bu ölçütlerden biri sağlanmıyorsa yapıyı büyütmek yerine önce zorlayan adım sadeleştirilmelidir.

---

## 8. Kaynaklar ve araştırma notları

Aşağıdaki kaynaklar doğrudan BERO için hazır şablon değildir. Bunlardan yalnızca ilgili ilke ve mekanizmalar alınmıştır.

1. **DVC — Versioning Data and Models:** Kod, veri ve model sürümlerini ilişkilendirme; büyük veriyi Git dışında saklarken Git'te küçük metadata/pointer tutma; tekrar üretilebilirlik.  
   https://doc.dvc.org/example-scenarios/versioning-data-and-models

2. **DVC — User Guide:** Git'in yerini almadan veri ve deney sürümlemesini tamamlayan yaklaşım; metadata, veri cache'i ve deney geçmişi.  
   https://doc.dvc.org/user-guide

3. **Cookiecutter Data Science — Project Structure:** `raw/`, `interim/`, `processed/` ayrımı ve ham verinin değiştirilmeyen kaynak olarak korunması.  
   https://cookiecutter-data-science.drivendata.org/

4. **Cookiecutter Data Science — Opinions:** Ham veriyi değiştirmeme ve sonuçların kod + ham girdilerden yeniden üretilebilir olması ilkesi.  
   https://cookiecutter-data-science.drivendata.org/opinions/

5. **GitHub Docs — About Releases:** Release'lerin Git tag'lerine dayanması ve belirli bir depo noktasını sürüm notlarıyla paketlemesi.  
   https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases

6. **AWS Prescriptive Guidance — ADR Process:** Karar kaydının bağlam, karar ve sonuçları saklaması; kabul edilmiş kararın sonradan sessizce değiştirilmemesi, yeni kararın eskisini geçersiz kılması.  
   https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html

7. **UK Government — Architecture Documentation:** Kısa ADR kullanımı ve karar kayıtlarının teknik dokümantasyonla birlikte GitHub'da tutulması.  
   https://ddt.beta.education.gov.uk/guides/architecture-documentation

8. **Google Cloud — ADR Overview:** Seçeneklerin, gereksinimlerin ve karar gerekçesinin kod tabanına yakın Markdown belgelerinde tutulması.  
   https://docs.cloud.google.com/architecture/architecture-decision-records

---

## 9. Sonuç ve karar durumu

**Araştırma sonrası ilk tercih: Model A omurga + Model B'den Git geçmişi/önemli karar disiplini + Model C'den ham veri/kanıt paketi ilkeleri.**

Bu, üç sistemi birden kurmak anlamına gelmez. BERO'da kullanıcı tarafından yönetilecek ana görünüm tek rapor olmalı; geri kalan klasörler raporun bağlandığı kod ve kanıtı saklamalıdır.

**Henüz karar verilmedi.** Bu teklif, önceki `TASLAK-BERO-ANA-SURUM-TEK-RAPOR-VE-KANIT-PAKETI.md` belgesini silmez veya onun yerine geçmez. İki belge birlikte değerlendirilmek üzere bırakılmıştır. Kullanıcı onayı ve küçük pilot olmadan mevcut görev, tarihçe, kilometre taşı, kod veya deney kayıtları taşınmamalı ve yeniden adlandırılmamalıdır.
