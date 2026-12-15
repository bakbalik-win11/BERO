# SCT013 5A/1V — düşük akım algılama deneyi kapanış raporu

- **Tarih:** 2026-12-15
- **Görev:** MOD2-GRV003
- **Karar:** Kullanıcının belirlediği deney kabul ölçütüne göre 5A/1V sensör prototipi elde edildi; düşük akım algılama deneyi KAPATILDI.
- **Fiziksel konfigürasyon:** Başlangıç SCT013 100 A / 1 V kartında orijinal 220 Ω ve 22 Ω dirençlerin sökülüp tek 390 Ω direnç takıldığı kullanıcı tarafından bildirildi. Çekirdek/sarım değişikliği bildirilmedi.
- **Kapanış kapsamı:** Bu kapanış, kullanıcının “ölçümün görmesi bile başarı” kabul ölçütüne göredir. **5–6 A / 1 V tam ölçek çıkışı, 1 V RMS hedefi, doğrusallık, sıcaklık ve güvenli sürekli çalışma karakterizasyonu doğrulanmış değildir.**

## 1. Amaç ve kabul ölçütü

Amaç, 390 Ω modifiye SCT013 sensörün düşük primer akımında BERO ESP32D2 + ADS1115 ölçüm zincirinde sıfırdan farklı ve tekrarlı akım ölçümü üretip üretmediğini görmekti. Kullanıcı doğruluk/kalibrasyon aramadığını, algılamanın kendisini başarı kabul ettiğini belirtti.

**Kullanıcı kabul ölçütü:** Yaklaşık 0,030 A seviyesine kadar ölçüm alınabilmesi.

## 2. Kod ve bağlantı

- Kaydedilen kaynak: [esp32d2.yaml](../KOD/SCT013-5A-1V-KALIBRASYON-TEST-0.1/esp32d2.yaml)
- ESPHome cihaz adı: `esp32d2`; log IP: `192.168.0.82`.
- ESP32 klasik ESP32 rev3.1.
- Akım ADS1115: I²C 0x48, A0-A1 diferansiyel.
- Gerilim ADS1115: I²C 0x49, A0-GND.
- I²C: GPIO21 SDA, GPIO22 SCL.
- 200 ms hedefli ölçüm penceresi; başlangıç logunda efektif örnekleme 268–271 SPS.
- Kaydedilen YAML'da `CURRENT_COEFFICIENT_A_PER_V = 5.4236f` sabiti bulunur. HA entity etiketi/log adı “5.3831” ifadesini taşımaktadır. Bu ad/sabit uyumsuzluğu kaynakta aynen korunmuştur; bu deneyde katsayı değiştirilmedi ve kalibrasyon kararı alınmadı. İleride ayrı bir kod düzenlemesinde netleştirilmelidir.
- Kodda görünür güç 5 VA'nın altındayken Irms/W/VA sıfırlama eşiği bulunur. İlk açılış logundaki 0.0000 A, ham RMS'in sıfır olduğunu tek başına kanıtlamaz.

## 3. Home Assistant CSV

Kaynak: `history - 2026-12-15T201340.252.csv` (ham CSV aynı klasörde arşivlendi).

Zaman aralığı: 2026-12-15 17:09:00–17:11:59.849 UTC (Türkiye saati 20:09:00–20:11:59.849).

- BERO 5A/1V Irms: **181 sayısal kayıt**.
- Ortalama: **0.027526 A (27.53 mA)**.
- Min / max: **0.022342 A / 0.032617 A**.
- Son kayıt: **0.030662 A (30.66 mA)**.
- BERO Vrms ortalaması: 228.50 V.
- BERO aktif güç ortalaması: 3.325 W.
- ZMCT206-1500 akım entity'si de 181 kayıt üretmiştir; bu raporun kabul ölçütü ZMCT doğruluk kıyası değildir.
- PZEM akım entity'sinde yalnızca **1 kayıt (0.029 A)** vardır; bu nedenle kalibrasyon/hata yüzdesi hesabı yapılmamıştır.
- Kullanıcı ayrı gözleminde pens ampermetrenin yaklaşık 0.023 A gösterdiğini bildirmiştir. Bu, düşük akım denemesinin bağlamıdır; CSV'de eşzamanlı ve tekrarlı pens ampermetre referans serisi yoktur.

**CSV yorumu:** BERO 5A/1V akım entity'si yaklaşık üç dakika boyunca 181 kez sıfırdan farklı değer yayınlamış; gözlenen aralık 22.34–32.62 mA olmuştur. Bu, kullanıcının algılama odaklı kabul ölçütünü karşılar.

## 4. Gerçek ESPHome log örneği ve yorumu

2026-12-15 19:59:22 +03 başlangıç kesiti:

```text
INFO ESPHome 2026.11.3
INFO Successfully connected to esp32d2 @ 192.168.0.82
INFO Successful handshake with esp32d2
[19:59:22.552][I][app:163]: ESPHome version 2026.11.3 compiled on 2026-12-15 19:55:53 +0300
[19:59:22.552][I][app:170]: ESP32 Chip: ESP32 rev3.1, 2 core(s)
[19:59:23.363][I][bero_power:761]: N=54 SPS=268.9 Vrms=229.30V Irms=0.0000A Pcons=0.00W Psign=-0.64W Praw=0.00W S=0.00VA PFphase=0.404 PFraw=0.227 PF_VALID=0
[19:59:23.364][S][sensor]: 'BERO Irms Katsayi 5.3831' >> 0.000 A
```

Yorum: İlk kesitte Irms sıfır yayınlanmıştır. Kodda 5 VA no-load eşiği olduğundan bu, ham SCT RMS'in sıfır olduğunu kanıtlamaz. Sonraki HA CSV'si 181 adet sıfırdan farklı Irms kaydı içerir.

## 5. Teknik karar ve sınırlar

- **Deney sonucu:** BAŞARILI — 5A/1V düşük akım algılama prototipi elde edildi.
- **Kullanıcı kabul noktası:** Yaklaşık 0.030 A seviyesinde BERO ölçümü görüldü.
- **Katsayı:** Kullanıcı talimatıyla değiştirilmedi; bu deneyde kalibrasyon yapılmadı.
- **Doğruluk:** Kabul ölçütü değildir; doğruluk/kalibrasyon onayı verilmemiştir.
- **5–6 A / 1 V tam ölçek hedefi:** Henüz doğrulanmadı.
- **MOD2-GRV003'te kalan SCT işi:** 120 Ω ile 15 A / 1 V hedefli ikinci SCT013 modifikasyon deneyi. 5A düşük akım algılama deneyi tekrar açılmayacaktır; ayrı tam ölçek karakterizasyonu istenirse yeni alt deney açılır.

## 6. Arşiv

- YAML: `KOD/SCT013-5A-1V-KALIBRASYON-TEST-0.1/esp32d2.yaml`
- Ham CSV: `LOG/SCT013-5A-1V/2026-12-15-history-201340.csv`
- Log örneği: `LOG/SCT013-5A-1V/2026-12-15-ESP32D2-OTA-LOG-OZETI.txt`
- Rapor: `RAPOR/2026-12-15-SCT013-5A-1V-DUSUK-AKIM-ALGILAMA-KAPANIS.md`
