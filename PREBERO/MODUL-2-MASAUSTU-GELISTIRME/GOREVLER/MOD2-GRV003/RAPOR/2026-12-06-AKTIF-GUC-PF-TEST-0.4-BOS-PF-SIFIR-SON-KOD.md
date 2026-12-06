# MOD2-GRV003 — AKTIF-GUC-PF-TEST-0.4: Boşta PF sıfır ve SCT polaritesi

- **Tarih:** 2026-12-06
- **Kod sürümü:** `AKTIF-GUC-PF-TEST-0.4-FINAL-BOS-PF0-SCT-POLARITE`
- **Dosya:** [esp32d2.yaml](../KOD/AKTIF-GUC-PF-TEST-0.4-FINAL-BOS-PF0-SCT-POLARITE/esp32d2.yaml)
- **Önceki sürüm:** `AKTIF-GUC-PF-TEST-0.3-FINAL` ve 78,96° adayı korunur; üzerine yazılmadı.
- **Kapsam:** Kullanıcının paylaştığı 6 Aralık YAML'ı esas alındı. Açıklamalar ve no-load PF davranışı netleştirildi; yeni donanım kalibrasyonu iddiası yoktur.

## 1. Kullanıcı tarafından bildirilen sonuç

Kullanıcı, boşta PF değerinin artık 1 değil **0** olduğunu bildirdi. Paylaşılan YAML'daki no-load yayın koşulu bu davranışı destekler:

- Görünür güç `S = Vrms × Irms` **5 VA altındaysa** `no_load=true`.
- Ana PF sensörü **0.0** yayınlar.
- `BERO PF Olcum Gecerliligi = 0` kalır. 0.0 fiziksel PF ölçümü değil, boşta durumunu gösteren sentinel değerdir.
- `BERO PF Ham Fazsiz` geçersiz olduğu için `NAN` olur.
- Yayımlanan Irms, aktif güç ve VA sıfırlanır; ham SCT RMS tanı sensörü korunur.
- Boşta olması tek başına gerilim ölçümünü veya ölçüm penceresini geçersiz kılmaz.

**Kanıt sınırı:** PF=0 kullanıcı tarafından gözlem olarak bildirildi. Bu oturumda ham ESPHome log satırı veya zaman damgalı HA CSV ayrıca paylaşılmadı. Bu rapor gözlemi kaydeder; log üretildiğini iddia etmez.

## 2. Kod incelemesinde düzeltilen açıklamalar ve küçük kod düzeltmesi

1. Gerilim ham RMS'in tanı ölçümü olduğu; güç/PF hesabında 50 Hz fit dalgasının akım örnekleriyle eşleştirildiği açıklandı. Eski başlıktaki “güç ve PF ham AC örneklerinden hesaplanır” ifadesi gerçek kodla uyumlu değildi.
2. 78,96° düzeltmenin deneysel aday olduğu, tüm yükler için evrensel faz kalibrasyonu sayılamayacağı belirtildi.
3. 5 VA eşiğinin gerçek 5 VA altı yükleri de sıfırlayabileceği açıkça yazıldı.
4. Boşta PF=0'ın geçerli PF ölçümü olmadığı ve `PF_VALID=0` ile birlikte okunması gerektiği açıklandı.
5. ESPHome logunda no-load durumunda iç hesaplanan PF yerine yayımlanan PF değerinin yazılması için `published_pf` değişkeni eklendi. Böylece logdaki PF alanı ile HA ana PF sensörü aynı anlama gelir.

## 3. SCT uçlarının polaritesi — kritik bağlantı kuralı

Akım ADS1115'i `0x48`, diferansiyel `A0-A1` modunda çalışır.

- Mevcut fiziksel bağlantı yönünü koru: **aynı SCT sekonder ucu daima A0'a, diğer uç daima A1'e**.
- YAML kablo renklerini veya kart üzerindeki pad isimlerini bilmez; bu nedenle renk/pad için yeni bir eşleştirme uydurulmamıştır.
- SCT uçları ters çevrilirse diferansiyel akım dalgasının işareti tersine döner. RMS genliği/Irms aynı kalabilir; V-I faz yönü ve aktif güç işareti değişebilir.
- Kod PF'yi mutlak oranla hesapladığından yanlış polarite PF büyüklüğünde her zaman açıkça görünmeyebilir. Aktif güç işareti ve faz düzeltme yönü bu nedenle önemlidir.
- Fiziksel kablo/pad değişikliği yapılacaksa önce mevcut bağlantı fotoğrafı/ölçümü ile uçlar etiketlenmeli; yalnız YAML açıklamasına bakarak kablo değiştirilmemelidir.

## 4. Sabitler ve çalışma düzeni

| Parametre | Değer |
|---|---:|
| Akım ADS1115 | 0x48, A0-A1 diferansiyel |
| Gerilim ADS1115 | 0x49, A0-GND |
| ADS1115 PGA | ±2.048 V |
| ADC data rate | 860 SPS, single-shot |
| RMS penceresi | 200 ms |
| Ana döngü | yaklaşık 1 s |
| SCT akım katsayısı | 27.0829 A/V |
| RN gerilim ölçeği | 1420.4 (HA'dan ayarlanabilir) |
| Faz düzeltme adayı | +78.96° |
| Boşta eşiği | 5 VA |

## 5. Log örneği ve yorum

Kodun ESPHome log biçimi:

```text
[bero_power] N=<örnek> SPS=<hız> Vrms=<V>V Irms=<A>A Pphase=<W>W Praw=<W>W S=<VA>VA PFphase=<PF> PFraw=<PF> PF_VALID=<0|1>
```

Bu satır **gerçek cihaz logu değil, kodun log şablonudur**. Boşta durumda beklenen anlam:

- Yayımlanan `Irms=0`, `Pphase=0`, `Praw=0`, `S=0`.
- Yayımlanan `PFphase=0` ve `PF_VALID=0`.
- Ham SCT RMS analog gürültüyü incelemek için ayrı sensörde izlenebilir.
- Bunlar beklenen davranışın yorumudur; gerçek log satırı olarak arşivlenmemiştir.

## 6. Teknik sınırlar ve karar

- 5 VA eşiği düşük gerçek yükleri de sıfır gösterebilir; eşik, en küçük gerçek yükün altında kalacak şekilde yeni ölçümlerle belirlenmelidir.
- 78,96° faz adayı mevcut deney karşılaştırmalarına dayanır; farklı yük tipleri ve düşük akım bölgesi için genel doğruluk kanıtı değildir.
- İki ADS1115 dönüşümü sırayla alındığından kanallar fiziksel olarak eşzamanlı örneklenmez. Zaman damgalarıyla yaklaşık eşleştirme yapılır; timestamp conversion-register okuma anıdır, gerçek ADC aperture merkezi değildir.
- PZEM yalnız harici karşılaştırma referansıdır; bu YAML PZEM okumaz.
- MOD2-GRV003 ana görevi kapanmaz. 5 A/15 A fiziksel SCT modifikasyonları, polarite teyidi, düşük yük testleri ve bağımsız log/CSV arşivi açık kalır.
- **Derleme/yükleme durumu:** 0.4 dosyasının ESPHome derlemesi ve cihaza yüklenmesi bu kayıt sırasında yapılmadı. Önceki sürümün testleri bu yeni sürümün derlendiği/yüklendiği anlamına gelmez.

## 7. Sonraki doğrulama

1. YAML'ı ESPHome ile derle; tam derleme logunu sakla.
2. Cihaza yükle; boşta en az 2 dakika HA ana PF, PF_VALID, Irms, W, VA ve ham SCT RMS kaydet.
3. 5 VA eşiğinin hemen altında ve üstünde küçük sabit yükle geçiş davranışını kontrol et.
4. SCT A0/A1 yönünü değiştirmeden bilinen dirençsel yükte aktif güç işaretinin pozitif ve PF'nin beklenen yönde olduğunu doğrula.
5. Başarılı runtime logunu ve HA CSV'sini bu raporun yanına ekle; ancak bundan sonra 0.4 sürümünü cihazda doğrulanmış olarak işaretle.
