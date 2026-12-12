# MODN-GRVnnn — [Görev adı]

- **Açılış tarihi:** YYYY-AA-GG
- **Son güncelleme:** YYYY-AA-GG
- **Durum:** PLANLANDI
- **Modül:** MODN — [Modül adı]
- **Görev amacı:** [Tek cümleyle ölçülebilir amaç]
- **İlgili donanım:** [ENVANTER kimlikleri ve DONANIM kayıtları]
- **Bağımlılıklar:** [Önceki görevler, modüller, yazılım veya cihazlar]
- **Sorumlu / onay:** [Kullanıcı / birlikte çalışma; gerekiyorsa onay bekleyen karar]

## Durum sözlüğü

- **PLANLANDI:** Görev tanımlandı; uygulama başlamadı.
- **AÇIK:** Çalışma sürüyor; tamamlanmamış adımlar var.
- **BEKLİYOR:** İlerlemek için kullanıcı girdisi, donanım, veri veya başka bir bağımlılık gerekiyor. Bekleme nedeni yazılır.
- **TEST EDİLİYOR:** Belirli bir kod/sürüm veya fiziksel düzen üzerinde test yürütülüyor; test koşulu belirtilir.
- **TAMAMLANDI:** Görevin önceden tanımlanmış kabul ölçütleri karşılandı ve sonuç/kanıt bağlantıları kaydedildi.
- **İPTAL EDİLDİ:** Görev gerekçesiyle durduruldu; alınan karar ve korunacak kayıtlar açıklanır.

Durum değiştiğinde bu dosyanın üst bilgisi ve aşağıdaki ilerleme kaydı güncellenir. Alt çalışma kapatılması ana görevi otomatik olarak TAMAMLANDI yapmaz.

## 1. Amaç ve kapsam

[Bu görev hangi soruyu çözecek? Neleri kapsar, neleri kapsamaz?]

## 2. Donanım ve bağlantılar

| Kaynak | Hedef | Pin/terminal | Sinyal veya besleme | Doğrulama durumu / kanıt |
|---|---|---|---|---|
| [Kart/sensör] | [Kart/sensör] | [Pin] | [Sinyal] | [Bekliyor / gözlendi / doğrulandı + kayıt] |

Fiziksel olarak görülmeyen veya ölçülmeyen bağlantılar doğrulanmış gibi yazılmaz. Bilinmeyen donanım kimliği veya pin bilgisi tahmin edilmez.

## 3. Beklenen davranış ve başarı ölçütleri

- **Beklenen çıktı:** [Ölçülebilir sonuç]
- **Kabul ölçütü:** [Eşik, tolerans, tekrar sayısı veya davranış]
- **Sınırlar:** [Çalışma aralığı ve bilinen kısıtlar]
- **Başarısızlık / durdurma koşulu:** [Güvenlik veya teknik durdurma koşulları]

## 4. İş adımları ve bağımlılıklar

| Sıra | İş adımı | Bağımlılık | Durum | Sonuç / kayıt |
|---|---|---|---|---|
| 1 | [Ön kontrol] | [Varsa] | PLANLANDI | [Bağlantı] |
| 2 | [Uygulama] | [Varsa] | PLANLANDI | [Bağlantı] |
| 3 | [Ölçüm ve log] | [Varsa] | PLANLANDI | [Bağlantı] |
| 4 | [Analiz ve karar] | [Varsa] | PLANLANDI | [Bağlantı] |

## 5. Kod ve sürüm kayıtları

Her kod değişikliği yeni sürüm dosyasıdır. Sürümün YAML/kod dosyası ile kendi LOG ve RAPOR alanı aynı sürüm klasöründe tutulur. Kod değişmeden yalnız test durumu değişirse yeni kod sürümü açılmaz.

| Sürüm | Kaynak dosya | Test durumu | Derleme / yükleme / çalışma kaydı |
|---|---|---|---|
| [V1.0] | [Dosya yolu] | [GELİŞTİRME vb.] | [Kanıt bağlantısı veya henüz yok] |

## 6. Kanıt ve rapor bağlantıları

- **Ham veri:** [Dosya yolu; yoksa "henüz yok"]
- **Gerçek cihaz logu:** [Dosya yolu; yoksa "henüz yok"]
- **Log yorumu:** [Dosya yolu]
- **Deney / analiz raporu:** [Dosya yolu]
- **Fotoğraf / şema:** [Dosya yolu]
- **Dış karşılaştırma kaynağı:** [Ölçü aleti, model, kayıt ve sınırlaması]

Ham veri değiştirilmeden korunur. Log örnekleri gerçek çıktılardan alınır; örnek/simüle çıktıysa açıkça etiketlenir. Bir kaynağa erişilemiyorsa bu durum belirtilir.

## 7. İlerleme günlüğü

| Tarih | Yapılan çalışma | Gözlenen sonuç | Karar / sonraki adım | Kanıt |
|---|---|---|---|---|
| YYYY-AA-GG | [İşlem] | [Gerçek gözlem] | [Karar] | [Dosya yolu] |

Her anlamlı oturum sonunda kısa bir kayıt eklenir. Önceki kayıtlar silinmez; düzeltme gerekiyorsa yeni tarihli düzeltme notu eklenir.

## 8. Açık konular ve riskler

- **Açık konu:** [Sorun veya bilinmeyen]
- **Etkisi:** [Göreve etkisi]
- **Gerekli bilgi / işlem:** [Ne gerekiyor?]
- **Bağımlı karar:** [Varsa]

Açık konu yoksa "Yok" yazılır; boş bırakılmaz.

## 9. Sonuç ve karar

[Gerçek test sonucunu, yorumunu, sınırlamaları ve alınan kararı yaz. Kanıt yoksa sonuç uydurma. Kabul ölçütlerinin her birini karşılandı / karşılanmadı / değerlendirilemedi olarak belirt.]

## 10. Kapanış / sonraki adım

- **Kapanış ölçütleri:** [Görevin tamamlanması için gerekli koşullar]
- **Karşılanan ölçütler:** [Kanıt bağlantıları]
- **Karşılanmayan / ertelenen ölçütler:** [Gerekçe]
- **Devredilecek bilgi:** [Başka görev/modüle aktarılacak kayıt]
- **Bir sonraki somut adım:** [Tek ve uygulanabilir işlem]

