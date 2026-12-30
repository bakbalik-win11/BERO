# BERO / PREBERO — Kontrollü güncel durum

> **Son depo durum kaydı:** 2026-12-28. MOD2-GRV003 kapalıdır. MOD2-GRV005 eski 5A/15A iki-ESP/iki-ADS mimari planı olarak açık kalır. MOD2-GRV006 kapsamında aynı ESP32 + aynı ADS1115 üzerinde 5A/15A/30A/100A sensörlerin sırayla ham RMS karşılaştırması yapıldı; ilk kullanım standardı belirlendi. Ayrıntı: [ham RMS portföy raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV006/RAPOR/2026-12-28-SCT013-AYNI-ESP32-ADS1115-HAM-RMS-PORTFOY-SONUCLARI.md).

## 2026-12-30 — MODÜL 6 açıldı: Sistem platformu, HA geçişi ve BERO Core

- Yeni modül: [MODÜL 6 — Sistem Platformu ve BERO Core](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/README.md). Modül hazırlık aşamasındadır; fiziksel kurulum veya servis testi yapılmış değildir.
- [MOD6-GRV001](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV001/GOREV.md): 2 GB Pi 4 + orijinal ekranlı kasa + UGREEN içindeki 256 GB Surface SSD ile ikinci HA kurulumu. Argon'daki mevcut HA korunacak.
- [MOD6-GRV002](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV002/GOREV.md): Waveshare USB–RS485 adaptörüyle bağımsız Modbus RTU laboratuvar testi. Mevcut P4 tek-master saha mimarisine ikinci master olarak bağlanmayacak.
- [MOD6-GRV003](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV003/GOREV.md): Argon Pi 4 8 GB + Longline SSD'nin BERO Core'a dönüşümü; HA-2 doğrulama kapısına bağlı ve beklemede.
- [MOD6-GRV004](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV004/GOREV.md): ekran ve terminal donanım envanteri; oda/konum/işlev kararı verilmedi.
- [MOD6-GRV005](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV005/GOREV.md): ESP32-S3 SuperMini + INMP441 + MAX98357A aday bileşenleriyle tekli sesli asistan prototipi. Kart varyantı, bellek ve GPIO doğrulaması bekleniyor; henüz YAML veya fiziksel test yok.
- [BERO Core hedef mimarisi](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/MIMARI/BERO-CORE-HEDEF-MIMARISI.md) ve [DONANIM ekran/terminal envanteri](../DONANIM/BERO-EKRAN-VE-TERMINAL-ROL-PLANI.md) oluşturuldu.
- **Donanım teyidi:** Argon SSD HA host çıktısında Longline SSD, seri 30110378100031, 256.060.514.304 byte olarak tanımlandı. USB–RS485 Waveshare adaptörünün yonga/port bilgisi henüz test edilmedi.
- **Sonraki adım:** MOD6-GRV001 kapsamında 2 GB Pi 4'ün HAOS kurulum yöntemi, SD kart ve UGREEN SSD hedef kimliğini kontrol et; Argon diskine dokunma.


- Yeni modül: [MODÜL 6 — Sistem Platformu ve BERO Core](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/README.md). Modül hazırlık aşamasındadır; fiziksel kurulum veya servis testi yapılmış değildir.
- [MOD6-GRV001](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV001/GOREV.md): 2 GB Pi 4 + orijinal ekranlı kasa + UGREEN içindeki 256 GB Surface SSD ile ikinci HA kurulumu. Argon'daki mevcut HA korunacak.
- [MOD6-GRV002](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV002/GOREV.md): Waveshare USB–RS485 adaptörüyle bağımsız Modbus RTU laboratuvar testi. Mevcut P4 tek-master saha mimarisine ikinci master olarak bağlanmayacak.
- [MOD6-GRV003](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV003/GOREV.md): Argon Pi 4 8 GB + Longline SSD'nin BERO Core'a dönüşümü; HA-2 doğrulama kapısına bağlı ve beklemede.
- [MOD6-GRV004](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/GOREVLER/MOD6-GRV004/GOREV.md): ekran/terminal konum, amaç ve mimari rol kaydı.
- [BERO Core hedef mimarisi](MODUL-6-SISTEM-PLATFORMU-VE-BERO-CORE/MIMARI/BERO-CORE-HEDEF-MIMARISI.md) ve [DONANIM ekran/terminal rol planı](../DONANIM/BERO-EKRAN-VE-TERMINAL-ROL-PLANI.md) oluşturuldu.
- **Donanım teyidi:** Argon SSD HA host çıktısında Longline SSD, seri 30110378100031, 256.060.514.304 byte olarak tanımlandı. USB–RS485 Waveshare adaptörünün yonga/port bilgisi henüz test edilmedi.
- **Sonraki adım:** MOD6-GRV001 kapsamında 2 GB Pi 4'ün HAOS kurulum yöntemi, SD kart ve UGREEN SSD hedef kimliğini kontrol et; Argon diskine dokunma.

## Aktif çalışma noktası

- **Depoda kayıtlı aktif modül:** Modül 2 — Masaüstü Geliştirme Laboratuvarı.
- **Aktif deney:** [MOD2-GRV005 — ADS1115 çift kanal ve ESP32 örnekleme etkileşimi](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV005/GOREV.md) — AÇIK (yalnız plan).\n- **Yeni sensör karşılaştırma serisi:** [MOD2-GRV006 — SCT013 sensör portföyü](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV006/GOREV.md) — AÇIK; ilk aynı-zincir ham RMS karşılaştırması ve kullanım kararı kaydedildi.
- **Son kapanan görev:** [MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md) — KAPALI (2026-12-28).
- **Son tamamlanan alt çalışma:** AKIM-KATSAYI-TEST-0.2 bağımsız akım ölçer çalışması; kapanış kaydı 2026-12-05.
- **Korunan referans:** [M2-REF-01 teknik tanımı](MODUL-2-MASAUSTU-GELISTIRME/REFERANS/M2-REF-01-BERO-MASAUSTU-ENERJI-OLCUM/README.md) ve [referans YAML](MODUL-2-MASAUSTU-GELISTIRME/REFERANS/M2-REF-01-BERO-MASAUSTU-ENERJI-OLCUM/esp32d2.yaml).

## Açık işler ve bilinen sonraki adımlar

- **MOD2-GRV005:** Önce iki ADS1115 modülünün I2C adreslerini, ESP32 kartlarını ve gerçek kablo bağlantılarını doğrula; 15A katsayısı/ham verisini depoya al; sonra ayrı deney YAML'larını hazırla. İlk fiziksel test güvenli düşük yükte yapılacak. [Deney planı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV005/RAPOR/2026-12-28-ADS1115-CIFT-KANAL-ESP32-KARSILASTIRMA-DENEY-PLANI.md).\n- **MOD2-GRV006:** İlk karşılaştırma tamamlandı: aynı ESP32 + aynı ADS1115 zincirinde sensörler sırayla test edildi. Kullanım kararı: ana pano 100A/1V, fırın/yüksek güçlü hatlar 30A/1V, standart ev hatları 15A/1V, özel masaüstü ölçümleri mevcut 3 adet 5A/1V. Sonraki aşama tüm aralıkta doğruluk/lineerlik ve güvenlik doğrulamalarıdır. [Rapor](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV006/RAPOR/2026-12-28-SCT013-AYNI-ESP32-ADS1115-HAM-RMS-PORTFOY-SONUCLARI.md).
- MOD2-GRV003 altındaki 120 Ω / 15 A hedefli çalışma, 2026-12-28 görev kapanışıyla tarihsel kayda alınmıştır; yeni açık iş değildir.


1. MOD2-GRV003 kapanış raporunu ve görev kaydını referans al; kapalı görevi yeniden açma kararı verilmedikçe yeni test planlama.
2. ZMCT103C kartındaki entegre/parça işlevi ve ölçüm padlerinin belirlenmesi.
3. ZMCT103C için entegre/pad işlevini ve ADC giriş koşullarını doğrulayıp ham ESP32 ADC örneklemesi yapmak.
4. ZMCT116A ve ZMCT206-1500 akım trafolarını üretici pinout'u ve ADS1115 giriş uyumluluğu doğrulandıktan sonra mevcut BERO kodu + ADS1115 ile ayrı ayrı ham sinyal testine almak.
5. Bu deneylerin gerçek YAML/kod, log, ham veri ve rapor bağlantılarını ilgili görev klasörüne eklemek.

## MOD2-GRV003 — tarihsel SCT sensör geliştirme kaydı (görev 2026-12-28 tarihinde kapatıldı)

- Başlangıç sensörü: SCT013 100 A / 1 V. Kullanıcı, hazır 5 A ve 15 A / 1 V ürünleri Türkiye'de bulamadığı için bu aralıkları mevcut sensörleri modifiye ederek üreteceklerini bildirdi.
- Kullanıcının belirttiği yöntem: çekirdek ve sarım sayısı korunacak; kart üzerindeki iki mevcut SMD direnç birlikte sökülerek yerine tek direnç takılacak.
- Fotoğrafta mevcut dirençler 2200 = 220 Ω ve 22R0 = 22 Ω olarak okundu.
- SCT-05/06 üretim adayı: 390 Ω, 1206, ¼ W; hedef 5–6 A / 1 V.
- SCT-15 üretim adayı: 120 Ω, 1206, ¼ W; hedef 15 A / 1 V.
- 2026-12-15 güncellemesi: Kullanıcı, bir SCT013 100 A / 1 V kartında 220 Ω ve 22 Ω dirençleri sökerek tek 390 Ω direnç taktığını bildirdi. Bu, kullanıcı bildirimiyle fiziksel modifikasyonun yapıldığı anlamına gelir; 5–6 A / 1 V çıkış hedefi henüz ölçümle doğrulanmadı. Paylaşılan fotoğraf eski iki direnci hâlâ kart üzerinde gösterdiğinden işlem sonrası fotoğraf kanıtı değildir.
- Ayrıntılı iş sırası, güvenlik kontrolleri ve kabul ölçütleri: [MOD2-GRV003 görev kaydı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md#2a-açık-üretim-işi--sct013-100-a-1-v-sensörlerin-direnç-değişimiyle-uyarlanması).

## MOD2-GRV003 — tarihsel ek sensör deneyi kaydı (görev 2026-12-28 tarihinde kapatıldı)

- Kullanıcı, aynı sensör geliştirme çalışması kapsamında ZMCT116A ve ZMCT206-1500 akım trafolarını da deneyeceğini bildirdi.
- Kullanıcının belirttiği test platformu mevcut BERO akım ölçüm kodu ve mevcut ADS1115 donanımıdır.
- Paylaşılan ürün listesi ekran görüntüsünde her model için 2 adet miktarı görünür; teslim alma veya fiziksel test tamamlanması anlamına gelmez.
- Üretici pinout'u, sekonder/burden yapısı ve ADS1115 analog giriş uyumluluğu doğrulanmadan bağlantı yapılmayacak.
- Deney planı açık; bu iki model için henüz bağlantı, ham ADC ölçümü, kod çalıştırma veya fiziksel test sonucu yok.
- Ayrıntılı kontrol listesi: [MOD2-GRV003 görev kaydı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md#2b-açık-karşılaştırmalı-sensör-deneyi--zmct116a-ve-zmct206-1500).

## Takip senkronizasyonu ve açık görevler\n\n- MOD2-GRV002: PF/ZMPT101B ve bağımsız PF geliştirme kolu AÇIK; ZMPT101B güvenli ön kontrolü ve sonraki deney basamakları bekliyor.\n- MOD2-GRV004: ESP32-S3 RS485/WLED araştırması AÇIK; kartların tedarik/teslim ve fiziksel test durumu doğrulanmalı.\n- GitHub Issue #19, MOD2-GRV003 altında açık kalmış ve 5A/15A karşılaştırmasını takip ediyor. MOD2-GRV003 kapalı olduğundan issue kapsamı MOD2-GRV005'e taşınarak senkronize edilmelidir; bu işlem henüz yapılmadı.\n\n## 2026-12-28 — MOD2-GRV006 ilk ham RMS karşılaştırması ve sensör kullanım kararı

- Aynı ESP32D2 + aynı ADS1115 + aynı BERO ham RMS zinciri kullanılarak 5A/1V, 15A/1V, 30A/1V ve 100A/1V sensörler sırayla karşılaştırıldı. Amper katsayısı kullanılmadı; PZEM referansı ve ham RMS gerilimi esas alındı.
- 10 W / yaklaşık 0,045 A seviyesinde 5A: 8,127 mV; 15A: 2,476 mV; 30A: 1,573 mV; 100A: yaklaşık 0,580 mV. 100A sensör ayrıca yaklaşık 0,120 A ve 0,4725 A noktalarında sırasıyla 1,160 mV ve 4,519 mV ortalama verdi; 10 W tekrarı iki ayrı CSV'de benzer medyan üretti.
- Kullanıcı tarafından fiziksel incelenen burden düzenleri: 30A tek 82 Ω; 100A 22 Ω // 2200 Ω = 21,78 Ω. 5A/390 Ω ve 15A/120 Ω değerleri önceki matematiksel tahmin olarak işaretlendi; fiziksel doğrulama sayılmadı.
- **Kullanım kararı:** Ana pano 100A/1V; fırın ve yüksek güçlü özel hatlar 30A/1V; standart ev hatları 15A/1V; eldeki 3 adet 5A/1V özel masaüstü/hassas deneyler için korunacak.
- Bu, ham RMS karşılaştırması ve ilk kullanım standardıdır; tam kalibrasyon, faz/harmonik, tüm aralık lineerliği ve güvenlik doğrulamalarının tamamlandığı anlamına gelmez. YAML/firmware değiştirilmedi.
- **Rapor:** [SCT013 aynı ESP32 + ADS1115 ham RMS portföy raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV006/RAPOR/2026-12-28-SCT013-AYNI-ESP32-ADS1115-HAM-RMS-PORTFOY-SONUCLARI.md).

## Son tamamlanan çalışma

- **MOD2-GRV003:** 2026-12-28 tarihinde kullanıcı kararıyla kapatıldı. SCT013 5A/1V ve 15A/1V UT61E+ RMS karşılaştırması, ADS1115 diferansiyel aralık değerlendirmesi ve yaklaşık 10 W düşük yük okuma gözlemi deneyin karar üretme amacını karşıladı. Ham ADC clipping ve A0/A1 ortak-mod/pin güvenliği ölçümleri yapılmadı; kapanış şartı değildi. Ayrıntı: [kapanış raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-28-SCT013-5A-15A-UT61E-ADS1115-ARALIK-VE-TECRUBE-RAPORU.md).

## Son tamamlanan alt çalışma

- **AKIM-KATSAYI-TEST-0.2:** K=27.0829 A/V bağımsız akım ölçer alt çalışması kapatılmıştır.
- **Tarihsel not:** Bu eski alt bölüm, 2026-12-28 tarihli görev kapanışı öncesindeki durumu yansıtır; güncel görev durumu yukarıdaki MOD2-GRV003 kapanış kaydıdır.
- **Ayrıntılı kayıt:** [Kapanış raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).

## Korunan referans ve kararlar

- M2-REF-01, Modül 2 masaüstü deneyleri için dondurulmuş referans olarak korunur.
- M2-REF-01 içindeki 0.4 boşta PF/polarite revizyonu tarihsel aday olarak kalır; yeni kanıt olmadan referans sürüme taşınmaz.
- MOD2-GRV003 kapsamında V1.6 K(x) ve mevcut çalışan yazılım korunur; 5 A/15 A deneyleri öncesinde görevdeki kapsam ve kararlar yeniden okunur.
- PF/faz/aktif güç algoritması için tamamlanma kararı kayıtlı değildir.

## Oturum açılış kontrolü

1. Bu güncel özetin tarihini ve aktif görevini kontrol et.
2. İlgili modülün `TARIHCE.md` dosyasını oku.
3. Aktif görevin `GOREV.md`, son YAML/kod sürümü ve ilgili LOG/RAPOR dosyalarını incele.
4. Depodaki son kayıt ile kullanıcının bildirdiği fiziksel güncel durumu karşılaştır. Fark varsa dosya değiştirmeden önce netleştir.

## Oturum kapanış kontrolü

- [ ] Yapılan değişiklikler ve yeni dosyalar doğru görev/sürüm klasörüne kaydedildi.
- [ ] Gerçek log, ham veri ve rapor bağlantıları eklendi; mevcut olmayan kanıt üretilmedi.
- [ ] Görev durumu ve sonraki somut adım güncellendi.
- [ ] İlgili modül tarihçesine öğrenilenler ve kararlar eklendi.
- [ ] Bu dosyanın güncel özeti ve son kayıt tarihi yenilendi.
- [ ] GitHub commit sonucu ve değişen dosyalar kullanıcıya bildirildi.

---

## 2026-12-06 — Modül 2 masaüstü referansı donduruldu: M2-REF-01

- **Adı:** BERO Masaüstü Enerji Ölçüm Modülü.
- **Karar:** Mevcut elektriksel ölçüm altyapısı Modül 2 masaüstü deneylerinde kullanılacak referans olarak donduruldu. Rutin yeni deneylerde akım/gerilim/güç/PF hesapları değiştirilmeden başlangıç platformu olarak kullanılacak.
- **Kullanım alanı:** Yeni sensör, ADC, ses/titreşim algılama ve cihaz davranışı deneylerinde elektriksel referans ölçüm platformu.
- **Ürün modülleri:** Modül 3 çamaşır makinesi; Modül 4 bulaşık makinesi. Bu ürünlerin ses/titreşim geliştirmeleri Modül 2'de ayrı deney kollarında yürütülecek.
- **Referans kaydı:** [M2-REF-01 teknik tanımı](MODUL-2-MASAUSTU-GELISTIRME/REFERANS/M2-REF-01-BERO-MASAUSTU-ENERJI-OLCUM/README.md), [referans YAML](MODUL-2-MASAUSTU-GELISTIRME/REFERANS/M2-REF-01-BERO-MASAUSTU-ENERJI-OLCUM/esp32d2.yaml).
- **Sürüm sınırı:** M2-REF-01 klasörüne derlenmiş olduğu kullanıcı tarafından teyit edilen 0.3 FINAL açıklama revizyonu kopyalandı. 0.4 boşta PF/polarite revizyonu tarihsel aday olarak korunuyor; derleme/runtime doğrulanmış gibi işaretlenmedi.

---

## MOD2-GRV003 — AKIM-KATSAYI-TEST-0.2 bağımsız akım ölçer KAPANDI (2026-12-05)

- **Nihai karar:** SCT ham RMS × sabit `K=27.0829 A/V` formülüyle çalışan bağımsız akım ölçer kodu bulundu, derlendi, ESP32D2 üzerinde çalıştırıldı ve kullanıcı tarafından sağlanan 500 eşleşmiş PZEM kaydı ile farklı yük ekran görüntülerinde doğrulandı.
- **Özet kapsam:** 2/3 LED, LED+vantilatör, vantilatör kademeleri ve ısı tabancası yükleri; PZEM akım bantlarına göre toplam 500 kayıt. Akım bantlarının bağıl hataları: -1,88%, +0,94%, -0,96%, +2,25%, -4,78%, +0,95%, -2,75%.
- **PF:** Kullanıcının verdiği 21:54–22:14 zaman çizelgesi ve akım bandına göre PF ortalama/aralıkları kapanış raporuna eklendi. PF bu akım kodunun çıktısı değildir; PZEM referans bağlamıdır.
- **Karar:** `K=27.0829 A/V` korunacak; katsayı arayışı durduruldu. Akım ölçer alt çalışması tamamlandı. PF/faz/güç algoritması tamamlandı olarak işaretlenmedi.
- **Tarihsel not:** Bu bölüm 2026-12-05 tarihli durum kaydıdır; MOD2-GRV003 daha sonra 2026-12-28 tarihinde kapatılmıştır.
- **Ayrıntılı rapor:** [AKIM-KATSAYI-TEST-0.2 kapanış raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).

## MOD2-GRV003 — AKIM-KATSAYI-TEST-0.2 ilk runtime sonucu (2026-12-05)

- ESP32D2 `192.168.0.82` API üzerinden çevrimiçi; ESPHome 2026.11.2 / ESP32 rev3.1 firmware çalışıyor.
- 9 görünen ölçüm penceresinde N=97–108, süre=0.200–0.202 s, efektif hız=481.1–535.8 sample/s. I2C hatası=0 ve dönüşüm timeout=0.
- Ancak SCT ham RMS ve katsayılı Irms `nan`, ölçüm geçerliliği=0. Geçerli akım ölçümü henüz yok; ampul/PZEM testi başlamadı.
- Kaynak YAML'daki geçerlilik koşullarına göre clipping en güçlü şüphedir; min/max örnek tanısı olmadığı için kesinleşmemiştir. 860 SPS ADC ayarına karşı yaklaşık 500 sample/s yazılım/I2C okuma hızı tek başına hata değildir.
- **Sonraki adım:** A0-A1 örnek min/max tanısını ekleyip gerçek giriş seviyesini doğrula. Bu kanıt gelmeden bağlantı, PGA, katsayı veya kalibrasyon değiştirme.
- Ayrıntı ve gerçek log özeti: [AKIM-KATSAYI-TEST-0.2 runtime raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).


## MOD2-GRV003 — Bağımsız akım katsayısı testi 0.2 (2026-12-05)

- Önceki `AKKOR-AMPUL-KALIBRASYON-0.1/esp32d2.yaml` ve ön analiz raporu korunuyor; üzerine yazılmadı.
- Yeni, PF/faz/güç hesabı içermeyen bağımsız YAML oluşturuldu: `AKIM-KATSAYI-TEST-0.2/esp32d2.yaml`.
- Yeni kod yalnız ADS1115 A0-A1 SCT ham RMS ölçümü yapar ve `Irms = SCT_HAM_RMS × 27.0829` hesaplar. 200 ms pencere, yaklaşık 1 s yayın aralığı; örnek sayısı/SPS ve I2C/timeout tanıları bulunur.
- **Durum:** Kaynak depoya kaydedildi. Derleme, cihaza yükleme ve fiziksel ampul doğrulaması bekleniyor. Gerçek runtime logu henüz yok.
- **Sıradaki adım:** ESPHome 2026.11.1 ile derle; başarılı olursa önce akkor ampul basamaklarında PZEM ile karşılaştır. Ampul serisi doğrulandıktan sonra katsayıyı değiştirmeden LED serisine geç ve iki yük grubunu aynı grafikte göster.
- Ayrıntı: [Bağımsız akım katsayısı testi 0.2 hazırlık raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-KOD-HAZIRLIK.md).

## MOD2-GRV003 — FNIRSI SCT / gerilim trafosu dalga ve yük gözlemleri (2026-12-05)

- FNIRSI 2D15P ile SCT çıkışı ve izole gerilim trafosu sinyali iki kanalda birlikte gözlendi. Bu aşamada ADS1115/ESP32 ölçümü, PF hesabı, formül veya kalibrasyon yapılmadı; yalnızca kablo üzerindeki ham dalga şekilleri incelendi.
- Kullanıcı kettle yükünün yaklaşık 0,682 A olduğunu ve kettle içinde elektronik devre bulunduğunu bildirdi. Aynı temel düzeneğe daha sonra bir ampul eklenerek yük artırıldı.
- Kullanıcı, yük artırıldıktan sonraki görüntüde SCT dalgasının gerilim referansına daha çok yaklaştığı yönündeki son yorumu teyit etti. Bu, görsel ön gözlemdir; tekrarlı ölçümle doğrulanmış bir sensör karakteristiği değildir.
- Probun bir yakalamada çıktığı/temas sorunu yaşandığı, daha sonra SCT probunun çevrilip yeniden konumlandırıldığı belirtildi. Bu nedenle farklı görüntülerdeki genlik ve dalga biçimleri doğrudan kıyaslanırken prob koşulu dikkate alınmalıdır.
- Bazı ekranlarda frekans yaklaşık 50 Hz görünürken bazı otomatik ölçümlerde kararsız/uyumsuz değerler görüldü. İmleç farkları farklı yakalamalara ait olduğundan faz açısı/PF sonucu olarak kullanılmadı.
- **Karar:** Kod, ADS1115 yapılandırması, V1.6 K(x), PF hesabı ve kalibrasyon katsayıları değiştirilmedi. Bir sonraki tekrarda CH1/CH2 sinyal eşlemesi, prob x1/x10 ayarı, kanal ölçekleri ve yük durumu açıkça kaydedilecek.
- Ayrıntılı kayıt: [FNIRSI SCT / trafo dalga ve yük gözlemleri](GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-FNIRSI-SCT-TRAFO-FAZ-VE-YUK-GOZLEMLERI.md).

## MOD2-GRV002 — Osiloskop / ESP32 sabit yük karşılaştırması (2026-12-02)

- Kullanıcı, FNIRSI osiloskop ile ESP32 + ADS1115 ölçümlerinin aynı sabit ve kararlı yükte karşılaştırılmasını istedi; deney planı ayrı kayıt olarak açıldı.
- UT61E+ uygun düşük gerilim noktasında yardımcı bağımsız ölçüm referansı olarak kullanılabilir.
- İlk deney güvenli, doğrulanmış düşük gerilim/izole sekonder tarafında yapılır. FNIRSI ground bağlantısı ve izolasyon doğrulanmadan şebeke tarafında ölçüm yapılmaz.
- Aynı fiziksel büyüklük ve ölçüm noktası kıyaslanır; Vpp ile Vrms doğrudan karşılaştırılmaz. Ham ESP32 örnekleri, N, pencere, dt/SPS, PGA/MUX, clipping ve hata sayaçları saklanır.
- **Durum:** Yalnız plan kaydedildi; fiziksel deney, derleme veya ölçüm sonucu yok.
- Ayrıntı: [FNIRSI osiloskop + ESP32/ADS1115 sabit yük ölçüm karşılaştırması](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/OSILOSKOP-ESP32-SABIT-YUK-OLCUM-KARSILASTIRMASI-2026-12-02.md).

## MOD2-GRV003 — Deney 2: ZMCT103C ham sensör çıkışı (2026-12-05)

- ZMCT103C entegreli sensör kartının beslemesiz durumda tarif edilen çıkışından UNI-T UT61E+ AC mV ve FNIRSI 2D15P ile ham sinyal gözlemleri raporlandı.
- DMM orta aralık noktaları yaklaşık 97,88–98,35 mV/A; osiloskopta dört noktanın ortalama oranı yaklaşık 98,59 mV/A. 7,80 W ve 10,60 W LED noktaları yaklaşık 94,3 mV/A; düşük akım tekrarı gerekli.
- **Durum:** Ham sensör karakterizasyonu kaydedildi. ESP32/ADS1115 ham ADC okuması, YAML, firmware ve kalibrasyon henüz yapılmadı.
- **Sıradaki adım:** Entegrenin parça numarası/devre işlevi ile ölçüm padlerini doğrula; ADC giriş koşullarını kontrol et; ardından ham ESP32 ADC örneklemesi yap.
- Ayrıntı: [Deney 2 — ZMCT103C ham sensör çıkışı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-ZMCT103C-HAM-SENSOR-OKUMA-DENEY-2.md).

# PREBERO — Güncel durum ve devam noktası

## MOD2-GRV002 — LUT10 geçici akım adayı / 2026-12-03 test planı

- 2026-12-02 22:51 Türkiye saati itibarıyla kullanıcı, History 97/98 sonrası geçici 10 düğümlü LUT adayını ana ölçüme dokunmadan ayrı tanı sensöründe sınama planını onayladı.
- Girdi K(x) öncesi aynı 200 ms pencereden gelen `v_sct_rms`; hesap V1.6 K(x) akımından sonra düzeltme oranı üzerinde doğrusal interpolasyonla yürür. Düğüm aralığı dışında uç oranı tutulur; akım sabitlenmez.
- 30 mA altı LUT çıktısı 0 A; `out_of_range` açık. 30–70 mA ilk düğüm oranıyla hesaplanır ve aralık dışı işaretlenir. Bayrak ayrı HA tanı entity'si olarak yayımlanmalıdır.
- Ana `BERO Irms`, aktif güç ve PF; V1.6 K(x) ve mevcut filtreler korunur. `0.9144` yalnız karşılaştırma koludur; hiçbir yeni katsayı ana sensöre aktarılmaz.
- Test sırası: derleme/entity kontrolü → 100 W akkor → LED düşük akım/PF → mümkünse 1.5 A ve 2.5–3 A → yüksek akım basamakları. Yük değişiminden sonraki ilk 15 saniye kararlı istatistikten çıkarılır.
- Her basamakta BERO K(x), 0.9144 kolu, LUT10 ve PZEM medyanları; hata yüzdesi, saçılım, PZEM güncelleme sayısı, aralık dışı durumu, I²C/ADS timeout sayaçları raporlanır.
- **Durum:** Yalnız test planı kaydedildi. YAML, derleme, yükleme ve fiziksel deney henüz yapılmadı.
- Ayrıntı: [LUT10 ayrı tanı sensörü ve test planı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/LUT10-ADAYI-AYRI-TANI-SENSORU-VE-TEST-PLANI-2026-12-02.md).


## MOD2-GRV002 — Adımlı kod deney serisi güncel durum (2026-12-02)

STEP-01 history (83) tamamlandı: 160 BERO penceresinde 50 Hz-fit medyanı 24,73 W / PF 0,209; komşu örnek medyanı 20,51 W / PF 0,173. Aynı zamandaki tek PZEM örneği 110,6 W / 0,474 A / PF 1,00; PZEM gerilimi ve frekansı unavailable. İki hesap da güç/PF doğrulamasını geçmedi. Katsayı, K(x), gerilim ölçeği veya PF trim değiştirilmedi.

- [Adımlı kod serisi](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/KOD-DENEY-SERISI/README.md)
- [STEP-01 sonucu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/KOD-DENEY-SERISI/STEP-01-AYNI-PENCERE-Iki-HESAP.md)
- **Sıradaki iş:** STEP-02 — sabit yükte PZEM V/I/P/PF kayıtlarının birkaç dakika HA history içinde tekrar ettiğini doğrula. Sonra STEP-03 — ADS1115 V-I dönüşüm zamanlarını tanıla.


## MOD2-GRV002 son uzun deney — 2026-12-02 history (82), sabit 100 W ampul

- Kullanıcı, 0.2/0.3 geçişi boyunca yükün sabit 100 W ampul olduğunu doğruladı. CSV 05:50:00–05:59:16.483; ilk fit sensörü 05:53:03.649.
- Medyanlar: BERO Vrms 234.0089→233.8685 V; PZEM 233.8500→233.7000 V. BERO Irms 0.512136→0.511373 A; PZEM 0.4740→0.4735 A. BERO P 18.7819→21.3024 W; PZEM P 110.8000→110.7000 W. BERO S 119.8254→119.6338 VA; PF 0.157145→0.178060.
- Sabit yük ve PZEM güç/gerilim kararlılığı destekleniyor. BERO P %13.42 yükseldi ama PZEM'in yalnız %19.24'üne ulaştı; yaklaşık 89.4 W düşük. Akımdaki +%8 sapma bu açığı açıklamaz.
- Vraw/Vfit medyanları 0.1646473/0.1646498 V; fit farkı %0.0015. 50 Hz fit gerilim genliğini anlamlı düzeltmiyor.
- Son örnekleme hızı 267.1 çift/s medyan; ~5.34 çift/50 Hz çevrimi, ~133.5 Hz Nyquist. Conversion completion timestamp gerçek aperture merkezi değildir; MUX kanalları eşzamanlı değildir.
- PZEM akım state satırları 5/4, PF state satırı tek kayıttır; `last_changed` satır sayısı gerçek poll sayısı değildir. PZEM PF trendi uzun dönem kanıtlanmış sayılmaz.
- **Karar:** 0.3 aktif güç/PF geçerli değil. `K_RN=1420.4`, MOD2-GRV001 V1.6 K(x) ve PF trimsiz yaklaşım değişmez. Faz/zamanlama ve SCT analog faz davranışı araştırılacak; ZMPT101B ana planı açık kalır.
- **Ham veri ve yorum:** [history82 CSV](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/LOG/RN-SCT-VI-PF-0.3/2026-12-02-HISTORY-82-100W-SABIT-YUK.csv), [birleştirilmiş analiz](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/RAPOR/RN-SCT-VI-PF-0.3/2026-12-02-HISTORY-82-SABIT-100W-ONCESI-SONRASI-ANALIZI.md).


## MOD2-GRV002 en son deney — 2026-12-02 RN-SCT-VI-PF-0.3

- RN130024 + SCT013 deney kolunun sabit 50 Hz sinüs-fit sürümü ESPHome 2026.11.1 ile derlenmiş; firmware build 05:51:26 +0300. ESP32D2 API runtime ilk ölçümü 05:53:04.465; 33 pencere kaydedildi.
- Ortalama sonuç: Vrms 234.012 V, Irms 0.5108 A, P 21.08 W, S 119.55 VA, PF 0.1763; eşleşmiş V-I hızı 266.87 çift/s.
- Vraw 0.1647465 V ve Vfit 0.1647560 V; fark %0.0058. Ortalama FIT_ERR 0.002774 V; maksimum 0.009697 V. Fit kodu çalıştı fakat ham RMS'e göre anlamlı genlik artışı yok.
- I2C_ERR ve TIMEOUT tüm 33 pencerede 0; VALID/I_VALID/PF_VALID=1 tüm pencerelerde. Bu bayraklar PF doğruluğunu kanıtlamaz.
- Aktif güç/PF doğrulanmadı. Logda eşzamanlı PZEM verisi yok; 0.2 ile kontrollü aynı-yük A/B kanıtı yok.
- 50 Hz sabit fit harmonikleri içermez; 267 çift/s akım örnekleme hızı yaklaşık 133 Hz Nyquist verir. `sample_time_us` dönüşüm register okuması sonudur, gerçek ADC aperture merkezi değildir.
- **Karar:** `K_RN=1420.4`, MOD2-GRV001 V1.6 akım modeli ve PF düzeltmesiz yaklaşım korunur. ZMPT101B ana PF planı açık; RN deneyi ayrı kol.
- Kayıtlar: [0.3 YAML](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/KOD/RN-SCT-VI-PF-0.3/esp32d2.yaml), [0.3 ön log](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/LOG/RN-SCT-VI-PF-0.3/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.3-ON-RUNTIME.txt), [0.3 rapor](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/RAPOR/RN-SCT-VI-PF-0.3/2026-12-02-RN-SCT-VI-PF-0.3-SINUS-FIT-ON-RUNTIME-ANALIZI.md).


## MOD2-GRV002 önceki deney — 2026-12-02 RN-SCT-VI-PF-0.2

- RN130024 + SCT013 ayrı deney kolunun Codex `RN-SCT-VI-PF-0.2` YAML kaynağı ve 2026-12-02 ESP32D2 runtime logu depoya işlendi.
- 38 runtime penceresinde ortalama Vrms 233.684 V, Irms 0.5105 A, P 18.108 W, S 119.295 VA, PF 0.1519. I2C hata ve dönüşüm timeout'u 0.
- history (80) için kullanıcı tarafından verilen öncesi/sonrası özetinde Vrms 185.95→233.53 V, PZEM 233.57→233.43 V; ham RN RMS 0.13092→0.16441 V. Gerilim RMS düzeltmesi başarılı.
- Akım 0.512 A'da değişmedi. BERO aktif güç 18.60 W ve PF 0.155; PZEM yaklaşık 110.5 W / PF 1.00. Güç/PF geçerli değil/doğrulanmadı.
- Eşleşmiş V-I hızı yaklaşık 262 çift/s; yaklaşık 5.2 çift/50 Hz çevrimi. Gerçek ADC aperture zamanı ve V-I faz eşlemesi henüz doğrulanmadı.
- **Karar:** `K_RN=1420.4` ve MOD2-GRV001 V1.6 K(x) değiştirilmez. ZMPT101B ana planı açık kalır; RN deneyi ayrı kol olarak sürer.
- Kayıtlar: [kod](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/KOD/RN-SCT-VI-PF-0.2/esp32d2.yaml), [log](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/LOG/RN-SCT-VI-PF-0.2/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.2-RUNTIME.txt), [rapor](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/RAPOR/RN-SCT-VI-PF-0.2/2026-12-02-RN-SCT-VI-PF-0.2-RUNTIME-ANALIZI.md).
- history (80).csv ham dosyası bu oturumda bulunmadığından kullanıcı tarafından paylaşılan özet kaydedildi; CSV bağımsız hesaplaması bekliyor.


## MOD5 son doğrulama — 2026-12-02 DS-0.3B ilk başarılı runtime

- DS-0.3B RN-only kaynak kodu ESPHome 2026.11.1 ile derlenmiş/yüklenmiş ve ESP32D2 üzerinde `esp32d2` kimliğiyle çalışmıştır. Firmware build zamanı logda 05:15:45 +0300; API bağlantısı/handshake 05:16:30 civarıdır.
- 58 ölçüm penceresinin tamamı `VALID=1`, I2C hatası 0'dır. N=68–73 (ortalama 71.07), efektif conversion-register okuma hızı 340.0–361.7 read/s (ortalama 354.58), pencere süresi 200–202 ms.
- Bu, ilk kısa runtime doğrulamasıdır; yaklaşık 11.7 saniyelik kayıt 120 pencere/24 saniye hedefini karşılamaz. Şebeke gerilimi kalibrasyonu, uzun süreli kararlılık ve PZEM karşılaştırması doğrulanmış değildir.
- DS-0.3B sürümünde `START_DT` alanı bulunmaz; pencere içi süre gözlenmiştir, ancak ardışık pencere başlangıç aralığı ayrı telemetry alanıyla doğrulanmamıştır.
- Kod, ham log ve yorumlu rapor: [DS-0.3B runtime raporu](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/RAPOR/DS-0.3B/2026-12-02-DS-0.3B-RN-ONLY-RUNTIME-RAPORU.md).
- **Sonraki adım:** aynı yük koşulunda en az 120 pencere kaydı al; koşulu (yüksüz/sabit yük) açıkça etiketle ve PZEM yayınlarını zaman damgasıyla karşılaştırma için sakla. DS-0.3A ayrı sürüm olarak korunur.

> Bu dosya PREBERO için tek güncel çalışma noktasıdır. Oturuma yeniden başlarken önce burayı oku; ayrıntılı deney verilerini ilgili görev veya donanım kaydından aç. Bu dosyada yalnızca son karar, mevcut aşama, kısa geçmiş ve bir sonraki somut adım tutulur.

## MOD5 güncel sonuç — 2026-12-02 DS-0.2 / DS-0.3B karşılaştırması

- `history (78).csv` saniyelik BERO ortalamalarıyla incelendi. BERO 1 s özet std sapması **2.097 V → 0.662 V** (yaklaşık %68.4 azalma); ortalama **234.686 V → 234.271 V**.
- PZEM ortalaması **234.613 V → 234.217 V**. İki dönemde de BERO/PZEM ortalamaları yakındır; PZEM mutlak ground truth değildir.
- Efektif register okuma hızı medyanı **238.05 → 354.57 read/s**; pencere başına örnek sayısı medyanı **48 → 71**.
- DS-0.3B döneminde son 5 pencere medyanı std sapması 0.702 V, son 25 pencere medyanı std sapması 0.328 V. Ham 200 ms değer, 5/25 medyanlar ve PZEM aynı zaman ekseninde ayrı izlenecek.
- Tek pencere okuma aralığı maksimumu **47 ms** görüldü; her register okumasının yeni ADC dönüşümü olduğu varsayılmayacak. PZEM state update medyan aralığı yaklaşık 5.0 s; iç ortalama penceresi bu veriden çıkarılamaz.
- Ayrıntı: [history (78) DS-0.2/DS-0.3B karşılaştırma raporu](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/RAPOR/DS-0.3B/2026-12-02-HISTORY-78-1S-ONCESI-SONRASI-ANALIZI.md).

## MOD5 güncel karar — 2026-12-02 R1=33 kΩ denemesi sonrası

- R1=33 kΩ ile FNIRSI ekranından: Vrms=1,71 V (DC bias dâhil), Avg=1,73 V, Vpp=566,67 mV, Vmax=1,97 V, Vmin=1,40 V. Frekans alanında sayısal değer görünmüyor.
- Önceki R1=100 kΩ yakalamasında Vpp=200,00 mV idi; 33 kΩ ile Vpp yaklaşık 2,83 katına çıktı. Gözlenen tepe değerleri 0–3,3 V aralığında; bu yalnız osiloskop ön gözlemidir, ADC doğrulaması değildir.
- 22 kΩ denemesi henüz yapılmadı. Direnç seçimi ölçümle sürdürülecek.
- Sonraki aşama: direnç denemesi tamamlandığında Codex kodunun ADS1115 MUX/PGA yapılandırmasını incele; biaslı birleşik sinyali tek ADS1115 A2–GND üzerinden ham örnekle. Bias GND–ESP32 GND ortak bağlantısı kurulacak. Fiziksel ADC bağlantısı henüz yapılmadı.
- Ayrıntı: [RN130024 analog ön uç breadboard ve bias gözlemi](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/DENEYLER/2026-12-01-RN130024-ON-UC-BREADBOARD-VE-BIAS-GOZLEMI.md), §10.

## MOD5 güncel karar — 2026-11-30

- **Aktif yeni ürün kolu:** [MOD5-GRV001 — BERO Enerji Ölçer](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/GOREV.md); mimari [V1.0](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/MIMARI-V1.0.md) olarak depoya işlendi.
- **Gerilim algılama başlangıcı:** Fiziksel etiket fotoğrafında EL-KOM RN130024, 2 VA, primer 230 VAC ve sekonder 0–12 VAC okunmuştur. Önceki ürün sayfasındaki RN130424 / 20 VA bilgisi fiziksel etiketle uyuşmuyor; mimari ve deney kayıtları RN130024 / 2 VA olarak güncellendi. Pin eşlemesi ayrıca doğrulanacak.
- **Akım algılama:** SCT013-030 (30 A / 1 V) sonraki kanaldır; ilk aşamada gerilim yolu doğrulanır.
- **Ek deney kolu:** FNIRSI 2D15P ile osiloskop kullanımı ve RN130024 gerilim + SCT013 akım dalgalarının iki kanalda gözlemi için ayrı deney planı açıldı. Bu, ilk firmware ölçüm sırasını değiştirmez. İlk hedef kararlı dalga görüntüsü; osiloskopta faz gözlemi tek başına True PF değildir. İki kanal bağlantısı öncesi ortak ground/izolasyon güvenliği doğrulanacak.
- **Geliştirme:** önce ekransız ESP32-P4; PREBERO'da Wi-Fi/Home Assistant. BERO saha haberleşmesi RS485 olarak ayrıdır. 7 inç ekranlı P4 ileriki UI aşamasıdır.
- **Durum:** Mimari kararı kaydedildi; donanım doğrulaması, mevcut Codex kod incelemesi, firmware ve fiziksel test henüz yapılmadı.
- **ZMPT101B kararı (2026-11-30):** MOD5'in ilk Vrms yolunda ZMPT101B kullanılmayacak. Osiloskopta tekrarlayan pozitif darbeler ve kararlı biçimde doğrulanamayan otomatik frekans/RMS okumaları nedeniyle çıkış henüz güvenilir şekilde karakterize edilemedi; modül arızalı ilan edilmedi. İlk yol RN130024 sekonderi + analog ölçekleme/koruma + mevcut breadboard biası + ADC olacaktır. Ayrıntı: [ZMPT101B çıkış gözlemi ve RN gerilim yolu kararı](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/DENEYLER/2026-11-30-ZMPT101B-CIKIS-GOZLEMI-VE-RN-GERILIM-YOLU-KARARI.md). MOD2-GRV002 içindeki ZMPT/PF araştırması açık ve ayrı kalır.
- **Önceki MOD2-GRV002:** ZMPT101B gerilim/genlik çalışması açık kalır ve kendi görevinde devam eder; MOD5 mimarisi onu tamamlanmış saymaz veya üzerine yazmaz.

## Güncel durum — 2026-11-30 ek kayıt

- **MOD5 osiloskop deney kolu:** [FNIRSI iki kanallı osiloskop deney planı V1.0](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/DENEY-PLANI-OSILOSKOP-V1.0.md) eklendi. Sıra: CH1 yalnız trafo sekonderi ve trigger ayarı; ardından SCT013 tek başına; güvenlik doğrulamasından sonra CH1 gerilim + CH2 akım. Amaç osiloskop öğrenimi, dalga kararlılığı ve yük/faz davranışı gözlemidir. Fiziksel ölçüm henüz yapılmadı.
- **Trafo kimliği düzeltmesi:** Etiket fotoğrafında EL-KOM RN130024, 2 VA, 230 VAC primer, 0–12 VAC sekonder okunuyor. Fiziksel etiket, önceki RN130424/20 VA web başlığı bilgisinin yerine geçti. Bağlantı pinleri henüz doğrulanmadı.

## MOD5 ek deney gözlemi — 2026-12-01

- FNIRSI 2D15P ile ZMPT101B doğrudan çıkışında yük altında yaklaşık 50 Hz sinüzoidal dalga gözlendi. 57 W notlu yakalamalarda yaklaşık 28–28.7 mVpp / 9.7–10.0 mVrms; 157 W notlu yakalamalarda yaklaşık 76–76.7 mVpp / 27.3 mVrms; boşta yaklaşık 6.33 mVpp / 0.47 mVrms ekran değerleri okundu. 100 W notlu yakalamada otomatik frekans 50.226 Hz gösterdi; kullanıcı bu yükte frekans göstergesinin daha oynak olduğunu bildirdi. Bunlar fotoğraftan okunan ön gözlemlerdir, kalibrasyon verisi değildir.
- Önceki MOD5 ZMPT değerlendirmesi güncellendi: yük altında 50 Hz dalga gözlenebildi; ancak ZMPT'nin MOD5 ilk gerilim yolu olarak seçilmesi kararı henüz değiştirilmedi. Modül arızalı ilan edilmedi. ADS1115/MCP başarısızlığının frekans kararsızlığından kaynaklandığı kanıtlanmış değildir.
- Ayrıntı: [2026-12-01 ZMPT101B yük altında frekans ve çıkış gözlemi](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/DENEYLER/2026-12-01-ZMPT101B-YUK-ALTINDA-FREKANS-VE-CIKIS-GOZLEMI.md).
- Sonraki testte aynı osiloskop/prob/trigger ayarları korunarak boşta ve yük kademeleri tekrarlanmalı; ADC ham örnekleri, gerçek Δt, örnek sayısı ve RMS sonucu ayrıca kaydedilmelidir.

## Güncel durum — 2026-11-28

- **Ölçüm altyapısı kararı:** Sensör doğrulama sırası ve cihaz görevleri [Ölçüm Altyapısı Stratejisi V1.0](OLCUM-ALTYAPISI/OLCUM-STRATEJISI-V1.0.md) içinde sabitlendi. Önce sensörün ham çıkışı bağımsız DMM ile tanınacak; sonra dalga biçimi, ADC ve yazılım doğrulanacak.
- **Satın alma:** Tek planlanan yeni ölçüm cihazı UNI-T UT61E+ sipariş edildi (28.11.2026); teslim ve cihaz kontrolü bekleniyor. AD9833, AD9850, FYE050 veya XR2206 için şu aşamada yeni satın alma yapılmayacak. Mevcut FNIRSI 2D15P DDS, SG-002 DC simülatörü ve SANEC sinyal jeneratörü/lojik analizör mevcut görevleri için kullanılacak; doğrulanmayan işlevler deney öncesi teyit edilecek.

- **Aktif modül/görev:** Modül 2 / MOD2-GRV002 — BERO için pratik PF ölçümü ve PF etkili akım düzeltmesi.

- **Kod inceleme kaydı (2026-11-28):** V1.6-DIAG1 YAML'ının amacı, donanımı, bağlantıları, veri akışı, eşikleri ve beklenen çıktısı; TEST4 adayının girdi kaynağı, formülleri, metodolojik sorunu ve uygulanmama kararı ayrı belgede açıklandı: [MOD2-GRV002 Kod İncelemesi ve Uygulama Kararları](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/KOD-INCELEME-VE-UYGULAMA-KARARLARI-2026-11-28.md). TEST4 çalışan YAML değildir; derlenmiş/yüklenmiş gibi kaydedilmedi.\n- **Yeni LED verisi (2026-11-28):** history (50) tek 8.5 W LED ve history (51) tek/çift LED özetleri kullanıcı tarafından aktarıldı. history (51) özetinde PZEM PF medyanı 0.660 → 0.730, PZEM/ESP SCT akım oranı 0.4959 → 0.5990 değişiyor. Ham CSV aktarımda bulunmadığından bu sonuçlar ön/ikincil kaynak statüsündedir. Ayrıntı ve TEST4 kod değerlendirmesi: [ZMPT/ADS1115 ve LED PF ön sonuçları](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/ZMPT-ADS-A3-LED-PF-ARA-SONUC-2026-11-28.md). Sohbette önerilen TEST4 kodu uygulanmadı; akımdan türetilen pf_est gerçek PF değildir ve çift LED noktasında tutarsızdır.
- **V1.6 zamanlama teşhisi (2026-11-29):** `history (70).csv`, 01:04 Türkiye saati yeni kod başlangıcı kabul edilerek yeniden analiz edildi. 192 ölçüm penceresinde pencere medyanı 201.12 ms, eşleşmiş örnek hızı medyanı 462.14 SPS, akım örnek aralığı medyanı 2163.52 µs ve V-I eşleme oranı medyanı 0.50099 bulundu. RMS değerleri değişmeye devam etti; bu kayıt değişimin nedenini belirlemiyor ve PF doğruluğunda iyileşme kanıtlamıyor. V1.6 yalnız zamanlama teşhis sürümü olarak kalır; gerçek ADC örnekleme anı doğrudan ölçülmüş değildir. Ayrıntı: [V1.6 zamanlama teşhisi / history (70) — 2026-11-29](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/V1-6-ZAMANLAMA-TESHISI-HISTORY-70-2026-11-29.md).

- **Ana PF deney planı:** [MOD2-GRV002 — PF-DENEY-PLANI-V1.0](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/PF-DENEY-PLANI-V1.0.md) artık tek uygulama sırasıdır: ZMPT gerilim ölçeğini PZEM'e yaklaştır, PF≈1 SCT kalibrasyonunu koru, 1/2/3 LED → vantilatör → telefon şarjı → dimmerli akkor yükleri dene; PZEM kararlılığı ve veri kalite etiketlerini uygula. BERO bağımsız PF hesabı için ham zaman eşlemeli v[n]/i[n] ve ADC yeterliliği ayrıca doğrulanacak.
- **MOD2-GRV001:** Kapalı. V1.6 EXP/K(x) modeli ve YAML korunur.
- **Kullanıcının seçtiği yöntem:** Önce güvenli kart kontrolü ve sabit dirençli yükte ZMPT101B gerilim RMS ölçeğini trimpotla PZEM'e yaklaştır; ardından gerçek yüklerde 1/2/3 LED, vantilatör ve telefon şarjını, son olarak ayrı kontrollü deneyde dimmerli akkoru incele. PZEM PF karşılaştırma etiketidir; BERO'nun bağımsız PF hesabı ham zaman eşlemeli gerilim-akım örnekleri ve yeterli ADC örneklemesi gerektirir.

- **SCT/PF deney kararı (2026-11-28):** Kullanıcı, SCT013 akım kalibrasyonunun PF≈1 koşulunda daha önce başarıldığını teyit etti; bu kalibrasyon ve MOD2-GRV001 V1.6 korunacak, PF<1 deneyinde baştan ayarlanmayacak. ZMPT101B trimpotu yalnız gerilim RMS ölçeğini PZEM'e yaklaştıracak; PF çalışma noktası dimmerle seçilecek (ör. PZEM PF≈0,50) ve dimmer sabitlenecek. PF, yalnızca gerilim/akım RMS değerlerinden değil, zaman eşlemeli örneklerle (P=\operatorname{mean}(v[n]i[n])) ve (PF=P/(V_{RMS}I_{RMS})) hesabından üretilecek. SCT hatası yalnız sabit doğrusal genlik kazancıysa bu kazanç PF oranında sadeleşebilir; faz/frekans hatası, dalga bozulması, kırpılma, ofset/gürültü veya örnekleme zaman farkı PF'yi de bozabilir. Bu karar deney planıdır; henüz doğrulanmış PF sonucu/fonksiyon yoktur. Ayrıntı: [MOD2-GRV002 §16](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).


- **PF deney matrisi güncellemesi (2026-11-28):** Düzeltme yalnız PF'ye bağlanmayacak; PF, I_RMS, I_peak/crest factor, yük tipi/dalga biçimi ve örnekleme kimliği ayrı kaydedilecek. Dimmerli 100 W ve 8,5 W LED tarihsel verileri farklı, birbirine karıştırılmayacak çalışma koşullarıdır. PZEM-REF-WROOM-01 5 saniyelik yayın yaptığı için yük/dimmer geçişinden sonra kararlı plato beklenip aynı zaman sınırlarında pencere özeti karşılaştırılacak. Kritik sınır: mevcut ADS1115 ct_clamp kayıtları 200 ms RMS / 1 s yayın değeridir; ham v[n], i[n] örnek dizisi değildir. ADS1115 860 SPS ve MUX nedeniyle iki kanalı eşzamanlı örneklemez; gerçek PF/harmonik hesabından önce ham örnek hızı ve Δt ölçülmelidir. Detay: [MOD2-GRV002 §17](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).

- **PF ve akım düzeltmesi:** Modül 2 masaüstü platformuyla çamaşır makinesi gerçek yükünde alınan kaydın sonraki değerlendirmesinde akım sapmasının PF koşullarıyla ilişkili olduğu kullanıcı tarafından teyit edildi. Önce sabit yük/dimmer/PZEM karşılaştırmalarından pratik bir PF okuma ve akım düzeltme eğrisi, EXP/K(x) geliştirme yaklaşımına benzer biçimde aranacak. BERO'nun kendi SCT+gerilim sensörü PF'si girdiye dönüşecek. Kolay deney yeterli olmazsa daha ayrıntılı faz/zamanlama yöntemlerine geçilecek. V1.6'ya dokunulmaz; yeni model MOD2-GRV002'de tutulur.
- **PZEM:** Geliştirme/karşılaştırma referansıdır; mutlak doğru kabul edilmez ve son BERO hattı için zorunlu değildir.
- **Araştırma notları:** Diğer yapay zekâların karşılaştırmalı özeti, metodoloji ve dış kaynak incelemeleri isteğe bağlı başvurudur. Güncel deney sırasının yerine geçmez.
- **Kanıt durumu:** Bu yeni yöntem için fiziksel deney, PF katsayısı ve firmware doğrulaması henüz yoktur.


- **Deney logu pratik alanları (2026-11-28):** Her veri bloğunda `window_status=settling/steady/invalid`, yük değişim zamanı, PZEM yayın zamanı, gerçek ölçüm penceresi başlangıç/bitişi ve süresi, `ct_clamp_sample_duration_ms=200`, `ct_clamp_update_interval_ms=1000` ve logdan elde edilebiliyorsa gerçek kaynak örnek sayısı/efektif SPS ayrı tutulacak. ESPHome ct_clamp, her güncellemede bir 200 ms örnekleme fazı yürütür; 1 s update_interval saniyede beş adet 200 ms pencerenin birleştirildiği anlamına gelmez. PZEM'in 5 s yayın aralığı için geçişler `settling` olarak işaretlenir; önceden belirlenen ardışık yayın kararlılığı sağlanınca `steady` olur. Ayrıntı: [MOD2-GRV002 §17.6](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).


- **Veri kanıtı / ham kayıt ilkesi (2026-11-28):** `settling/steady/invalid` etiketleri geçiş, kararlı ve bozuk kayıtları ayırır; geçiş verisi silinmez. Zaman damgaları PZEM yayın zamanı ile BERO 200 ms ölçüm penceresinin ilişkisini incelemek içindir; PZEM'in iç ortalama penceresini kanıtlamaz. Gerçek kaynak örnek sayısı ve efektif SPS yalnız logdan alınır; yoksa tahmin edilmez. Ham ADS/PZEM kayıtları değişmeden saklanır; pencere seçimi, filtre, katsayı ve grafikler ayrı analiz çıktısında tutulur. Böylece aynı ham kayıt V1.6 ve PF araştırmasında farklı hipotezlerle yeniden incelenebilir; V1.6 kendi başına değiştirilmez. Detay: [MOD2-GRV002 §17.7](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).


- **Gerçek hayat PF yükleri (2026-11-28):** İlk ek deney serisi eldeki üç LED ampulle 1/2/3 ampul basamaklarıdır; her kademede PZEM kararlılığı yeniden beklenip V/I/P/PF ayrı kaydedilecek. Ampuller aynı model değilse model ve watt bilgileri tek tek etiketlenecek, kombinasyonlar aynı yük kabul edilmeyecek. Sonra vantilatörün sabit hız kademeleri; telefon şarjı ise uzun kararlı kalması beklenmeyen dinamik yük olarak incelenecek. Veri durumu settling/steady/dynamic/invalid olarak ayrılacak. Ayrıntı: [MOD2-GRV002 §17.8](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).


- **LED basamak deneyi uygulaması (2026-11-28):** Tek LED → iki LED → üç LED adımında her yük ekleme anı `load_change_timestamp` ile kaydedilecek; önceki pencere kapatılıp PZEM'in yeni değerleri kararlı hale gelene kadar `settling`, kararlılık şartı sağlanınca yeni `window_id` altında `steady` kullanılacak. Aynı model ampuller sürücü ailesini büyük ölçüde sabit tutar, ancak PF/crest factor/dalga biçiminin değişmeyeceği varsayılmaz; her basamakta ölçülür. Ayrıntı: [MOD2-GRV002 §17.9](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).

## Bağımsız depo denetimi — 2026-11-28

Copilot raporu bağımsız olarak doğrulandı; mimari/modül sınırları ve GRV001/GRV002 ayrımı tutarlı bulundu. YAML bütünlük denetiminde geçerli YAML merge override kullanımını yanlışlıkla reddedebilen bir kusur tespit edildi ve düzeltildi. Beş regresyon testi eklendi; GitHub Actions artık bu testleri de çalıştırır. Run #32 başarılıdır: 5/5 test geçti; 146 Markdown dosyası, 158 göreli bağlantı ve 16 YAML dosyası kontrol edildi. Ancak Run #32, kod inceleme belgesi eklenmeden önceki `53442fe...` commit'ini doğrulamıştır. Sonradan eklenen kod inceleme ve doğrulama belgeleri henüz CI'dan geçmemiştir. Ayrıntı: [BERO bağımsız denetim raporu](../docs/decisions/BERO-BAGIMSIZ-DENETIM-2026-11-28.md). [Run #32 gerçek logu ve kapsam yorumu](../docs/verification/2026-11-28-MOD2-GRV002-CODE-REVIEW-RUN-32.md).

Ham veri notu: GRV001 görevinde kaynak gösterilen bazı özgün `history (*.csv)` dosyaları GitHub'da yoktur. `history (39)(1).csv`, `history (41)(1).csv` ve `history (42).csv` ChatGPT Library'de bulundu; GitHub herkese açık olduğundan bu ev kullanım zaman serileri kullanıcı onayı olmadan yüklenmedi. Eski `history (9)/(10)/(25)/(27)/(28)/(30).csv` kaynakları mevcut Library CSV listesinde bulunamadı.

## MOD5 — bir sonraki somut adım (2026-12-01)

Yarın mevcut breadboard bias devresinin fotoğrafını/bağlantılarını incele; RN130024 primer/sekonder pinlerini doğrula; güvenli ve kapalı test düzeninde sekonderin boşta ve kontrollü yük altındaki gerçek gerilimini ölç. Bu ölçümler gelmeden direnç bölücü değerini kesinleştirme. Mevcut bias devresini yeniden kurma; seviyesini ve bağlantı noktasını doğrula. Trafo sekonderini ADS1115'e doğrudan bağlama. Ayrıntılı sıra: [MOD5 ZMPT/RN karar ve deney kaydı](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/DENEYLER/2026-11-30-ZMPT101B-CIKIS-GOZLEMI-VE-RN-GERILIM-YOLU-KARARI.md).

## Bir sonraki somut adım

Ana uygulama kaynağı [MOD2-GRV002 PF Deney Planı V1.0](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/PF-DENEY-PLANI-V1.0.md).

ZMPT101B + ADS1115 A3_GND gerilim ölçeği için K=644.8 ile PZEM'e yakın sonuç history (48)/(49) özetlerinde raporlanmıştır; bu ayar şimdilik korunur. Yeni şebeke deneyi öncesinde ZMPT kartının PCB/pin/besleme/OUT ve kapalı test düzeneği güvenliği fiziksel olarak kontrol edilmelidir. SCT013-030'un ham çıkışını FNIRSI 2D15P DMM ile kısa doğrudan ön gözlemden geçir; 0,05 A için hedef yaklaşık 1,67 mV RMS sinyalin görünürlüğü/kararlılığıdır. Güvenlik kapısı tamamlanmadan yeni şebeke deneyi yapma.

İlk LED serisinde tek ve çift LED özetleri raporlandı; üçüncü LED basamağı, vantilatör ve telefon şarjı sıradadır. Son olarak dimmerli akkor ayrı kontrollü deney olarak ele alınacaktır. Ham CSV sağlanırsa history (49)/(51) özetleri yeniden hesaplanacaktır. Her değişimde settling/steady/dynamic/invalid etiketlerini uygula; ham kayıtları koru. UT61E+ siparişi teslim edilip cihaz kontrolü yapılınca envanter durumu güncellenecek.

## Modül gelişim hikâyesi ve mevcut aşamalar

### Modül 1 – Ölçüm Destek ve Referans Birimleri

Modül 1, Modül 2 masaüstü deney platformunun kullandığı iki ayrı destek/referans birimini kapsayan üst gruptur. Tek bir birleşik fiziksel cihaz değildir. Genel indeks: [Modül 1 destek ve referans birimleri](MODUL-1-DESTEK-REFERANS/README.md).

#### Modül 1A – Bias Ünitesi

Önceki projeden devralınan fiziksel bias kaynağıdır. Kapalı kutu ve soketli bağlantılarla fiziksel imalatı tamamlanmıştır. Bu durum biasın işlevini, şebeke karakterini doğru aktardığını, galvanik izolasyonu veya elektriksel güvenliği kanıtlamaz. Ayrıntı: [hedefler](MODUL-1-BIAS-TRAFOSU/HEDEFLER.md), [imalat kaydı](MODUL-1-BIAS-TRAFOSU/IMALAT/IMALAT.md), [tarihçe](MODUL-1-BIAS-TRAFOSU/TARIHCE.md).

#### Modül 1B – PZEM Dış Referans Ünitesi

PZEM-004T V3.0 ve ESP32-WROOM yayıncısından oluşan dış karşılaştırma birimidir. Geçici fiziksel işlev etiketi **PZEM-REF-WROOM-01**'dir. Eski firmware adı `bero-modul3-wroom` tarihsel yazılım adıdır; güncel PREBERO Modül 3 ile aynı kimlik değildir. Modül 2 deneylerinde V/I/P/PF karşılaştırma ve etiket kaynağı olarak kullanılır; kalibrasyon standardı veya mutlak ground truth değildir. Ayrıntı: [Modül 1B kaydı](MODUL-1-DESTEK-REFERANS/MODUL-1B-PZEM-REFERANS.md).

### Modül 2 – Masaüstü Geliştirme Laboratuvarı

**Modül 2 kalıcı ve genel amaçlı geliştirme/deney alanıdır.** Yalnızca akım testlerine ayrılmış değildir. Yeni sensör, ADC, ölçüm yöntemi, PF/ZMPT, haberleşme (UART/RS485/Modbus), ESP32 yazılımı ve ev gözlem sistemi alt çözümleri burada geliştirilebilir. Bir çalışma tamamlanıp ürünleşse bile Modül 2 yeni hedeflerle yaşamaya devam eder.

**Şu anki geliştirme kolları:**
- **Çamaşır makinesi:** Modül 3 ürününün ölçüm ve algılama altyapısı şu anda masaüstü Modül 2'de geliştiriliyor. Eski MOD3-AKM001 görev kimliği ve raporu tarihsel adlarıyla korunur; bu kayıt Modül 3 ürününün tamamlandığını veya imal edildiğini göstermez.
- **Bulaşık makinesi:** Nihai ürün hedefi Modül 4 olarak tanımlanmıştır. Ön geliştirme Modül 2 içindeki ayrı çalışma alanında yürür; Modül 4'te fiziksel imalat, aktif görev ve saha kabulü henüz başlamamıştır.
- **Genel ölçüm/PF araştırmaları:** MOD2-GRV001 kapalıdır; V1.6 ve kanıtları korunur. MOD2-GRV002 PF ve akım düzeltme araştırması aktif çalışma koludur.

**Çalışma ve kayıt standardı:** Modül 2 altında her bağımsız hedefin ayrı çalışma alanı/görev kimliği bulunur. Her kod dosyası kendi başlığında amacını, modül/görev/sürüm/test durumunu, gerçek donanım bağlantılarını ve beklenen davranışı açıklar. Her test raporu da hedefi, test edilen kod sürümünü, donanım/bağlantı düzenini, yöntemi, gözlenen sonucu, log/veri kaynaklarını, yorumunu, sınırlamaları ve kararı belirtir. Başarılı/başarısız/sonuçsuz denemelerin tümü korunur; doğrulanmamış sonuç doğrulanmış diye yazılmaz.

**Klasör geçişi tamamlandı (2026-11-28):** Modül 2'nin 89 dosyalık deney arşivi, görevleri, kod sürümleri, logları, CSV verileri, raporları, görselleri, imalat kaydı ve tarihçesi `MODUL-2-MASAUSTU-GELISTIRME/` altına taşındı. Görev kimlikleri, sürüm numaraları ve tarihsel dosya adları korundu; depo içindeki eski yol referansları güncellendi.

Ayrıntılar: [mevcut Modül 2 hedefleri](MODUL-2-MASAUSTU-GELISTIRME/HEDEFLER.md), [tarihçe](MODUL-2-MASAUSTU-GELISTIRME/TARIHCE.md), [MOD2-GRV002 PF deney planı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/PF-DENEY-PLANI-V1.0.md).

### Modül 3 – Çamaşır Makinesi

**GELİŞTİRME AŞAMASINDA — ÜRÜN YAŞAMINA AÇILMADI.**

Modül 3'ün ürün hedefi çamaşır makinesinin elektriksel davranışını; olgunlaşması halinde ses ve titreşim kanallarıyla birlikte izleyerek program/aşama tespiti ve bildirim üretmektir. Ürün şu anda Masaüstü Modül 2 geliştirme laboratuvarında geliştiriliyor. Modül 3 henüz tamamlanmış, bütünleşik veya sahada kullanıma alınmış ürün değildir.

Modül 2'deki geliştirme tamamlandığında kod sürümleri, ham veri kaynakları, loglar, başarılı/başarısız deneyler, yorumlar ve teknik kararlar derlenerek ayrı bir Modül 3 Gelişim Raporu hazırlanacak. Rapor, kaynak deneylere ve özgün dosya yollarına bağlantı verecek; tarihsel kayıtlar taşınarak veya yeniden numaralandırılarak bozulmayacak. Modül 3 ancak kabul kriterleri ve gerçek test sonuçları gözden geçirilip onaylandıktan sonra ürün/saha yaşamına açılacak. Sonraki saha sürümleri, saha testleri ve ürün raporları Modül 3'ün kendi yapısında tutulacak.

Eski MOD3-AKM001 adı, o tarihte kullanılan görev kimliği olarak aynen korunur. Bu görevin gerçek kapsamı ve teknik sahipliği Modül 2 geliştirme geçmişiyle birlikte okunmalıdır; eski kimlik geriye dönük yeniden yazılmaz. Ayrıntılar: [Modül 3 hedefleri](MODUL-3-CAMASIR-MAKINESI/HEDEFLER.md), [tarihçe](MODUL-3-CAMASIR-MAKINESI/TARIHCE.md), [tarihsel görev](MODUL-3-CAMASIR-MAKINESI/GOREVLER/MOD3-AKM001/GOREV.md).

### Modül 4 – Bulaşık Makinesi (ürün hedefi tanımlı; ürünleştirme bekliyor)

Bulaşık makinesi Modül 4 ürün hedefidir; ön geliştirme şu anda Modül 2 altında ayrı bir çalışma kolunda yürütülür. Modül 4'te fiziksel imalat, aktif ürün görevi veya saha doğrulaması henüz başlamamıştır. Ön geliştirme alanı: [Modül 2 / Bulaşık Makinesi](MODUL-2-MASAUSTU-GELISTIRME/CALISMA-ALANLARI/BULASIK-MAKINESI/README.md). Önceden hazırlanmış Modül 4 taslak dokümanları tarihsel tasarım girdisi olarak korunur; aktif ürün durumu anlamına gelmez.

### Modül 5 — Ana pano

Ana pano izleme modülü bekliyor; görev ve saha çalışması henüz açılmadı. Amaç ve modül geçmişi netleştikçe kayıtlar [Modül 5 klasörüne](MODUL-5-ANA-PANO/HEDEFLER.md) eklenecek.

## Bilginin modüller arasında ilerlemesi

Sensör tecrübesi ve tekrar kullanılabilir küçük kodlar sensörün DONANIM kaydında tutulur. Deney, kanıt ve olgunlaşma aktif PREBERO görevi içinde ilerler. Olgunlaşan sonuç uygun nihai modüle aktarılır ve kaynak kaydına bağlantı verilir. Fiziksel modül devreden çıksa veya imha edilse bile modülün amacı ve geçmiş kayıtları korunur; fiziksel durum ENVANTER'de güncellenir. Bu çalışma düzeninin kalıcı kuralı [ana README’de](../README.md) açıklanır.

## Kısa geçmiş

- **2026-11-21:** Biaslı/biassız SCT karşılaştırmaları Modül 2 masaüstü platformunda yapıldı. Biaslı kolun ortalama ölçüme etkisi yaklaşık 0,47 A noktasında gözlendi; genel veri kalitesi kazancı ek karmaşıklığı haklı çıkarmadığından basit biassız yol tercih edildi.
- **2026-11-22:** MOD2-GRV001 için V1.6 tek fonksiyonlu EXP/K(x) modeli kabul edildi. Aynı dönemde çamaşır makinesi gerçek yük kaydı da Modül 2 altyapı doğrulaması olarak üretildi; eski MOD3-AKM001 bağlantısı tarihsel iz için korundu.
- **2026-11-24:** PF ve PF etkili akım araştırması için MOD2-GRV002 açıldı.
- **2026-11-27:** Kullanıcı, pratik ZMPT trimpot + PZEM gerilim karşılaştırmasıyla başlayıp SCT013/PF denemesine ve yeni akım düzeltme adayına ilerleme sırasını seçti. Henüz deney yapılmadı.
- **2026-11-28:** Kullanıcı, çamaşır makinesi kaydındaki PF/akım ilişkisini teyit etti ve hobi projesi için önce basit, sabit yükle yapılabilir deneylerden EXP/K(x) benzeri PF etkili f(X) aramayı; işe yaramazsa daha ayrıntılı yönteme geçmeyi seçti.
- **2026-11-28:** Donanım kimlikleri ayrıştırıldı: eski imha edilmiş fiziksel Modül 2 ile aktif masaüstü MOD2-BENCH-01 aynı şey değildir; PZEM yayımlayan WROOM ESP'nin de eski `bero-modul3-wroom` firmware adı kalırken bağımsız PZEM-REF-WROOM-01 varlığı olarak yaşadığı kullanıcı tarafından teyit edildi.
- **2026-11-28:** PF/ZMPT adımlarından önce sensör çıkışını bağımsız gözleme kararı alındı. FNIRSI 2D15P DMM ile SCT013-030'un 0,05 A karşılığı yaklaşık 1,67 mV RMS çıkışının okunabilirliği denenecek. Bu bir deney planıdır; fiziksel ölçüm veya sonuç henüz yoktur.

Modül 2 yeni indeks: [MODUL-2-MASAUSTU-GELISTIRME](MODUL-2-MASAUSTU-GELISTIRME/README.md). Ayrıntılı teknik geçmiş ve aktif PF çalışması yeni laboratuvar klasöründe: Modül 2 [TARIHCE.md](MODUL-2-MASAUSTU-GELISTIRME/TARIHCE.md), MOD2-GRV002 [görev kaydı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md). Eski klasör yolu kaldırılmış; görev kimlikleri ve tarihsel dosya adları korunarak yeni klasör yapısına taşınmıştır. Oturum sonunda önce ilgili tarihçe/görev kanıtını, sonra bu dosyadaki güncel durum ve sıradaki adımı yenile.


## Depo bakım denetimi — 2026-11-28

- Ana klasör mimarisi korundu; MOD2-GRV001 V1.0–V1.6 kodlarına ve MOD2-GRV002 deney planına dokunulmadı.
- Ortak YAML başlık şablonu yeni sürümlerde fiziksel ESP envanter kimliği ve sabit ESPHome cihaz adını zorunlu alan olarak içerir. Tarihsel YAML'lar geriye dönük değiştirilmez.
- Modül 3/4 yazılım ve yaşam döngüsü ifadeleri, mevcut depo içeriğiyle tutarlı hale getirildi. Modül 4 ürün hedefidir; fiziksel ürünleştirme ve saha kabulü henüz başlamamıştır.
- Modül 2 imalat dosyasında ADS1115 No.1 ilk deney taslağı ile No.10 referans ölçüm zinciri ayrıştırıldı.
- GRV001 eski kök klasörlerinin tarihsel kanıt olduğu ve yeni sürüm kanıtlarının sürüm klasörlerinde tutulacağı belgelendi.
- V1.6 ham CSV arşiv dosyası doğrulandı: MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/VERI/V1.6/kalibre-yeni-formul-karma-2026-11-22.csv — 1.793 veri satırı.
- SSR Faz A kaydındaki bulunmayan PZEM UDP alıcı raporu bağlantısı kaldırıldı; ham alıcı logunun depoda bulunmadığı açıkça kaydedildi.
- GitHub Actions Run #32 başarılıdır: 146 Markdown dosyası, 158 göreli bağlantı ve 16 YAML dosyası kontrol edildi; 5/5 YAML loader regresyon testi geçti. Run #32'nin doğruladığı commit, bu son kod inceleme belgelerinden öncedir; mevcut HEAD için yeni CI sonucu beklenir. Ayrıntı: [MOD2-GRV002 Run #32](../docs/verification/2026-11-28-MOD2-GRV002-CODE-REVIEW-RUN-32.md).

### Depo denetiminde açık kalanlar

1. Run #29 kapsamında depodaki 143 Markdown dosyası ve 157 yerel göreli bağlantı tarandı; kopuk göreli bağlantı bulunmadı. Bu tarama harici web URL'lerinin erişilebilirliğini ve başlık (#anchor) doğruluğunu kapsamaz.
2. GitHub Actions denetimi harici web URL erişimini ve Markdown başlık (#anchor) hedeflerini kontrol etmez.
3. Osiloskop klasör adının Unicode normalizasyonu, Mac üzerinde gerçek clone/pull ve ZIP açma testiyle doğrulanmadı; klasör adı değiştirilmedi.
4. V1.6 raporunda belirtilen konuşma PNG'si ile depodaki JPG'nin aynı görsel olduğu doğrulanmadı.
5. Tarihsel YAML dosyalarının bir kısmında fiziksel ESP envanter kimliği başlıkta yer almıyor. Bu alanlar yeni sürümlerde doldurulacak; geçmişe dönük kimlik uydurulmayacak.
6. CI yalnızca YAML sözdizimini kontrol eder; ESPHome derlemesi, cihaz yüklemesi ve fiziksel donanım testi yapılmadı.

**Aktif teknik çalışma:** MOD2-GRV002 açık. Sohbet aktarımında ZMPT101B + ADS1115 A3_GND gerilim kanalının K=644.8 ile PZEM'e yakın sonuç verdiği; tek/çift LED için ilk düşük-PF akım karşılaştırmalarının alındığı bildirilmiştir. Ham CSV'ler henüz depoda olmadığından istatistikler bağımsız yeniden hesaplanmamıştır. ZMPT kartının fiziksel güvenlik/izolasyon kontrolü, üçüncü LED ve diğer doğal yük deneyleri bekliyor. BERO'nun bağımsız PF hesabı ve PF düzeltme modeli doğrulanmış değildir. TEST4 kod önerisi uygulanmamıştır.


- **2026-11-28 ek ilerleme:** Kullanıcı sohbet aktarımında history (48)/(49) ZMPT ADS A3 gerilim hizalaması ve history (50)/(51) tek/çift LED PF karşılaştırma özetlerini paylaştı. Bunlar [MOD2-GRV002 ön sonuç raporunda](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/ZMPT-ADS-A3-LED-PF-ARA-SONUC-2026-11-28.md) saklandı. Ham CSV dosyaları gelmediği için rapor ikincil kaynak statüsündedir. Sohbetteki TEST4 önerisi akımdan PF türettiği ve çift LED noktasında kendi hesabıyla tutarlı olmadığı için firmware'e alınmadı.


## MOD5 güncel durum — 2026-12-02 DS-0.2 runtime sonrası

- ESP32D2 + ADS1115 0x48 üzerinde RN A2-GND ve SCT A0-A1 iki-kanal runtime döngüsü gözlendi: 238 pencerenin 237'si geçerli, bir pencerede 3 I2C hatası oluştu ve sonraki pencerede toparlandı.
- RN şebeke gerilimi 1420.4 başlangıç katsayısıyla yayımlandı; kullanıcı tarafından iletilen 229 eşleşmeli analizde BERO ortalaması 234.77 V, PZEM ortalaması 234.67 V olarak verildi. Katsayı PZEM verisinden türetildiği için bu yakınlık bağımsız doğruluk kanıtı değildir.
- Aynı özet BERO'nun 200 ms pencere değerlerinde 2.33 V, PZEM'in daha seyrek/ortalama yayınında 0.34 V standart sapma verdi. Bu fark tek başına BERO donanım kararsızlığı olarak yorumlanmayacak; PZEM zaman ortalaması ve BERO pencere ölçümü farklı davranışları gösteriyor olabilir.
- SCT kanalı sabit yük eklendikten sonra iki sıfır-olmayan RMS seviyesi üretti; mevcut V1.6 akım çıkışları yaklaşık 0.510 A ve 0.776 A'dır. Aynı yük dönemine ait PZEM akımı olmadığı için akım kalibrasyonu yapılmadı.
- **Yeni öncelik:** DS-0.3A RN-only ölçüm, kararsızlık aramak için değil, tek kanal çalışınca elde edilebilecek örnekleme hızını ölçmek ve iki-kanal MUX yükünü nicelleştirmek için yapılacak. Sabit yük, aynı analog ön uç, aynı PGA ve aynı 200 ms pencere korunacak; I2C işlem sırası adım adım ölçülecek.
- Daha yüksek örnekleme, 50 Hz dalgada 200 ms penceredeki yaklaşık 47 örneğin artırılması ve RMS kestiriminin örnekleme fazına duyarlılığının azaltılması için hedefleniyor. Bunun etkisi deney verisiyle gösterilecek.
- Ana panel sadeleştirmesi: temel V/I/VA/W/PF değerleri; ham RMS ve kalibrasyon alanları kalibrasyon katmanında; SPS, pencere, I2C ve geçerlilik diagnostics olarak tutulacak. DS-0.3A RN-only testinde yalnız gerilim ve gerekli diagnostics yayınlanacak.
- RN-only testten sonra SCT yeniden etkinleştirilecek; PZEM akım/güç/PF eş zamanlı sabit yük kaydıyla akım katsayısı, görünür güç, aktif güç ve PF geliştirmesine geçilecek.
- Ayrıntılar: [DS-0.2 runtime raporu](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/RAPOR/DS-0.2/2026-12-02-ESP32D2-RN-SCT-ILK-CALISMA-RAPORU.md), [DS-0.3A RN-only deney planı](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/RAPOR/DS-0.3A/2026-12-02-DS-0.3A-RN-ONLY-DENEY-PLANI.md).


- **Yeni kod surumu:** [DS-0.3A RN-only continuous ADS1115](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/KOD/DS-0.3A/esp32d2.yaml) depoda. Olcum penceresi 200 ms, pencere baslangic hedef araligi da 200 ms olarak duzeltildi. Son 5 pencere yaklasik 1 s, son 25 pencere yaklasik 5 s kapsar. `READ_SPS` ESP32'nin basarili conversion-register okuma hizidir; ADC'nin 860 SPS ic conversion hizi degildir. `START_DT` gercek pencere baslangic araligini kaydeder. Filtresiz 200 ms RMS korunur. Derleme/yukleme/runtime testi bekliyor.


### MOD5 / MOD5-GRV001 — DS-0.3A sonraki basamak

- **Neden:** DS-0.2'de iki kanallı ADS1115 akışında kanal başına yaklaşık 212–244 SPS görüldü. Yeni test, SCT/MUX taramasını kapatarak yalnız RN kanalında örnekleme yoğunluğunun RMS sonuçlarına etkisini ayırır. Bu, gerilim yolunun kararsız olduğuna dair bir hüküm değildir; BERO 200 ms pencereleri ve PZEM'in daha seyrek/yumuşatılmış yayınları farklı zaman ölçekleridir.
- **Amaç:** A2-GND RN-only akışında gerçek register-okuma `dt`/`READ_SPS` ile pencere başlangıç aralığı `START_DT` değerlerini ölçmek; filtresiz 200 ms RMS değerini korumak; son 5 pencere (~1 s) ve son 25 pencere (~5 s) medyan/MAD değerlerini ek saçılma göstergeleri olarak değerlendirmek.
- **Sıra:** (1) YAML/kimlik kontrolü, (2) ESPHome derleme ve tam log, (3) ESP32D2 yükleme ve ADS1115 0x48 doğrulaması, (4) SCT kapalı temel koşulda en az 120 pencere, (5) aynı kurulumda sabit yükte en az 120 pencere, (6) DS-0.2 ve zaman damgalı PZEM verisiyle analiz.
- **Önemli:** 860 SPS ADS1115 data-rate ayarıdır; 2 ms nominal scheduler yaklaşık 500 register-okuma/saniyelik teorik üst sınır getirir. Gerçek hız logdaki read-to-read `dt` ile raporlanır; 860 SPS varsayılmaz.
- **Zamanlama kararı:** 200 ms ölçüm penceresi, nominal 200 ms pencere başlangıç aralığıyla tekrarlanır; `START_DT` gerçek başlangıçtan başlangıca aralığı raporlar. Scheduler nedeniyle tam 200 ms varsayılmaz.
- **Geçiş kapısı:** Derleme, cihaz/ADC iletişimi, geçerli pencere oranı, N/READ_SPS/DT/START_DT, clipping ve I2C hataları doğrulanmadan sonraki kanala geçilmez. 200 ms ham RMS filtrelenmiş değerle değiştirilmez.
- **Kapsam dışı:** Bu aşamada SCT akımı, VA, aktif güç, reaktif güç, PF ve faz düzeltmesi hesaplanmaz.
- **Ayrıntılı basamaklar/kabul ölçütleri:** [DS-0.3A RN-only deney planı](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/RAPOR/DS-0.3A/2026-12-02-DS-0.3A-RN-ONLY-DENEY-PLANI.md). [DS-0.3A YAML](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/KOD/DS-0.3A/esp32d2.yaml).
- **Durum:** Yalnız plan ve kod kaydı mevcut; derleme, yükleme ve runtime sonucu henüz yok.


#### DS-0.3A ilk derleme hatası / kaynak düzeltmesi — 2026-12-02

- Kullanıcının ESPHome 2026.11.1 / ESP-IDF 5.5.6 derlemesi `isfinite` sembolünün global alanda bulunmaması nedeniyle C++ aşamasında başarısız oldu.
- DS-0.3A YAML'daki sekiz kullanım `std::isfinite()` olarak düzeltildi; GitHub'dan tekrar alınan kaynakta sekiz nitelikli çağrı ve sıfır niteliksiz çağrı doğrulandı.
- 200 ms pencere / 200 ms pencere başlangıç hedefi, son 5 ≈1 s / son 25 ≈5 s geçmiş ve `READ_SPS` / `START_DT` terminolojisi korundu.
- **Durum:** Kaynak düzeltildi; ikinci derleme henüz doğrulanmadı. Yükleme ve runtime yok.
- **Log:** [İlk başarısız derleme ve düzeltme notu](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/LOG/DS-0.3A/2026-12-02-DS-0.3A-COMPILE-FAIL-ISFINITE.txt).
- **Güncel kod:** [DS-0.3A esp32d2.yaml](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/KOD/DS-0.3A/esp32d2.yaml).

## MOD2-GRV002 — ek fiziksel referans: 100 W akkor ampul

Kullanıcı, history (82) karşılaştırmasındaki sabit yükün 100 W akkor ampul olduğunu ve PF'nin yaklaşık 1 olması gerektiğini teyit etti. Akkor flamanlı ampul dirençsel yüktür; bu nedenle BERO PF=0.178 fiziksel yükle açıklanamaz ve geçerli değildir. 0.3 sonrası PZEM 233.70 V / 0.4735 A / 110.70 W; BERO 233.8685 V / 0.511373 A / 21.3024 W / 119.6338 VA / PF 0.17806. PZEM PF entity'si CSV'de tek state olduğundan uzun dönem PZEM PF trendi kanıtlanmış sayılmaz.

Hata ayıklama önceliği: SCT analog faz gecikmesi/polaritesi → ADS1115 conversion/aperture zamanı ve MUX settling → V-I zaman eşlemesi → akım genlik kalibrasyonu. PF düzeltme katsayısı eklenmeyecek; önce ham V-I zaman damgalı veriler incelenecek. Güvenli izole düşük gerilim test düzeneği şart.


## MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi (2026-12-05)

- Yeni deney serisi açıldı: [MOD2-GRV003 görev kaydı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md).
- Ön gözlem raporu: [SCT akım aralığı ve sinyal kalitesi](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-SCT-AKIM-ARALIGI-SINYAL-KALITESI-ON-GOZLEM.md).
- Kullanıcı gözlemi: mevcut yazılım bazı orta akım noktalarında PZEM'e yakın ölçüm üretiyor; mevcut SCT ile 100 W altı bölge net değil. Öncelik yazılım katsayısını değiştirmek değil, sinyal kalitesini incelemek.
- **Sıradaki deney:** SCT 5 A ve 15 A aralıklarına uyarlandıktan sonra sıfır yük ve 100 W altı sabit yüklerde DMM AC mV, FNIRSI dalga biçimi, PZEM ve BERO IRMS değerlerini aynı zaman penceresinde kaydet.
- Mevcut V1.6 K(x), YAML ve PF hesapları korunur; yeni kalibrasyon kararı verilmedi.
- **Durum:** Ön gözlem ve görev kaydı depoya işlendi. 5 A / 15 A fiziksel modifikasyon, bağlantı teyidi, ölçüm, yeni log ve doğrulama henüz yapılmadı. MOD2-GRV003 AÇIK.


## MOD2-GRV003 — 42,8 W + 100 W birleşik katsayı ön analizi (2026-12-05)

- 42,8 W önceki deney özeti ile 5 Aralık 100 W akkor ampul CSV'si birleştirildi.
- Akım nokta katsayıları: 42,8 W için 0,955495; ~108 W için 0,989640. İki nokta orijinden geçen en küçük kareler ortak katsayısı **0,984729**; yalnızca geçici adaydır.
- Aktif güç nokta oranları: 0,958401 ve 0,995787; iki noktalı ortak katsayı 0,989934. Güce bağımsız katsayı uygulanmayacak.
- Yük noktaları arasında katsayı farkı olduğundan V1.6 K(x), aktif güç ve PF formülü değiştirilmedi. En az 4–5 yük basamağında eşzamanlı ve tekrarlı veri bekleniyor.
- Ayrıntılı veri, eşleştirme yöntemi, istatistik ve karar: [42,8 W + 100 W birleşik katsayı ön analizi](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-42W-100W-BIRLESIK-KATSAYI-ON-ANALIZI.md).

## MOD2-GRV003 — Akkor ampul yeni akım kalibrasyonu 0.1 (2026-12-05)

- Kullanıcının yalnız akkor ampul olarak tanımladığı kararlı yük bölümlerinden sekiz eşleşmiş SCT ham RMS / PZEM akımı noktası çıkarıldı: 42.7, 42.8, 60.1, 103.3, 108.0, 153.0, 209.2 ve 380.9 W.
- Orijinden geçen en küçük kareler sabit katsayısı: **K=27.0829 A/V**; yeni aday formül: Irms = SCT_HAM_RMS × 27.0829.
- Yeni bağımsız YAML: [AKKOR-AMPUL-KALIBRASYON-0.1](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/KOD/AKKOR-AMPUL-KALIBRASYON-0.1/esp32d2.yaml).
- Hesap ve veri kaynakları: [Akkor ampul yeni akım katsayısı ön analizi](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKKOR-AMPUL-YENI-AKIM-KATSAYISI-ON-ANALIZI.md).
- Eski MOD2-GRV001 V1.6 YAML ve K(x) modeli değiştirilmedi. Elektronik yük/LED verileri bu modele katılmadı.
- **Durum:** Kod depoya aday olarak eklendi; derleme, cihaza yükleme ve fiziksel runtime doğrulaması henüz yapılmadı. 18 W seviyesinde aynı yeni bağlantı düzenine ait eşleşmiş ham RMS/PZEM akım noktası doğrulanamadı.

## MOD2-GRV003 — AKIM-KATSAYI-TEST-0.2 ikinci OTA sonucu (2026-12-05)

- İkinci kullanıcı logunda derleme başarılı; ESP32D2 `192.168.0.82:3232` adresinde erişilebilir ve OTA v2 handshake tamamlanmış.
- Firmware aktarımı hazırlığı tamamlandı; cihaz tarafında `Writing OTA data to flash memory failed` hatası alındı. Install failed.
- RAM %24,6, Flash %38,9; uygulama bölümünde %61 boş alan raporlanmış. Bu log kapasite taşmasını desteklemiyor.
- **Durum:** Derleme başarılı, OTA bağlantısı başarılı, flash yazımı başarısız. Firmware'in güncellendiği, cihazın yeni kodla açıldığı veya sensör runtime'ı doğrulanmış değildir. Ampul testi başlamadı.
- **Sonraki adım:** USB/seri port üzerinden cihaz logunu al; mümkünse firmware'i USB ile yükle ve boot/runtime logunu doğrula. Seri log görülmeden YAML/partition/katsayı değişikliği yapma.
- Ayrıntı: [AKIM-KATSAYI-TEST-0.2 yükleme ve deney raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).

## MOD2-GRV003 — AKIM-KATSAYI-TEST-0.2 ilk derleme sonucu (2026-12-05)

- ESPHome 2026.11.2 ve ESP-IDF 5.5.6 ile `Successfully compiled program`; firmware OTA dosyası üretildi.
- Derleme bellek özeti: RAM %24,6 (44.396 / 180.736 byte), Flash %38,9 (714.191 / 1.835.008 byte); boyut sınırı aşılmadı.
- OTA aşamasında `192.168.0.82:3232` bağlantısı `[Errno 113] No route to host` ile başarısız oldu. Paylaşılan çıktı 4/5 yeniden denemede kesiliyor; son deneme sonucu ve cihazın yüklemeyi alıp almadığı bilinmiyor.
- **Karar:** Kaynak kod derleniyor. Cihaza yükleme ve runtime doğrulanmış değildir. Ampul testi başlamadı.
- **Sonraki adım:** ESP32'nin güç/Wi-Fi bağlantısı ve Home Assistant ağından erişilebilirliği kontrol edilecek; OTA son deneme sonucu veya seri port logu alınacak. Yükleme doğrulanınca entity/ölçüm geçerliliği kontrol edilip akkor ampul-PZEM karşılaştırmasına geçilecek.
- Ayrıntı: [AKIM-KATSAYI-TEST-0.2 yükleme sonrası deney planı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-YARIN-DENEY-PLANI.md).


## MOD2-GRV003 — Bağımsız akım katsayısı testi 0.2 (2026-12-05)

- Önceki `AKKOR-AMPUL-KALIBRASYON-0.1/esp32d2.yaml` ve ön analiz raporu korunuyor; üzerine yazılmadı.
- Yeni, PF/faz/güç hesabı içermeyen bağımsız YAML oluşturuldu: `AKIM-KATSAYI-TEST-0.2/esp32d2.yaml`.
- Yeni kod yalnız ADS1115 A0-A1 SCT ham RMS ölçümü yapar ve `Irms = SCT_HAM_RMS × 27.0829` hesaplar. 200 ms pencere, yaklaşık 1 s yayın aralığı; örnek sayısı/SPS ve I2C/timeout tanıları bulunur.
- **Durum:** Kaynak depoya kaydedildi. Derleme, cihaza yükleme ve fiziksel ampul doğrulaması bekleniyor. Gerçek runtime logu henüz yok.
- **Sıradaki adım:** ESPHome 2026.11.1 ile derle; başarılı olursa önce akkor ampul basamaklarında PZEM ile karşılaştır. Ampul serisi doğrulandıktan sonra katsayıyı değiştirmeden LED serisine geç ve iki yük grubunu aynı grafikte göster.
- Ayrıntı: [Bağımsız akım katsayısı testi 0.2 hazırlık raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKIM-KATSAYI-TEST-0.2-KOD-HAZIRLIK.md).

## MOD2-GRV003 — FNIRSI SCT / gerilim trafosu dalga ve yük gözlemleri (2026-12-05)

- FNIRSI 2D15P ile SCT çıkışı ve izole gerilim trafosu sinyali iki kanalda birlikte gözlendi. Bu aşamada ADS1115/ESP32 ölçümü, PF hesabı, formül veya kalibrasyon yapılmadı; yalnızca kablo üzerindeki ham dalga şekilleri incelendi.
- Kullanıcı kettle yükünün yaklaşık 0,682 A olduğunu ve kettle içinde elektronik devre bulunduğunu bildirdi. Aynı temel düzeneğe daha sonra bir ampul eklenerek yük artırıldı.
- Kullanıcı, yük artırıldıktan sonraki görüntüde SCT dalgasının gerilim referansına daha çok yaklaştığı yönündeki son yorumu teyit etti. Bu, görsel ön gözlemdir; tekrarlı ölçümle doğrulanmış bir sensör karakteristiği değildir.
- Probun bir yakalamada çıktığı/temas sorunu yaşandığı, daha sonra SCT probunun çevrilip yeniden konumlandırıldığı belirtildi. Bu nedenle farklı görüntülerdeki genlik ve dalga biçimleri doğrudan kıyaslanırken prob koşulu dikkate alınmalıdır.
- Bazı ekranlarda frekans yaklaşık 50 Hz görünürken bazı otomatik ölçümlerde kararsız/uyumsuz değerler görüldü. İmleç farkları farklı yakalamalara ait olduğundan faz açısı/PF sonucu olarak kullanılmadı.
- **Karar:** Kod, ADS1115 yapılandırması, V1.6 K(x), PF hesabı ve kalibrasyon katsayıları değiştirilmedi. Bir sonraki tekrarda CH1/CH2 sinyal eşlemesi, prob x1/x10 ayarı, kanal ölçekleri ve yük durumu açıkça kaydedilecek.
- Ayrıntılı kayıt: [FNIRSI SCT / trafo dalga ve yük gözlemleri](GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-FNIRSI-SCT-TRAFO-FAZ-VE-YUK-GOZLEMLERI.md).

## MOD2-GRV002 — Osiloskop / ESP32 sabit yük karşılaştırması (2026-12-02)

- Kullanıcı, FNIRSI osiloskop ile ESP32 + ADS1115 ölçümlerinin aynı sabit ve kararlı yükte karşılaştırılmasını istedi; deney planı ayrı kayıt olarak açıldı.
- UT61E+ uygun düşük gerilim noktasında yardımcı bağımsız ölçüm referansı olarak kullanılabilir.
- İlk deney güvenli, doğrulanmış düşük gerilim/izole sekonder tarafında yapılır. FNIRSI ground bağlantısı ve izolasyon doğrulanmadan şebeke tarafında ölçüm yapılmaz.
- Aynı fiziksel büyüklük ve ölçüm noktası kıyaslanır; Vpp ile Vrms doğrudan karşılaştırılmaz. Ham ESP32 örnekleri, N, pencere, dt/SPS, PGA/MUX, clipping ve hata sayaçları saklanır.
- **Durum:** Yalnız plan kaydedildi; fiziksel deney, derleme veya ölçüm sonucu yok.
- Ayrıntı: [FNIRSI osiloskop + ESP32/ADS1115 sabit yük ölçüm karşılaştırması](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/OSILOSKOP-ESP32-SABIT-YUK-OLCUM-KARSILASTIRMASI-2026-12-02.md).

## MOD2-GRV003 — Deney 2: ZMCT103C ham sensör çıkışı (2026-12-05)

- ZMCT103C entegreli sensör kartının beslemesiz durumda tarif edilen çıkışından UNI-T UT61E+ AC mV ve FNIRSI 2D15P ile ham sinyal gözlemleri raporlandı.
- DMM orta aralık noktaları yaklaşık 97,88–98,35 mV/A; osiloskopta dört noktanın ortalama oranı yaklaşık 98,59 mV/A. 7,80 W ve 10,60 W LED noktaları yaklaşık 94,3 mV/A; düşük akım tekrarı gerekli.
- **Durum:** Ham sensör karakterizasyonu kaydedildi. ESP32/ADS1115 ham ADC okuması, YAML, firmware ve kalibrasyon henüz yapılmadı.
- **Sıradaki adım:** Entegrenin parça numarası/devre işlevi ile ölçüm padlerini doğrula; ADC giriş koşullarını kontrol et; ardından ham ESP32 ADC örneklemesi yap.
- Ayrıntı: [Deney 2 — ZMCT103C ham sensör çıkışı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-ZMCT103C-HAM-SENSOR-OKUMA-DENEY-2.md).

# PREBERO — Güncel durum ve devam noktası

## MOD2-GRV002 — LUT10 geçici akım adayı / 2026-12-03 test planı

- 2026-12-02 22:51 Türkiye saati itibarıyla kullanıcı, History 97/98 sonrası geçici 10 düğümlü LUT adayını ana ölçüme dokunmadan ayrı tanı sensöründe sınama planını onayladı.
- Girdi K(x) öncesi aynı 200 ms pencereden gelen `v_sct_rms`; hesap V1.6 K(x) akımından sonra düzeltme oranı üzerinde doğrusal interpolasyonla yürür. Düğüm aralığı dışında uç oranı tutulur; akım sabitlenmez.
- 30 mA altı LUT çıktısı 0 A; `out_of_range` açık. 30–70 mA ilk düğüm oranıyla hesaplanır ve aralık dışı işaretlenir. Bayrak ayrı HA tanı entity'si olarak yayımlanmalıdır.
- Ana `BERO Irms`, aktif güç ve PF; V1.6 K(x) ve mevcut filtreler korunur. `0.9144` yalnız karşılaştırma koludur; hiçbir yeni katsayı ana sensöre aktarılmaz.
- Test sırası: derleme/entity kontrolü → 100 W akkor → LED düşük akım/PF → mümkünse 1.5 A ve 2.5–3 A → yüksek akım basamakları. Yük değişiminden sonraki ilk 15 saniye kararlı istatistikten çıkarılır.
- Her basamakta BERO K(x), 0.9144 kolu, LUT10 ve PZEM medyanları; hata yüzdesi, saçılım, PZEM güncelleme sayısı, aralık dışı durumu, I²C/ADS timeout sayaçları raporlanır.
- **Durum:** Yalnız test planı kaydedildi. YAML, derleme, yükleme ve fiziksel deney henüz yapılmadı.
- Ayrıntı: [LUT10 ayrı tanı sensörü ve test planı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/LUT10-ADAYI-AYRI-TANI-SENSORU-VE-TEST-PLANI-2026-12-02.md).


## MOD2-GRV002 — Adımlı kod deney serisi güncel durum (2026-12-02)

STEP-01 history (83) tamamlandı: 160 BERO penceresinde 50 Hz-fit medyanı 24,73 W / PF 0,209; komşu örnek medyanı 20,51 W / PF 0,173. Aynı zamandaki tek PZEM örneği 110,6 W / 0,474 A / PF 1,00; PZEM gerilimi ve frekansı unavailable. İki hesap da güç/PF doğrulamasını geçmedi. Katsayı, K(x), gerilim ölçeği veya PF trim değiştirilmedi.

- [Adımlı kod serisi](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/KOD-DENEY-SERISI/README.md)
- [STEP-01 sonucu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/KOD-DENEY-SERISI/STEP-01-AYNI-PENCERE-Iki-HESAP.md)
- **Sıradaki iş:** STEP-02 — sabit yükte PZEM V/I/P/PF kayıtlarının birkaç dakika HA history içinde tekrar ettiğini doğrula. Sonra STEP-03 — ADS1115 V-I dönüşüm zamanlarını tanıla.


## MOD2-GRV002 son uzun deney — 2026-12-02 history (82), sabit 100 W ampul

- Kullanıcı, 0.2/0.3 geçişi boyunca yükün sabit 100 W ampul olduğunu doğruladı. CSV 05:50:00–05:59:16.483; ilk fit sensörü 05:53:03.649.
- Medyanlar: BERO Vrms 234.0089→233.8685 V; PZEM 233.8500→233.7000 V. BERO Irms 0.512136→0.511373 A; PZEM 0.4740→0.4735 A. BERO P 18.7819→21.3024 W; PZEM P 110.8000→110.7000 W. BERO S 119.8254→119.6338 VA; PF 0.157145→0.178060.
- Sabit yük ve PZEM güç/gerilim kararlılığı destekleniyor. BERO P %13.42 yükseldi ama PZEM'in yalnız %19.24'üne ulaştı; yaklaşık 89.4 W düşük. Akımdaki +%8 sapma bu açığı açıklamaz.
- Vraw/Vfit medyanları 0.1646473/0.1646498 V; fit farkı %0.0015. 50 Hz fit gerilim genliğini anlamlı düzeltmiyor.
- Son örnekleme hızı 267.1 çift/s medyan; ~5.34 çift/50 Hz çevrimi, ~133.5 Hz Nyquist. Conversion completion timestamp gerçek aperture merkezi değildir; MUX kanalları eşzamanlı değildir.
- PZEM akım state satırları 5/4, PF state satırı tek kayıttır; `last_changed` satır sayısı gerçek poll sayısı değildir. PZEM PF trendi uzun dönem kanıtlanmış sayılmaz.
- **Karar:** 0.3 aktif güç/PF geçerli değil. `K_RN=1420.4`, MOD2-GRV001 V1.6 K(x) ve PF trimsiz yaklaşım değişmez. Faz/zamanlama ve SCT analog faz davranışı araştırılacak; ZMPT101B ana planı açık kalır.
- **Ham veri ve yorum:** [history82 CSV](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/LOG/RN-SCT-VI-PF-0.3/2026-12-02-HISTORY-82-100W-SABIT-YUK.csv), [birleştirilmiş analiz](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/RAPOR/RN-SCT-VI-PF-0.3/2026-12-02-HISTORY-82-SABIT-100W-ONCESI-SONRASI-ANALIZI.md).


## MOD2-GRV002 en son deney — 2026-12-02 RN-SCT-VI-PF-0.3

- RN130024 + SCT013 deney kolunun sabit 50 Hz sinüs-fit sürümü ESPHome 2026.11.1 ile derlenmiş; firmware build 05:51:26 +0300. ESP32D2 API runtime ilk ölçümü 05:53:04.465; 33 pencere kaydedildi.
- Ortalama sonuç: Vrms 234.012 V, Irms 0.5108 A, P 21.08 W, S 119.55 VA, PF 0.1763; eşleşmiş V-I hızı 266.87 çift/s.
- Vraw 0.1647465 V ve Vfit 0.1647560 V; fark %0.0058. Ortalama FIT_ERR 0.002774 V; maksimum 0.009697 V. Fit kodu çalıştı fakat ham RMS'e göre anlamlı genlik artışı yok.
- I2C_ERR ve TIMEOUT tüm 33 pencerede 0; VALID/I_VALID/PF_VALID=1 tüm pencerelerde. Bu bayraklar PF doğruluğunu kanıtlamaz.
- Aktif güç/PF doğrulanmadı. Logda eşzamanlı PZEM verisi yok; 0.2 ile kontrollü aynı-yük A/B kanıtı yok.
- 50 Hz sabit fit harmonikleri içermez; 267 çift/s akım örnekleme hızı yaklaşık 133 Hz Nyquist verir. `sample_time_us` dönüşüm register okuması sonudur, gerçek ADC aperture merkezi değildir.
- **Karar:** `K_RN=1420.4`, MOD2-GRV001 V1.6 akım modeli ve PF düzeltmesiz yaklaşım korunur. ZMPT101B ana PF planı açık; RN deneyi ayrı kol.
- Kayıtlar: [0.3 YAML](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/KOD/RN-SCT-VI-PF-0.3/esp32d2.yaml), [0.3 ön log](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/LOG/RN-SCT-VI-PF-0.3/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.3-ON-RUNTIME.txt), [0.3 rapor](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/RAPOR/RN-SCT-VI-PF-0.3/2026-12-02-RN-SCT-VI-PF-0.3-SINUS-FIT-ON-RUNTIME-ANALIZI.md).


## MOD2-GRV002 önceki deney — 2026-12-02 RN-SCT-VI-PF-0.2

- RN130024 + SCT013 ayrı deney kolunun Codex `RN-SCT-VI-PF-0.2` YAML kaynağı ve 2026-12-02 ESP32D2 runtime logu depoya işlendi.
- 38 runtime penceresinde ortalama Vrms 233.684 V, Irms 0.5105 A, P 18.108 W, S 119.295 VA, PF 0.1519. I2C hata ve dönüşüm timeout'u 0.
- history (80) için kullanıcı tarafından verilen öncesi/sonrası özetinde Vrms 185.95→233.53 V, PZEM 233.57→233.43 V; ham RN RMS 0.13092→0.16441 V. Gerilim RMS düzeltmesi başarılı.
- Akım 0.512 A'da değişmedi. BERO aktif güç 18.60 W ve PF 0.155; PZEM yaklaşık 110.5 W / PF 1.00. Güç/PF geçerli değil/doğrulanmadı.
- Eşleşmiş V-I hızı yaklaşık 262 çift/s; yaklaşık 5.2 çift/50 Hz çevrimi. Gerçek ADC aperture zamanı ve V-I faz eşlemesi henüz doğrulanmadı.
- **Karar:** `K_RN=1420.4` ve MOD2-GRV001 V1.6 K(x) değiştirilmez. ZMPT101B ana planı açık kalır; RN deneyi ayrı kol olarak sürer.
- Kayıtlar: [kod](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/KOD/RN-SCT-VI-PF-0.2/esp32d2.yaml), [log](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/LOG/RN-SCT-VI-PF-0.2/2026-12-02-ESP32D2-RN-SCT-VI-PF-0.2-RUNTIME.txt), [rapor](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/RAPOR/RN-SCT-VI-PF-0.2/2026-12-02-RN-SCT-VI-PF-0.2-RUNTIME-ANALIZI.md).
- history (80).csv ham dosyası bu oturumda bulunmadığından kullanıcı tarafından paylaşılan özet kaydedildi; CSV bağımsız hesaplaması bekliyor.


## MOD5 son doğrulama — 2026-12-02 DS-0.3B ilk başarılı runtime

- DS-0.3B RN-only kaynak kodu ESPHome 2026.11.1 ile derlenmiş/yüklenmiş ve ESP32D2 üzerinde `esp32d2` kimliğiyle çalışmıştır. Firmware build zamanı logda 05:15:45 +0300; API bağlantısı/handshake 05:16:30 civarıdır.
- 58 ölçüm penceresinin tamamı `VALID=1`, I2C hatası 0'dır. N=68–73 (ortalama 71.07), efektif conversion-register okuma hızı 340.0–361.7 read/s (ortalama 354.58), pencere süresi 200–202 ms.
- Bu, ilk kısa runtime doğrulamasıdır; yaklaşık 11.7 saniyelik kayıt 120 pencere/24 saniye hedefini karşılamaz. Şebeke gerilimi kalibrasyonu, uzun süreli kararlılık ve PZEM karşılaştırması doğrulanmış değildir.
- DS-0.3B sürümünde `START_DT` alanı bulunmaz; pencere içi süre gözlenmiştir, ancak ardışık pencere başlangıç aralığı ayrı telemetry alanıyla doğrulanmamıştır.
- Kod, ham log ve yorumlu rapor: [DS-0.3B runtime raporu](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/RAPOR/DS-0.3B/2026-12-02-DS-0.3B-RN-ONLY-RUNTIME-RAPORU.md).
- **Sonraki adım:** aynı yük koşulunda en az 120 pencere kaydı al; koşulu (yüksüz/sabit yük) açıkça etiketle ve PZEM yayınlarını zaman damgasıyla karşılaştırma için sakla. DS-0.3A ayrı sürüm olarak korunur.

> Bu dosya PREBERO için tek güncel çalışma noktasıdır. Oturuma yeniden başlarken önce burayı oku; ayrıntılı deney verilerini ilgili görev veya donanım kaydından aç. Bu dosyada yalnızca son karar, mevcut aşama, kısa geçmiş ve bir sonraki somut adım tutulur.

## MOD5 güncel sonuç — 2026-12-02 DS-0.2 / DS-0.3B karşılaştırması

- `history (78).csv` saniyelik BERO ortalamalarıyla incelendi. BERO 1 s özet std sapması **2.097 V → 0.662 V** (yaklaşık %68.4 azalma); ortalama **234.686 V → 234.271 V**.
- PZEM ortalaması **234.613 V → 234.217 V**. İki dönemde de BERO/PZEM ortalamaları yakındır; PZEM mutlak ground truth değildir.
- Efektif register okuma hızı medyanı **238.05 → 354.57 read/s**; pencere başına örnek sayısı medyanı **48 → 71**.
- DS-0.3B döneminde son 5 pencere medyanı std sapması 0.702 V, son 25 pencere medyanı std sapması 0.328 V. Ham 200 ms değer, 5/25 medyanlar ve PZEM aynı zaman ekseninde ayrı izlenecek.
- Tek pencere okuma aralığı maksimumu **47 ms** görüldü; her register okumasının yeni ADC dönüşümü olduğu varsayılmayacak. PZEM state update medyan aralığı yaklaşık 5.0 s; iç ortalama penceresi bu veriden çıkarılamaz.
- Ayrıntı: [history (78) DS-0.2/DS-0.3B karşılaştırma raporu](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/RAPOR/DS-0.3B/2026-12-02-HISTORY-78-1S-ONCESI-SONRASI-ANALIZI.md).

## MOD5 güncel karar — 2026-12-02 R1=33 kΩ denemesi sonrası

- R1=33 kΩ ile FNIRSI ekranından: Vrms=1,71 V (DC bias dâhil), Avg=1,73 V, Vpp=566,67 mV, Vmax=1,97 V, Vmin=1,40 V. Frekans alanında sayısal değer görünmüyor.
- Önceki R1=100 kΩ yakalamasında Vpp=200,00 mV idi; 33 kΩ ile Vpp yaklaşık 2,83 katına çıktı. Gözlenen tepe değerleri 0–3,3 V aralığında; bu yalnız osiloskop ön gözlemidir, ADC doğrulaması değildir.
- 22 kΩ denemesi henüz yapılmadı. Direnç seçimi ölçümle sürdürülecek.
- Sonraki aşama: direnç denemesi tamamlandığında Codex kodunun ADS1115 MUX/PGA yapılandırmasını incele; biaslı birleşik sinyali tek ADS1115 A2–GND üzerinden ham örnekle. Bias GND–ESP32 GND ortak bağlantısı kurulacak. Fiziksel ADC bağlantısı henüz yapılmadı.
- Ayrıntı: [RN130024 analog ön uç breadboard ve bias gözlemi](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/DENEYLER/2026-12-01-RN130024-ON-UC-BREADBOARD-VE-BIAS-GOZLEMI.md), §10.

## MOD5 güncel karar — 2026-11-30

- **Aktif yeni ürün kolu:** [MOD5-GRV001 — BERO Enerji Ölçer](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/GOREV.md); mimari [V1.0](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/MIMARI-V1.0.md) olarak depoya işlendi.
- **Gerilim algılama başlangıcı:** Fiziksel etiket fotoğrafında EL-KOM RN130024, 2 VA, primer 230 VAC ve sekonder 0–12 VAC okunmuştur. Önceki ürün sayfasındaki RN130424 / 20 VA bilgisi fiziksel etiketle uyuşmuyor; mimari ve deney kayıtları RN130024 / 2 VA olarak güncellendi. Pin eşlemesi ayrıca doğrulanacak.
- **Akım algılama:** SCT013-030 (30 A / 1 V) sonraki kanaldır; ilk aşamada gerilim yolu doğrulanır.
- **Ek deney kolu:** FNIRSI 2D15P ile osiloskop kullanımı ve RN130024 gerilim + SCT013 akım dalgalarının iki kanalda gözlemi için ayrı deney planı açıldı. Bu, ilk firmware ölçüm sırasını değiştirmez. İlk hedef kararlı dalga görüntüsü; osiloskopta faz gözlemi tek başına True PF değildir. İki kanal bağlantısı öncesi ortak ground/izolasyon güvenliği doğrulanacak.
- **Geliştirme:** önce ekransız ESP32-P4; PREBERO'da Wi-Fi/Home Assistant. BERO saha haberleşmesi RS485 olarak ayrıdır. 7 inç ekranlı P4 ileriki UI aşamasıdır.
- **Durum:** Mimari kararı kaydedildi; donanım doğrulaması, mevcut Codex kod incelemesi, firmware ve fiziksel test henüz yapılmadı.
- **ZMPT101B kararı (2026-11-30):** MOD5'in ilk Vrms yolunda ZMPT101B kullanılmayacak. Osiloskopta tekrarlayan pozitif darbeler ve kararlı biçimde doğrulanamayan otomatik frekans/RMS okumaları nedeniyle çıkış henüz güvenilir şekilde karakterize edilemedi; modül arızalı ilan edilmedi. İlk yol RN130024 sekonderi + analog ölçekleme/koruma + mevcut breadboard biası + ADC olacaktır. Ayrıntı: [ZMPT101B çıkış gözlemi ve RN gerilim yolu kararı](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/DENEYLER/2026-11-30-ZMPT101B-CIKIS-GOZLEMI-VE-RN-GERILIM-YOLU-KARARI.md). MOD2-GRV002 içindeki ZMPT/PF araştırması açık ve ayrı kalır.
- **Önceki MOD2-GRV002:** ZMPT101B gerilim/genlik çalışması açık kalır ve kendi görevinde devam eder; MOD5 mimarisi onu tamamlanmış saymaz veya üzerine yazmaz.

## Güncel durum — 2026-11-30 ek kayıt

- **MOD5 osiloskop deney kolu:** [FNIRSI iki kanallı osiloskop deney planı V1.0](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/DENEY-PLANI-OSILOSKOP-V1.0.md) eklendi. Sıra: CH1 yalnız trafo sekonderi ve trigger ayarı; ardından SCT013 tek başına; güvenlik doğrulamasından sonra CH1 gerilim + CH2 akım. Amaç osiloskop öğrenimi, dalga kararlılığı ve yük/faz davranışı gözlemidir. Fiziksel ölçüm henüz yapılmadı.
- **Trafo kimliği düzeltmesi:** Etiket fotoğrafında EL-KOM RN130024, 2 VA, 230 VAC primer, 0–12 VAC sekonder okunuyor. Fiziksel etiket, önceki RN130424/20 VA web başlığı bilgisinin yerine geçti. Bağlantı pinleri henüz doğrulanmadı.

## MOD5 ek deney gözlemi — 2026-12-01

- FNIRSI 2D15P ile ZMPT101B doğrudan çıkışında yük altında yaklaşık 50 Hz sinüzoidal dalga gözlendi. 57 W notlu yakalamalarda yaklaşık 28–28.7 mVpp / 9.7–10.0 mVrms; 157 W notlu yakalamalarda yaklaşık 76–76.7 mVpp / 27.3 mVrms; boşta yaklaşık 6.33 mVpp / 0.47 mVrms ekran değerleri okundu. 100 W notlu yakalamada otomatik frekans 50.226 Hz gösterdi; kullanıcı bu yükte frekans göstergesinin daha oynak olduğunu bildirdi. Bunlar fotoğraftan okunan ön gözlemlerdir, kalibrasyon verisi değildir.
- Önceki MOD5 ZMPT değerlendirmesi güncellendi: yük altında 50 Hz dalga gözlenebildi; ancak ZMPT'nin MOD5 ilk gerilim yolu olarak seçilmesi kararı henüz değiştirilmedi. Modül arızalı ilan edilmedi. ADS1115/MCP başarısızlığının frekans kararsızlığından kaynaklandığı kanıtlanmış değildir.
- Ayrıntı: [2026-12-01 ZMPT101B yük altında frekans ve çıkış gözlemi](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/DENEYLER/2026-12-01-ZMPT101B-YUK-ALTINDA-FREKANS-VE-CIKIS-GOZLEMI.md).
- Sonraki testte aynı osiloskop/prob/trigger ayarları korunarak boşta ve yük kademeleri tekrarlanmalı; ADC ham örnekleri, gerçek Δt, örnek sayısı ve RMS sonucu ayrıca kaydedilmelidir.

## Güncel durum — 2026-11-28

- **Ölçüm altyapısı kararı:** Sensör doğrulama sırası ve cihaz görevleri [Ölçüm Altyapısı Stratejisi V1.0](OLCUM-ALTYAPISI/OLCUM-STRATEJISI-V1.0.md) içinde sabitlendi. Önce sensörün ham çıkışı bağımsız DMM ile tanınacak; sonra dalga biçimi, ADC ve yazılım doğrulanacak.
- **Satın alma:** Tek planlanan yeni ölçüm cihazı UNI-T UT61E+ sipariş edildi (28.11.2026); teslim ve cihaz kontrolü bekleniyor. AD9833, AD9850, FYE050 veya XR2206 için şu aşamada yeni satın alma yapılmayacak. Mevcut FNIRSI 2D15P DDS, SG-002 DC simülatörü ve SANEC sinyal jeneratörü/lojik analizör mevcut görevleri için kullanılacak; doğrulanmayan işlevler deney öncesi teyit edilecek.

- **Aktif modül/görev:** Modül 2 / MOD2-GRV002 — BERO için pratik PF ölçümü ve PF etkili akım düzeltmesi.

- **Kod inceleme kaydı (2026-11-28):** V1.6-DIAG1 YAML'ının amacı, donanımı, bağlantıları, veri akışı, eşikleri ve beklenen çıktısı; TEST4 adayının girdi kaynağı, formülleri, metodolojik sorunu ve uygulanmama kararı ayrı belgede açıklandı: [MOD2-GRV002 Kod İncelemesi ve Uygulama Kararları](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/KOD-INCELEME-VE-UYGULAMA-KARARLARI-2026-11-28.md). TEST4 çalışan YAML değildir; derlenmiş/yüklenmiş gibi kaydedilmedi.\n- **Yeni LED verisi (2026-11-28):** history (50) tek 8.5 W LED ve history (51) tek/çift LED özetleri kullanıcı tarafından aktarıldı. history (51) özetinde PZEM PF medyanı 0.660 → 0.730, PZEM/ESP SCT akım oranı 0.4959 → 0.5990 değişiyor. Ham CSV aktarımda bulunmadığından bu sonuçlar ön/ikincil kaynak statüsündedir. Ayrıntı ve TEST4 kod değerlendirmesi: [ZMPT/ADS1115 ve LED PF ön sonuçları](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/ZMPT-ADS-A3-LED-PF-ARA-SONUC-2026-11-28.md). Sohbette önerilen TEST4 kodu uygulanmadı; akımdan türetilen pf_est gerçek PF değildir ve çift LED noktasında tutarsızdır.
- **V1.6 zamanlama teşhisi (2026-11-29):** `history (70).csv`, 01:04 Türkiye saati yeni kod başlangıcı kabul edilerek yeniden analiz edildi. 192 ölçüm penceresinde pencere medyanı 201.12 ms, eşleşmiş örnek hızı medyanı 462.14 SPS, akım örnek aralığı medyanı 2163.52 µs ve V-I eşleme oranı medyanı 0.50099 bulundu. RMS değerleri değişmeye devam etti; bu kayıt değişimin nedenini belirlemiyor ve PF doğruluğunda iyileşme kanıtlamıyor. V1.6 yalnız zamanlama teşhis sürümü olarak kalır; gerçek ADC örnekleme anı doğrudan ölçülmüş değildir. Ayrıntı: [V1.6 zamanlama teşhisi / history (70) — 2026-11-29](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/V1-6-ZAMANLAMA-TESHISI-HISTORY-70-2026-11-29.md).

- **Ana PF deney planı:** [MOD2-GRV002 — PF-DENEY-PLANI-V1.0](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/PF-DENEY-PLANI-V1.0.md) artık tek uygulama sırasıdır: ZMPT gerilim ölçeğini PZEM'e yaklaştır, PF≈1 SCT kalibrasyonunu koru, 1/2/3 LED → vantilatör → telefon şarjı → dimmerli akkor yükleri dene; PZEM kararlılığı ve veri kalite etiketlerini uygula. BERO bağımsız PF hesabı için ham zaman eşlemeli v[n]/i[n] ve ADC yeterliliği ayrıca doğrulanacak.
- **MOD2-GRV001:** Kapalı. V1.6 EXP/K(x) modeli ve YAML korunur.
- **Kullanıcının seçtiği yöntem:** Önce güvenli kart kontrolü ve sabit dirençli yükte ZMPT101B gerilim RMS ölçeğini trimpotla PZEM'e yaklaştır; ardından gerçek yüklerde 1/2/3 LED, vantilatör ve telefon şarjını, son olarak ayrı kontrollü deneyde dimmerli akkoru incele. PZEM PF karşılaştırma etiketidir; BERO'nun bağımsız PF hesabı ham zaman eşlemeli gerilim-akım örnekleri ve yeterli ADC örneklemesi gerektirir.

- **SCT/PF deney kararı (2026-11-28):** Kullanıcı, SCT013 akım kalibrasyonunun PF≈1 koşulunda daha önce başarıldığını teyit etti; bu kalibrasyon ve MOD2-GRV001 V1.6 korunacak, PF<1 deneyinde baştan ayarlanmayacak. ZMPT101B trimpotu yalnız gerilim RMS ölçeğini PZEM'e yaklaştıracak; PF çalışma noktası dimmerle seçilecek (ör. PZEM PF≈0,50) ve dimmer sabitlenecek. PF, yalnızca gerilim/akım RMS değerlerinden değil, zaman eşlemeli örneklerle (P=\operatorname{mean}(v[n]i[n])) ve (PF=P/(V_{RMS}I_{RMS})) hesabından üretilecek. SCT hatası yalnız sabit doğrusal genlik kazancıysa bu kazanç PF oranında sadeleşebilir; faz/frekans hatası, dalga bozulması, kırpılma, ofset/gürültü veya örnekleme zaman farkı PF'yi de bozabilir. Bu karar deney planıdır; henüz doğrulanmış PF sonucu/fonksiyon yoktur. Ayrıntı: [MOD2-GRV002 §16](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).


- **PF deney matrisi güncellemesi (2026-11-28):** Düzeltme yalnız PF'ye bağlanmayacak; PF, I_RMS, I_peak/crest factor, yük tipi/dalga biçimi ve örnekleme kimliği ayrı kaydedilecek. Dimmerli 100 W ve 8,5 W LED tarihsel verileri farklı, birbirine karıştırılmayacak çalışma koşullarıdır. PZEM-REF-WROOM-01 5 saniyelik yayın yaptığı için yük/dimmer geçişinden sonra kararlı plato beklenip aynı zaman sınırlarında pencere özeti karşılaştırılacak. Kritik sınır: mevcut ADS1115 ct_clamp kayıtları 200 ms RMS / 1 s yayın değeridir; ham v[n], i[n] örnek dizisi değildir. ADS1115 860 SPS ve MUX nedeniyle iki kanalı eşzamanlı örneklemez; gerçek PF/harmonik hesabından önce ham örnek hızı ve Δt ölçülmelidir. Detay: [MOD2-GRV002 §17](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).

- **PF ve akım düzeltmesi:** Modül 2 masaüstü platformuyla çamaşır makinesi gerçek yükünde alınan kaydın sonraki değerlendirmesinde akım sapmasının PF koşullarıyla ilişkili olduğu kullanıcı tarafından teyit edildi. Önce sabit yük/dimmer/PZEM karşılaştırmalarından pratik bir PF okuma ve akım düzeltme eğrisi, EXP/K(x) geliştirme yaklaşımına benzer biçimde aranacak. BERO'nun kendi SCT+gerilim sensörü PF'si girdiye dönüşecek. Kolay deney yeterli olmazsa daha ayrıntılı faz/zamanlama yöntemlerine geçilecek. V1.6'ya dokunulmaz; yeni model MOD2-GRV002'de tutulur.
- **PZEM:** Geliştirme/karşılaştırma referansıdır; mutlak doğru kabul edilmez ve son BERO hattı için zorunlu değildir.
- **Araştırma notları:** Diğer yapay zekâların karşılaştırmalı özeti, metodoloji ve dış kaynak incelemeleri isteğe bağlı başvurudur. Güncel deney sırasının yerine geçmez.
- **Kanıt durumu:** Bu yeni yöntem için fiziksel deney, PF katsayısı ve firmware doğrulaması henüz yoktur.


- **Deney logu pratik alanları (2026-11-28):** Her veri bloğunda `window_status=settling/steady/invalid`, yük değişim zamanı, PZEM yayın zamanı, gerçek ölçüm penceresi başlangıç/bitişi ve süresi, `ct_clamp_sample_duration_ms=200`, `ct_clamp_update_interval_ms=1000` ve logdan elde edilebiliyorsa gerçek kaynak örnek sayısı/efektif SPS ayrı tutulacak. ESPHome ct_clamp, her güncellemede bir 200 ms örnekleme fazı yürütür; 1 s update_interval saniyede beş adet 200 ms pencerenin birleştirildiği anlamına gelmez. PZEM'in 5 s yayın aralığı için geçişler `settling` olarak işaretlenir; önceden belirlenen ardışık yayın kararlılığı sağlanınca `steady` olur. Ayrıntı: [MOD2-GRV002 §17.6](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).


- **Veri kanıtı / ham kayıt ilkesi (2026-11-28):** `settling/steady/invalid` etiketleri geçiş, kararlı ve bozuk kayıtları ayırır; geçiş verisi silinmez. Zaman damgaları PZEM yayın zamanı ile BERO 200 ms ölçüm penceresinin ilişkisini incelemek içindir; PZEM'in iç ortalama penceresini kanıtlamaz. Gerçek kaynak örnek sayısı ve efektif SPS yalnız logdan alınır; yoksa tahmin edilmez. Ham ADS/PZEM kayıtları değişmeden saklanır; pencere seçimi, filtre, katsayı ve grafikler ayrı analiz çıktısında tutulur. Böylece aynı ham kayıt V1.6 ve PF araştırmasında farklı hipotezlerle yeniden incelenebilir; V1.6 kendi başına değiştirilmez. Detay: [MOD2-GRV002 §17.7](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).


- **Gerçek hayat PF yükleri (2026-11-28):** İlk ek deney serisi eldeki üç LED ampulle 1/2/3 ampul basamaklarıdır; her kademede PZEM kararlılığı yeniden beklenip V/I/P/PF ayrı kaydedilecek. Ampuller aynı model değilse model ve watt bilgileri tek tek etiketlenecek, kombinasyonlar aynı yük kabul edilmeyecek. Sonra vantilatörün sabit hız kademeleri; telefon şarjı ise uzun kararlı kalması beklenmeyen dinamik yük olarak incelenecek. Veri durumu settling/steady/dynamic/invalid olarak ayrılacak. Ayrıntı: [MOD2-GRV002 §17.8](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).


- **LED basamak deneyi uygulaması (2026-11-28):** Tek LED → iki LED → üç LED adımında her yük ekleme anı `load_change_timestamp` ile kaydedilecek; önceki pencere kapatılıp PZEM'in yeni değerleri kararlı hale gelene kadar `settling`, kararlılık şartı sağlanınca yeni `window_id` altında `steady` kullanılacak. Aynı model ampuller sürücü ailesini büyük ölçüde sabit tutar, ancak PF/crest factor/dalga biçiminin değişmeyeceği varsayılmaz; her basamakta ölçülür. Ayrıntı: [MOD2-GRV002 §17.9](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md).

## Bağımsız depo denetimi — 2026-11-28

Copilot raporu bağımsız olarak doğrulandı; mimari/modül sınırları ve GRV001/GRV002 ayrımı tutarlı bulundu. YAML bütünlük denetiminde geçerli YAML merge override kullanımını yanlışlıkla reddedebilen bir kusur tespit edildi ve düzeltildi. Beş regresyon testi eklendi; GitHub Actions artık bu testleri de çalıştırır. Run #32 başarılıdır: 5/5 test geçti; 146 Markdown dosyası, 158 göreli bağlantı ve 16 YAML dosyası kontrol edildi. Ancak Run #32, kod inceleme belgesi eklenmeden önceki `53442fe...` commit'ini doğrulamıştır. Sonradan eklenen kod inceleme ve doğrulama belgeleri henüz CI'dan geçmemiştir. Ayrıntı: [BERO bağımsız denetim raporu](../docs/decisions/BERO-BAGIMSIZ-DENETIM-2026-11-28.md). [Run #32 gerçek logu ve kapsam yorumu](../docs/verification/2026-11-28-MOD2-GRV002-CODE-REVIEW-RUN-32.md).

Ham veri notu: GRV001 görevinde kaynak gösterilen bazı özgün `history (*.csv)` dosyaları GitHub'da yoktur. `history (39)(1).csv`, `history (41)(1).csv` ve `history (42).csv` ChatGPT Library'de bulundu; GitHub herkese açık olduğundan bu ev kullanım zaman serileri kullanıcı onayı olmadan yüklenmedi. Eski `history (9)/(10)/(25)/(27)/(28)/(30).csv` kaynakları mevcut Library CSV listesinde bulunamadı.

## MOD5 — bir sonraki somut adım (2026-12-01)

Yarın mevcut breadboard bias devresinin fotoğrafını/bağlantılarını incele; RN130024 primer/sekonder pinlerini doğrula; güvenli ve kapalı test düzeninde sekonderin boşta ve kontrollü yük altındaki gerçek gerilimini ölç. Bu ölçümler gelmeden direnç bölücü değerini kesinleştirme. Mevcut bias devresini yeniden kurma; seviyesini ve bağlantı noktasını doğrula. Trafo sekonderini ADS1115'e doğrudan bağlama. Ayrıntılı sıra: [MOD5 ZMPT/RN karar ve deney kaydı](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/DENEYLER/2026-11-30-ZMPT101B-CIKIS-GOZLEMI-VE-RN-GERILIM-YOLU-KARARI.md).

## Bir sonraki somut adım

Ana uygulama kaynağı [MOD2-GRV002 PF Deney Planı V1.0](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/PF-DENEY-PLANI-V1.0.md).

ZMPT101B + ADS1115 A3_GND gerilim ölçeği için K=644.8 ile PZEM'e yakın sonuç history (48)/(49) özetlerinde raporlanmıştır; bu ayar şimdilik korunur. Yeni şebeke deneyi öncesinde ZMPT kartının PCB/pin/besleme/OUT ve kapalı test düzeneği güvenliği fiziksel olarak kontrol edilmelidir. SCT013-030'un ham çıkışını FNIRSI 2D15P DMM ile kısa doğrudan ön gözlemden geçir; 0,05 A için hedef yaklaşık 1,67 mV RMS sinyalin görünürlüğü/kararlılığıdır. Güvenlik kapısı tamamlanmadan yeni şebeke deneyi yapma.

İlk LED serisinde tek ve çift LED özetleri raporlandı; üçüncü LED basamağı, vantilatör ve telefon şarjı sıradadır. Son olarak dimmerli akkor ayrı kontrollü deney olarak ele alınacaktır. Ham CSV sağlanırsa history (49)/(51) özetleri yeniden hesaplanacaktır. Her değişimde settling/steady/dynamic/invalid etiketlerini uygula; ham kayıtları koru. UT61E+ siparişi teslim edilip cihaz kontrolü yapılınca envanter durumu güncellenecek.

## Modül gelişim hikâyesi ve mevcut aşamalar

### Modül 1 – Ölçüm Destek ve Referans Birimleri

Modül 1, Modül 2 masaüstü deney platformunun kullandığı iki ayrı destek/referans birimini kapsayan üst gruptur. Tek bir birleşik fiziksel cihaz değildir. Genel indeks: [Modül 1 destek ve referans birimleri](MODUL-1-DESTEK-REFERANS/README.md).

#### Modül 1A – Bias Ünitesi

Önceki projeden devralınan fiziksel bias kaynağıdır. Kapalı kutu ve soketli bağlantılarla fiziksel imalatı tamamlanmıştır. Bu durum biasın işlevini, şebeke karakterini doğru aktardığını, galvanik izolasyonu veya elektriksel güvenliği kanıtlamaz. Ayrıntı: [hedefler](MODUL-1-BIAS-TRAFOSU/HEDEFLER.md), [imalat kaydı](MODUL-1-BIAS-TRAFOSU/IMALAT/IMALAT.md), [tarihçe](MODUL-1-BIAS-TRAFOSU/TARIHCE.md).

#### Modül 1B – PZEM Dış Referans Ünitesi

PZEM-004T V3.0 ve ESP32-WROOM yayıncısından oluşan dış karşılaştırma birimidir. Geçici fiziksel işlev etiketi **PZEM-REF-WROOM-01**'dir. Eski firmware adı `bero-modul3-wroom` tarihsel yazılım adıdır; güncel PREBERO Modül 3 ile aynı kimlik değildir. Modül 2 deneylerinde V/I/P/PF karşılaştırma ve etiket kaynağı olarak kullanılır; kalibrasyon standardı veya mutlak ground truth değildir. Ayrıntı: [Modül 1B kaydı](MODUL-1-DESTEK-REFERANS/MODUL-1B-PZEM-REFERANS.md).

### Modül 2 – Masaüstü Geliştirme Laboratuvarı

**Modül 2 kalıcı ve genel amaçlı geliştirme/deney alanıdır.** Yalnızca akım testlerine ayrılmış değildir. Yeni sensör, ADC, ölçüm yöntemi, PF/ZMPT, haberleşme (UART/RS485/Modbus), ESP32 yazılımı ve ev gözlem sistemi alt çözümleri burada geliştirilebilir. Bir çalışma tamamlanıp ürünleşse bile Modül 2 yeni hedeflerle yaşamaya devam eder.

**Şu anki geliştirme kolları:**
- **Çamaşır makinesi:** Modül 3 ürününün ölçüm ve algılama altyapısı şu anda masaüstü Modül 2'de geliştiriliyor. Eski MOD3-AKM001 görev kimliği ve raporu tarihsel adlarıyla korunur; bu kayıt Modül 3 ürününün tamamlandığını veya imal edildiğini göstermez.
- **Bulaşık makinesi:** Nihai ürün hedefi Modül 4 olarak tanımlanmıştır. Ön geliştirme Modül 2 içindeki ayrı çalışma alanında yürür; Modül 4'te fiziksel imalat, aktif görev ve saha kabulü henüz başlamamıştır.
- **Genel ölçüm/PF araştırmaları:** MOD2-GRV001 kapalıdır; V1.6 ve kanıtları korunur. MOD2-GRV002 PF ve akım düzeltme araştırması aktif çalışma koludur.

**Çalışma ve kayıt standardı:** Modül 2 altında her bağımsız hedefin ayrı çalışma alanı/görev kimliği bulunur. Her kod dosyası kendi başlığında amacını, modül/görev/sürüm/test durumunu, gerçek donanım bağlantılarını ve beklenen davranışı açıklar. Her test raporu da hedefi, test edilen kod sürümünü, donanım/bağlantı düzenini, yöntemi, gözlenen sonucu, log/veri kaynaklarını, yorumunu, sınırlamaları ve kararı belirtir. Başarılı/başarısız/sonuçsuz denemelerin tümü korunur; doğrulanmamış sonuç doğrulanmış diye yazılmaz.

**Klasör geçişi tamamlandı (2026-11-28):** Modül 2'nin 89 dosyalık deney arşivi, görevleri, kod sürümleri, logları, CSV verileri, raporları, görselleri, imalat kaydı ve tarihçesi `MODUL-2-MASAUSTU-GELISTIRME/` altına taşındı. Görev kimlikleri, sürüm numaraları ve tarihsel dosya adları korundu; depo içindeki eski yol referansları güncellendi.

Ayrıntılar: [mevcut Modül 2 hedefleri](MODUL-2-MASAUSTU-GELISTIRME/HEDEFLER.md), [tarihçe](MODUL-2-MASAUSTU-GELISTIRME/TARIHCE.md), [MOD2-GRV002 PF deney planı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/PF-DENEY-PLANI-V1.0.md).

### Modül 3 – Çamaşır Makinesi

**GELİŞTİRME AŞAMASINDA — ÜRÜN YAŞAMINA AÇILMADI.**

Modül 3'ün ürün hedefi çamaşır makinesinin elektriksel davranışını; olgunlaşması halinde ses ve titreşim kanallarıyla birlikte izleyerek program/aşama tespiti ve bildirim üretmektir. Ürün şu anda Masaüstü Modül 2 geliştirme laboratuvarında geliştiriliyor. Modül 3 henüz tamamlanmış, bütünleşik veya sahada kullanıma alınmış ürün değildir.

Modül 2'deki geliştirme tamamlandığında kod sürümleri, ham veri kaynakları, loglar, başarılı/başarısız deneyler, yorumlar ve teknik kararlar derlenerek ayrı bir Modül 3 Gelişim Raporu hazırlanacak. Rapor, kaynak deneylere ve özgün dosya yollarına bağlantı verecek; tarihsel kayıtlar taşınarak veya yeniden numaralandırılarak bozulmayacak. Modül 3 ancak kabul kriterleri ve gerçek test sonuçları gözden geçirilip onaylandıktan sonra ürün/saha yaşamına açılacak. Sonraki saha sürümleri, saha testleri ve ürün raporları Modül 3'ün kendi yapısında tutulacak.

Eski MOD3-AKM001 adı, o tarihte kullanılan görev kimliği olarak aynen korunur. Bu görevin gerçek kapsamı ve teknik sahipliği Modül 2 geliştirme geçmişiyle birlikte okunmalıdır; eski kimlik geriye dönük yeniden yazılmaz. Ayrıntılar: [Modül 3 hedefleri](MODUL-3-CAMASIR-MAKINESI/HEDEFLER.md), [tarihçe](MODUL-3-CAMASIR-MAKINESI/TARIHCE.md), [tarihsel görev](MODUL-3-CAMASIR-MAKINESI/GOREVLER/MOD3-AKM001/GOREV.md).

### Modül 4 – Bulaşık Makinesi (ürün hedefi tanımlı; ürünleştirme bekliyor)

Bulaşık makinesi Modül 4 ürün hedefidir; ön geliştirme şu anda Modül 2 altında ayrı bir çalışma kolunda yürütülür. Modül 4'te fiziksel imalat, aktif ürün görevi veya saha doğrulaması henüz başlamamıştır. Ön geliştirme alanı: [Modül 2 / Bulaşık Makinesi](MODUL-2-MASAUSTU-GELISTIRME/CALISMA-ALANLARI/BULASIK-MAKINESI/README.md). Önceden hazırlanmış Modül 4 taslak dokümanları tarihsel tasarım girdisi olarak korunur; aktif ürün durumu anlamına gelmez.

### Modül 5 — Ana pano

Ana pano izleme modülü bekliyor; görev ve saha çalışması henüz açılmadı. Amaç ve modül geçmişi netleştikçe kayıtlar [Modül 5 klasörüne](MODUL-5-ANA-PANO/HEDEFLER.md) eklenecek.

## Bilginin modüller arasında ilerlemesi

Sensör tecrübesi ve tekrar kullanılabilir küçük kodlar sensörün DONANIM kaydında tutulur. Deney, kanıt ve olgunlaşma aktif PREBERO görevi içinde ilerler. Olgunlaşan sonuç uygun nihai modüle aktarılır ve kaynak kaydına bağlantı verilir. Fiziksel modül devreden çıksa veya imha edilse bile modülün amacı ve geçmiş kayıtları korunur; fiziksel durum ENVANTER'de güncellenir. Bu çalışma düzeninin kalıcı kuralı [ana README’de](../README.md) açıklanır.

## Kısa geçmiş

- **2026-11-21:** Biaslı/biassız SCT karşılaştırmaları Modül 2 masaüstü platformunda yapıldı. Biaslı kolun ortalama ölçüme etkisi yaklaşık 0,47 A noktasında gözlendi; genel veri kalitesi kazancı ek karmaşıklığı haklı çıkarmadığından basit biassız yol tercih edildi.
- **2026-11-22:** MOD2-GRV001 için V1.6 tek fonksiyonlu EXP/K(x) modeli kabul edildi. Aynı dönemde çamaşır makinesi gerçek yük kaydı da Modül 2 altyapı doğrulaması olarak üretildi; eski MOD3-AKM001 bağlantısı tarihsel iz için korundu.
- **2026-11-24:** PF ve PF etkili akım araştırması için MOD2-GRV002 açıldı.
- **2026-11-27:** Kullanıcı, pratik ZMPT trimpot + PZEM gerilim karşılaştırmasıyla başlayıp SCT013/PF denemesine ve yeni akım düzeltme adayına ilerleme sırasını seçti. Henüz deney yapılmadı.
- **2026-11-28:** Kullanıcı, çamaşır makinesi kaydındaki PF/akım ilişkisini teyit etti ve hobi projesi için önce basit, sabit yükle yapılabilir deneylerden EXP/K(x) benzeri PF etkili f(X) aramayı; işe yaramazsa daha ayrıntılı yönteme geçmeyi seçti.
- **2026-11-28:** Donanım kimlikleri ayrıştırıldı: eski imha edilmiş fiziksel Modül 2 ile aktif masaüstü MOD2-BENCH-01 aynı şey değildir; PZEM yayımlayan WROOM ESP'nin de eski `bero-modul3-wroom` firmware adı kalırken bağımsız PZEM-REF-WROOM-01 varlığı olarak yaşadığı kullanıcı tarafından teyit edildi.
- **2026-11-28:** PF/ZMPT adımlarından önce sensör çıkışını bağımsız gözleme kararı alındı. FNIRSI 2D15P DMM ile SCT013-030'un 0,05 A karşılığı yaklaşık 1,67 mV RMS çıkışının okunabilirliği denenecek. Bu bir deney planıdır; fiziksel ölçüm veya sonuç henüz yoktur.

Modül 2 yeni indeks: [MODUL-2-MASAUSTU-GELISTIRME](MODUL-2-MASAUSTU-GELISTIRME/README.md). Ayrıntılı teknik geçmiş ve aktif PF çalışması yeni laboratuvar klasöründe: Modül 2 [TARIHCE.md](MODUL-2-MASAUSTU-GELISTIRME/TARIHCE.md), MOD2-GRV002 [görev kaydı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/GOREV.md). Eski klasör yolu kaldırılmış; görev kimlikleri ve tarihsel dosya adları korunarak yeni klasör yapısına taşınmıştır. Oturum sonunda önce ilgili tarihçe/görev kanıtını, sonra bu dosyadaki güncel durum ve sıradaki adımı yenile.


## Depo bakım denetimi — 2026-11-28

- Ana klasör mimarisi korundu; MOD2-GRV001 V1.0–V1.6 kodlarına ve MOD2-GRV002 deney planına dokunulmadı.
- Ortak YAML başlık şablonu yeni sürümlerde fiziksel ESP envanter kimliği ve sabit ESPHome cihaz adını zorunlu alan olarak içerir. Tarihsel YAML'lar geriye dönük değiştirilmez.
- Modül 3/4 yazılım ve yaşam döngüsü ifadeleri, mevcut depo içeriğiyle tutarlı hale getirildi. Modül 4 ürün hedefidir; fiziksel ürünleştirme ve saha kabulü henüz başlamamıştır.
- Modül 2 imalat dosyasında ADS1115 No.1 ilk deney taslağı ile No.10 referans ölçüm zinciri ayrıştırıldı.
- GRV001 eski kök klasörlerinin tarihsel kanıt olduğu ve yeni sürüm kanıtlarının sürüm klasörlerinde tutulacağı belgelendi.
- V1.6 ham CSV arşiv dosyası doğrulandı: MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV001/VERI/V1.6/kalibre-yeni-formul-karma-2026-11-22.csv — 1.793 veri satırı.
- SSR Faz A kaydındaki bulunmayan PZEM UDP alıcı raporu bağlantısı kaldırıldı; ham alıcı logunun depoda bulunmadığı açıkça kaydedildi.
- GitHub Actions Run #32 başarılıdır: 146 Markdown dosyası, 158 göreli bağlantı ve 16 YAML dosyası kontrol edildi; 5/5 YAML loader regresyon testi geçti. Run #32'nin doğruladığı commit, bu son kod inceleme belgelerinden öncedir; mevcut HEAD için yeni CI sonucu beklenir. Ayrıntı: [MOD2-GRV002 Run #32](../docs/verification/2026-11-28-MOD2-GRV002-CODE-REVIEW-RUN-32.md).

### Depo denetiminde açık kalanlar

1. Run #29 kapsamında depodaki 143 Markdown dosyası ve 157 yerel göreli bağlantı tarandı; kopuk göreli bağlantı bulunmadı. Bu tarama harici web URL'lerinin erişilebilirliğini ve başlık (#anchor) doğruluğunu kapsamaz.
2. GitHub Actions denetimi harici web URL erişimini ve Markdown başlık (#anchor) hedeflerini kontrol etmez.
3. Osiloskop klasör adının Unicode normalizasyonu, Mac üzerinde gerçek clone/pull ve ZIP açma testiyle doğrulanmadı; klasör adı değiştirilmedi.
4. V1.6 raporunda belirtilen konuşma PNG'si ile depodaki JPG'nin aynı görsel olduğu doğrulanmadı.
5. Tarihsel YAML dosyalarının bir kısmında fiziksel ESP envanter kimliği başlıkta yer almıyor. Bu alanlar yeni sürümlerde doldurulacak; geçmişe dönük kimlik uydurulmayacak.
6. CI yalnızca YAML sözdizimini kontrol eder; ESPHome derlemesi, cihaz yüklemesi ve fiziksel donanım testi yapılmadı.

**Aktif teknik çalışma:** MOD2-GRV002 açık. Sohbet aktarımında ZMPT101B + ADS1115 A3_GND gerilim kanalının K=644.8 ile PZEM'e yakın sonuç verdiği; tek/çift LED için ilk düşük-PF akım karşılaştırmalarının alındığı bildirilmiştir. Ham CSV'ler henüz depoda olmadığından istatistikler bağımsız yeniden hesaplanmamıştır. ZMPT kartının fiziksel güvenlik/izolasyon kontrolü, üçüncü LED ve diğer doğal yük deneyleri bekliyor. BERO'nun bağımsız PF hesabı ve PF düzeltme modeli doğrulanmış değildir. TEST4 kod önerisi uygulanmamıştır.


- **2026-11-28 ek ilerleme:** Kullanıcı sohbet aktarımında history (48)/(49) ZMPT ADS A3 gerilim hizalaması ve history (50)/(51) tek/çift LED PF karşılaştırma özetlerini paylaştı. Bunlar [MOD2-GRV002 ön sonuç raporunda](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV002/DENEYLER/ZMPT-ADS-A3-LED-PF-ARA-SONUC-2026-11-28.md) saklandı. Ham CSV dosyaları gelmediği için rapor ikincil kaynak statüsündedir. Sohbetteki TEST4 önerisi akımdan PF türettiği ve çift LED noktasında kendi hesabıyla tutarlı olmadığı için firmware'e alınmadı.


## MOD5 güncel durum — 2026-12-02 DS-0.2 runtime sonrası

- ESP32D2 + ADS1115 0x48 üzerinde RN A2-GND ve SCT A0-A1 iki-kanal runtime döngüsü gözlendi: 238 pencerenin 237'si geçerli, bir pencerede 3 I2C hatası oluştu ve sonraki pencerede toparlandı.
- RN şebeke gerilimi 1420.4 başlangıç katsayısıyla yayımlandı; kullanıcı tarafından iletilen 229 eşleşmeli analizde BERO ortalaması 234.77 V, PZEM ortalaması 234.67 V olarak verildi. Katsayı PZEM verisinden türetildiği için bu yakınlık bağımsız doğruluk kanıtı değildir.
- Aynı özet BERO'nun 200 ms pencere değerlerinde 2.33 V, PZEM'in daha seyrek/ortalama yayınında 0.34 V standart sapma verdi. Bu fark tek başına BERO donanım kararsızlığı olarak yorumlanmayacak; PZEM zaman ortalaması ve BERO pencere ölçümü farklı davranışları gösteriyor olabilir.
- SCT kanalı sabit yük eklendikten sonra iki sıfır-olmayan RMS seviyesi üretti; mevcut V1.6 akım çıkışları yaklaşık 0.510 A ve 0.776 A'dır. Aynı yük dönemine ait PZEM akımı olmadığı için akım kalibrasyonu yapılmadı.
- **Yeni öncelik:** DS-0.3A RN-only ölçüm, kararsızlık aramak için değil, tek kanal çalışınca elde edilebilecek örnekleme hızını ölçmek ve iki-kanal MUX yükünü nicelleştirmek için yapılacak. Sabit yük, aynı analog ön uç, aynı PGA ve aynı 200 ms pencere korunacak; I2C işlem sırası adım adım ölçülecek.
- Daha yüksek örnekleme, 50 Hz dalgada 200 ms penceredeki yaklaşık 47 örneğin artırılması ve RMS kestiriminin örnekleme fazına duyarlılığının azaltılması için hedefleniyor. Bunun etkisi deney verisiyle gösterilecek.
- Ana panel sadeleştirmesi: temel V/I/VA/W/PF değerleri; ham RMS ve kalibrasyon alanları kalibrasyon katmanında; SPS, pencere, I2C ve geçerlilik diagnostics olarak tutulacak. DS-0.3A RN-only testinde yalnız gerilim ve gerekli diagnostics yayınlanacak.
- RN-only testten sonra SCT yeniden etkinleştirilecek; PZEM akım/güç/PF eş zamanlı sabit yük kaydıyla akım katsayısı, görünür güç, aktif güç ve PF geliştirmesine geçilecek.
- Ayrıntılar: [DS-0.2 runtime raporu](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/RAPOR/DS-0.2/2026-12-02-ESP32D2-RN-SCT-ILK-CALISMA-RAPORU.md), [DS-0.3A RN-only deney planı](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/RAPOR/DS-0.3A/2026-12-02-DS-0.3A-RN-ONLY-DENEY-PLANI.md).


- **Yeni kod surumu:** [DS-0.3A RN-only continuous ADS1115](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/KOD/DS-0.3A/esp32d2.yaml) depoda. Olcum penceresi 200 ms, pencere baslangic hedef araligi da 200 ms olarak duzeltildi. Son 5 pencere yaklasik 1 s, son 25 pencere yaklasik 5 s kapsar. `READ_SPS` ESP32'nin basarili conversion-register okuma hizidir; ADC'nin 860 SPS ic conversion hizi degildir. `START_DT` gercek pencere baslangic araligini kaydeder. Filtresiz 200 ms RMS korunur. Derleme/yukleme/runtime testi bekliyor.


### MOD5 / MOD5-GRV001 — DS-0.3A sonraki basamak

- **Neden:** DS-0.2'de iki kanallı ADS1115 akışında kanal başına yaklaşık 212–244 SPS görüldü. Yeni test, SCT/MUX taramasını kapatarak yalnız RN kanalında örnekleme yoğunluğunun RMS sonuçlarına etkisini ayırır. Bu, gerilim yolunun kararsız olduğuna dair bir hüküm değildir; BERO 200 ms pencereleri ve PZEM'in daha seyrek/yumuşatılmış yayınları farklı zaman ölçekleridir.
- **Amaç:** A2-GND RN-only akışında gerçek register-okuma `dt`/`READ_SPS` ile pencere başlangıç aralığı `START_DT` değerlerini ölçmek; filtresiz 200 ms RMS değerini korumak; son 5 pencere (~1 s) ve son 25 pencere (~5 s) medyan/MAD değerlerini ek saçılma göstergeleri olarak değerlendirmek.
- **Sıra:** (1) YAML/kimlik kontrolü, (2) ESPHome derleme ve tam log, (3) ESP32D2 yükleme ve ADS1115 0x48 doğrulaması, (4) SCT kapalı temel koşulda en az 120 pencere, (5) aynı kurulumda sabit yükte en az 120 pencere, (6) DS-0.2 ve zaman damgalı PZEM verisiyle analiz.
- **Önemli:** 860 SPS ADS1115 data-rate ayarıdır; 2 ms nominal scheduler yaklaşık 500 register-okuma/saniyelik teorik üst sınır getirir. Gerçek hız logdaki read-to-read `dt` ile raporlanır; 860 SPS varsayılmaz.
- **Zamanlama kararı:** 200 ms ölçüm penceresi, nominal 200 ms pencere başlangıç aralığıyla tekrarlanır; `START_DT` gerçek başlangıçtan başlangıca aralığı raporlar. Scheduler nedeniyle tam 200 ms varsayılmaz.
- **Geçiş kapısı:** Derleme, cihaz/ADC iletişimi, geçerli pencere oranı, N/READ_SPS/DT/START_DT, clipping ve I2C hataları doğrulanmadan sonraki kanala geçilmez. 200 ms ham RMS filtrelenmiş değerle değiştirilmez.
- **Kapsam dışı:** Bu aşamada SCT akımı, VA, aktif güç, reaktif güç, PF ve faz düzeltmesi hesaplanmaz.
- **Ayrıntılı basamaklar/kabul ölçütleri:** [DS-0.3A RN-only deney planı](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/RAPOR/DS-0.3A/2026-12-02-DS-0.3A-RN-ONLY-DENEY-PLANI.md). [DS-0.3A YAML](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/KOD/DS-0.3A/esp32d2.yaml).
- **Durum:** Yalnız plan ve kod kaydı mevcut; derleme, yükleme ve runtime sonucu henüz yok.


#### DS-0.3A ilk derleme hatası / kaynak düzeltmesi — 2026-12-02

- Kullanıcının ESPHome 2026.11.1 / ESP-IDF 5.5.6 derlemesi `isfinite` sembolünün global alanda bulunmaması nedeniyle C++ aşamasında başarısız oldu.
- DS-0.3A YAML'daki sekiz kullanım `std::isfinite()` olarak düzeltildi; GitHub'dan tekrar alınan kaynakta sekiz nitelikli çağrı ve sıfır niteliksiz çağrı doğrulandı.
- 200 ms pencere / 200 ms pencere başlangıç hedefi, son 5 ≈1 s / son 25 ≈5 s geçmiş ve `READ_SPS` / `START_DT` terminolojisi korundu.
- **Durum:** Kaynak düzeltildi; ikinci derleme henüz doğrulanmadı. Yükleme ve runtime yok.
- **Log:** [İlk başarısız derleme ve düzeltme notu](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/LOG/DS-0.3A/2026-12-02-DS-0.3A-COMPILE-FAIL-ISFINITE.txt).
- **Güncel kod:** [DS-0.3A esp32d2.yaml](MODUL-5-ANA-PANO/GOREVLER/MOD5-GRV001/KOD/DS-0.3A/esp32d2.yaml).

## MOD2-GRV002 — ek fiziksel referans: 100 W akkor ampul

Kullanıcı, history (82) karşılaştırmasındaki sabit yükün 100 W akkor ampul olduğunu ve PF'nin yaklaşık 1 olması gerektiğini teyit etti. Akkor flamanlı ampul dirençsel yüktür; bu nedenle BERO PF=0.178 fiziksel yükle açıklanamaz ve geçerli değildir. 0.3 sonrası PZEM 233.70 V / 0.4735 A / 110.70 W; BERO 233.8685 V / 0.511373 A / 21.3024 W / 119.6338 VA / PF 0.17806. PZEM PF entity'si CSV'de tek state olduğundan uzun dönem PZEM PF trendi kanıtlanmış sayılmaz.

Hata ayıklama önceliği: SCT analog faz gecikmesi/polaritesi → ADS1115 conversion/aperture zamanı ve MUX settling → V-I zaman eşlemesi → akım genlik kalibrasyonu. PF düzeltme katsayısı eklenmeyecek; önce ham V-I zaman damgalı veriler incelenecek. Güvenli izole düşük gerilim test düzeneği şart.


## MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi (2026-12-05)

- Yeni deney serisi açıldı: [MOD2-GRV003 görev kaydı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md).
- Ön gözlem raporu: [SCT akım aralığı ve sinyal kalitesi](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-SCT-AKIM-ARALIGI-SINYAL-KALITESI-ON-GOZLEM.md).
- Kullanıcı gözlemi: mevcut yazılım bazı orta akım noktalarında PZEM'e yakın ölçüm üretiyor; mevcut SCT ile 100 W altı bölge net değil. Öncelik yazılım katsayısını değiştirmek değil, sinyal kalitesini incelemek.
- **Sıradaki deney:** SCT 5 A ve 15 A aralıklarına uyarlandıktan sonra sıfır yük ve 100 W altı sabit yüklerde DMM AC mV, FNIRSI dalga biçimi, PZEM ve BERO IRMS değerlerini aynı zaman penceresinde kaydet.
- Mevcut V1.6 K(x), YAML ve PF hesapları korunur; yeni kalibrasyon kararı verilmedi.
- **Durum:** Ön gözlem ve görev kaydı depoya işlendi. 5 A / 15 A fiziksel modifikasyon, bağlantı teyidi, ölçüm, yeni log ve doğrulama henüz yapılmadı. MOD2-GRV003 AÇIK.


## MOD2-GRV003 — 42,8 W + 100 W birleşik katsayı ön analizi (2026-12-05)

- 42,8 W önceki deney özeti ile 5 Aralık 100 W akkor ampul CSV'si birleştirildi.
- Akım nokta katsayıları: 42,8 W için 0,955495; ~108 W için 0,989640. İki nokta orijinden geçen en küçük kareler ortak katsayısı **0,984729**; yalnızca geçici adaydır.
- Aktif güç nokta oranları: 0,958401 ve 0,995787; iki noktalı ortak katsayı 0,989934. Güce bağımsız katsayı uygulanmayacak.
- Yük noktaları arasında katsayı farkı olduğundan V1.6 K(x), aktif güç ve PF formülü değiştirilmedi. En az 4–5 yük basamağında eşzamanlı ve tekrarlı veri bekleniyor.
- Ayrıntılı veri, eşleştirme yöntemi, istatistik ve karar: [42,8 W + 100 W birleşik katsayı ön analizi](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-42W-100W-BIRLESIK-KATSAYI-ON-ANALIZI.md).

## MOD2-GRV003 — Akkor ampul yeni akım kalibrasyonu 0.1 (2026-12-05)

- Kullanıcının yalnız akkor ampul olarak tanımladığı kararlı yük bölümlerinden sekiz eşleşmiş SCT ham RMS / PZEM akımı noktası çıkarıldı: 42.7, 42.8, 60.1, 103.3, 108.0, 153.0, 209.2 ve 380.9 W.
- Orijinden geçen en küçük kareler sabit katsayısı: **K=27.0829 A/V**; yeni aday formül: Irms = SCT_HAM_RMS × 27.0829.
- Yeni bağımsız YAML: [AKKOR-AMPUL-KALIBRASYON-0.1](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/KOD/AKKOR-AMPUL-KALIBRASYON-0.1/esp32d2.yaml).
- Hesap ve veri kaynakları: [Akkor ampul yeni akım katsayısı ön analizi](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-05-AKKOR-AMPUL-YENI-AKIM-KATSAYISI-ON-ANALIZI.md).
- Eski MOD2-GRV001 V1.6 YAML ve K(x) modeli değiştirilmedi. Elektronik yük/LED verileri bu modele katılmadı.
- **Durum:** Kod depoya aday olarak eklendi; derleme, cihaza yükleme ve fiziksel runtime doğrulaması henüz yapılmadı. 18 W seviyesinde aynı yeni bağlantı düzenine ait eşleşmiş ham RMS/PZEM akım noktası doğrulanamadı.

## MOD2-GRV003 — 2026-12-06 / AKTIF-GUC-PF-TEST-0.4-FINAL

- Yeni kod sürümü: [AKTIF-GUC-PF-TEST-0.4-FINAL-BOS-PF0-SCT-POLARITE](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/KOD/AKTIF-GUC-PF-TEST-0.4-FINAL-BOS-PF0-SCT-POLARITE/esp32d2.yaml).
- Kullanıcı, boşta PF'nin 1 yerine 0 olduğunu bildirdi. Yazılım davranışı: 5 VA altı no-load durumunda ana PF=0.0 sentinel, PF_VALID=0; ham PF geçersiz/NAN. Bu 0, ölçülmüş fiziksel PF değildir.
- SCT uç polaritesi kod başlığına eklendi: mevcut aynı uç A0'da, diğer uç A1'de sabit kalmalı. Uç değişimi RMS genliğini koruyabilir ancak aktif güç işaretini ve faz yönünü tersine çevirebilir; PF mutlak oranı bu hatayı gizleyebilir.
- Açıklama düzeltmeleri ve yayımlanan PF ile log alanını eşitleyen küçük kod değişikliği raporda kayıtlı.
- **Kanıt sınırı:** PF=0 kullanıcı gözlemidir; yeni sürümün ham runtime logu/HA CSV'si bu oturumda verilmedi. 0.4 derleme ve yükleme yapılmadı.
- **Sonraki adım:** 0.4 derleme + tam log; cihaz runtime; boşta ve 5 VA eşik çevresi HA kaydı; SCT A0/A1 mevcut polarite teyidi.
- **Durum:** Kod depoda; cihaz doğrulaması bekliyor. MOD2-GRV003 AÇIK.
- **Rapor:** [2026-12-06 0.4 boşta PF ve SCT polarite kaydı](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-06-AKTIF-GUC-PF-TEST-0.4-BOS-PF-SIFIR-SON-KOD.md).


## 2026-12-15 — SCT013 5A/1V düşük akım algılama deneyi kapatıldı

- 390 Ω modifiye SCT013 sensörle BERO zincirinde yaklaşık 30 mA seviyesinde tekrarlı ölçüm alındı.
- HA CSV: 181 BERO Irms kaydı; ortalama 27,53 mA; min/max 22,34/32,62 mA; son kayıt 30,66 mA.
- Kullanıcı bu aşamada doğruluk değil, ölçümün görünmesini başarı kriteri olarak belirledi. Deney bu kullanıcı kabul ölçütüne göre başarılı/kapatıldı.
- Katsayıya dokunulmadı. 5–6 A / 1 V tam ölçek çıkışı ve doğruluk kalibrasyonu doğrulanmış değildir.
- YAML, ham CSV, gerçek log örneği ve yorumlu rapor MOD2-GRV003 klasörüne kaydedildi.
- MOD2-GRV003 içindeki kalan SCT deneyi 120 Ω ile 15 A / 1 V hedefidir.


## 2026-12-15 — Yeni alt deney açıldı: SCT013 120 Ω / 15–16 A hedefi

- 390 Ω ile yapılan 5A/1V düşük akım algılama deneyi kapalı ve raporludur; yeniden açılmadı.
- Ayrı 120 Ω deneyi 2026-12-16 için açıldı. Bir SCT013 100A/1V kartında 220 Ω + 22 Ω yerine tek 120 Ω, 1206, ¼ W direnç takılması planlanıyor.
- Ütü rezistif yüküyle kademeli test ve PZEM/ZMCT206-1500 karşılaştırması yapılacak. ADS1115 clipping, veri sürekliliği ve direnç/kart ısınması izlenecek.
- Bu kayıt yalnız planı açar; fiziksel işlem, derleme, runtime ve ölçüm sonucu henüz yoktur.
- Ayrıntı: [120 Ω deney açılış raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-16-SCT013-120R-15A-HEDEFLI-DENEY-ACILIS.md).


## 2026-12-24 — Yeni görev: MOD2-GRV004 ESP32-S3 RS485/WLED LED kontrol

- Kullanıcı, PREBERO yazılım/haberleşme deneyleri için 2 adet Waveshare ESP32-S3-RS485-WLED kartı alma yönünde karar bildirdi.
- Kart başına iki LED veri çıkışı üzerinden toplam dört bağımsız LED veri çıkışı hedefleniyor; bu kapasite henüz fiziksel testle doğrulanmadı.
- İlk aşamada oda LED şeritleri, tavan profilleri ve saha LED güç kaynakları alınmayacak. Wi-Fi kapalı RS485/Modbus kontrolü, iki kartın aynı hatta adreslenmesi ve dört çıkışın bağımsızlığı masaüstünde araştırılacak.
- Satın alma/teslim alma durumu henüz doğrulanmadı; sipariş verilmiş gibi kaydedilmedi.
- Görev: [MOD2-GRV004](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV004/GOREV.md).
- **Durum:** Görev planı açıldı; donanım, firmware, derleme ve fiziksel test bekliyor.


## MOD2-GRV003 — 2026-12-28 SCT013 5A/1V ve 15A/1V ara deney sonucu

- UT61E+ AC RMS ölçümlerinde aynı akımda 5A/1V prototipin çıkışı 15A/1V prototipin yaklaşık 3 katıdır; 13,90 A noktasında 2,240 V / 0,751 V (oran 2,984).
- Kullanıcı yaklaşık 10 W civarında iki sensörün de ADS1115 ile doğru okunduğunu bildirdi. Ham ADC log/CSV henüz eklenmedi.
- ±2,048 V diferansiyel PGA aralığı için sinüs varsayımıyla yapılan tepe hesabı, 5A sensörde yüksek akımda aralık aşımı olasılığını destekliyor; clipping henüz ham count ile doğrulanmadı. A0/A1 pin common-mode/absolute limit kontrolü açık.
- **Ara karar:** 15A/1V genel akım ölçümü için ana aday; 5A/1V düşük akım için zorunlu görünmüyor. Nihai donanım/kalibrasyon onayı değil.
- Ayrıntılı rapor: [2026-12-28 SCT013 5A/15A UT61E+ ve ADS1115 aralık raporu](MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-28-SCT013-5A-15A-UT61E-ADS1115-ARALIK-VE-TECRUBE-RAPORU.md).
- Bu oturumda kod/YAML değişmedi; gerçek runtime log, ham ADC CSV veya derleme çıktısı paylaşılmadı. MOD2-GRV003 açık.


## 2026-12-28 — MOD2-GRV003 kapanışı

- Kullanıcı kararıyla SCT013 5A/1V–15A/1V karşılaştırma ve ADS1115 aralık karakterizasyonu hedefi karşılandığı için MOD2-GRV003 kapatıldı.
- Ham ADC clipping logu ve A0/A1 pin güvenliği ayrı ölçümü yapılmadı; bu eksikler deney kapanışını engellemez. İhtiyaç doğarsa yeni ve bağımsız görev olarak ele alınır.
- YAML/firmware değiştirilmedi; gerçek runtime logu veya ham ADC CSV'si uydurulmadı.
- Kapanış raporu: `MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/RAPOR/2026-12-28-SCT013-5A-15A-UT61E-ADS1115-ARALIK-VE-TECRUBE-RAPORU.md`.


## 2026-12-28 — MOD2-GRV005 açılışı: ADS1115 çift kanal / iki ESP32 karşılaştırması

- Kullanıcı, 5A/1V ve 15A/1V sensörleri tek ESP32+ADS1115 üzerinde A0-A1 ve A2-A3 olarak bağlayıp aynı yüklerde birlikte okumayı; ardından sensörleri tek tek ve iki ayrı ESP32+ADS1115 ile aynı anda ölçerek kanal çoklama/örnekleme etkisini belirlemeyi istedi.
- A/B/C düzenleri tanımlandı: A tek ESP+tek ADS iki diferansiyel kanalın ardışık taranması; B tek sensör/tek kanal referansı; C iki ESP+iki ADS ile aynı yükte bağımsız ölçüm.
- ADS1115 MUX kullandığı için A0-A1 ve A2-A3 gerçek eşzamanlı örneklenmez; bu ayrım görev planına açıkça yazıldı.
- Önceki hedef yükler 27,40 W / 0,111 A; 44,50 W / 0,195 A; 100 W / 0,473 A; 1520 W / 6,827 A; 13,90 A yüksek basamak olarak listelendi. Her basamakta PZEM akımı yeniden ölçülecek. 5A sensör nominal sınırını aşan yükler güvenlik koşulları sağlanmadan uygulanmayacak.
- Henüz donanım bağlantısı, YAML/firmware, derleme veya fiziksel ölçüm yapılmadı. Gerçek log/sonuç yok; plan raporu: `MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV005/RAPOR/2026-12-28-ADS1115-CIFT-KANAL-ESP32-KARSILASTIRMA-DENEY-PLANI.md`.


### MOD2-GRV005 — 2026-12-28 deney sırası netleştirildi

Yarın uygulanacak sıra kullanıcı tarafından belirlendi: (1) SCT013 5A/1V ve 15A/1V sensörleri iki ayrı ESP32+ADS1115 zincirine bağlayıp aynı yüklerde ölçmek; (2) sensörleri tek ESP32+ADS1115 üzerinde A0-A1 ve A2-A3 diferansiyel kanallarına bağlayıp aynı yükleri tekrarlamak. Her iki aşamada PZEM akımı/gücü referans olarak kaydedilecek. Bu gece 15A sensörle çoklu yükte katsayı belirleme çalışması yapıldığı kullanıcı tarafından bildirildi; ham tablo henüz görev dosyasına eklenmedi. Yarın iki mimarinin sonuçları ham ADC, RMS gerilim/akım, SPS, geçerli pencere oranı ve hata sayaçlarıyla karşılaştırılacak. Henüz yarınki deney çalıştırılmadı; sonuç/log yok.
