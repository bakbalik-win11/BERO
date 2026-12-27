# BERO — Merkezi RS485 Yönetimi ve Dağıtık Durum Koruma Mimarisi

- **Kayıt tarihi:** 2026-12-27
- **Karar durumu:** MİMARİ KARAR — tasarım düzeyinde netleşti; donanım ve yazılım testleri henüz yapılmadı.
- **Kapsam:** ESP32-P4 ana pano, RS485 saha hattı, bölgesel ekranlar, mikro modüller, Waveshare RS485–Ethernet seri sunucusu ve Home Assistant (HA).

## 1. Amaç

Bero'nun HA'dan bağımsız temel işlevlerini sürdürebilmesi; RS485 trafiğinin tek noktadan koordine edilmesi; ekranların kendi bölgesel yazılım mantığını koruması; mikro modüllerin enerji kesintisinden sonra kendi son güvenli durumlarını geri yükleyebilmesi; HA'nın ise uzun süreli geçmiş, otomasyon ve görselleştirme katmanı olması.

## 2. Kesinleşen mimari kararlar

1. **Tek RS485 master ESP32-P4'tür.** Aynı fiziksel hatta ikinci, bağımsız veya kontrolsüz master bulunmayacaktır.
2. **P4 haberleşme koordinatörüdür; bütün uygulama kararlarının sahibi olmak zorunda değildir.** Hat erişimini, sorgu/komut sırasını, adres çözümünü, zaman aşımını, tekrar denemeyi ve yanıtların ilgili istemciye yönlendirilmesini yönetir.
3. **Bölgesel ekranlar kendi yazılımını ve bölgesel karar mantığını yürütür.** Ekranlar cihazları mantıksal adları ve bölge eşlemeleriyle seçer. Saha RS485 erişimi P4'ün koordine ettiği istek/yanıt mekanizması üzerinden yapılır.
4. **Mikro modüller yerel kontrolün sahibidir.** Röle, klape, perde ve benzeri fiziksel çıkışları kontrol eder; kendi kritik yerel işlevlerini HA ve ekran bağlantısından bağımsız sürdürecek şekilde tasarlanır.
5. **Her RS485 cihazının benzersiz fiziksel adresi bulunur.** Mantıksal cihaz adı (ör. `SALON_KLAPE`) fiziksel adresin yerine geçmez; P4 cihaz kataloğunda ad–adres–bölge–cihaz türü eşlemesi tutulur.
6. **P4 yerel yedek ve olay kuyruğu tutar.** HA aktifken de P4'ün yerel kayıt ve koordinasyon görevi devam eder. HA'ya başarılı şekilde aktarılmış kayıtlar tekrar tekrar gönderilmez; aktarım onayı ve sıra numarası izlenir.
7. **Mikro modüller kendi kalıcı durum kayıtlarını tutar.** Enerji geri geldiğinde kayıt okunur, fiziksel sensör/limit geri bildirimi ve güvenlik koşulları kontrol edilir; bundan sonra son güvenli durum veya tanımlı güvenli başlangıç uygulanır.
8. **HA üst seviye kayıt ve otomasyon sistemidir.** Uzun süreli geçmiş, grafikler ve yüksek seviye otomasyon HA'da tutulur. HA'nın kapanması temel saha kontrolünü durdurmamalıdır.
9. **Slave–slave doğrudan, kendiliğinden RS485 sorgulaması yoktur.** Ekran ve mikro modüller arası istek/yanıt P4 üzerinden koordine edilir. Multi-master veya token-passing tasarımı bu kararın parçası değildir.

## 3. Sistem blok diyagramı

```mermaid
flowchart TB
    HA[Home Assistant\nUzun süreli geçmiş / otomasyon / UI]
    GW[Waveshare RS485–Ethernet\nEthernet veri geçidi — rolü doğrulanacak]
    P4[ESP32-P4\nTEK RS485 MASTER\nTrafik + cihaz kataloğu + yerel kuyruk]
    BUS[(RS485 A/B ortak omurga)]
    E1[Bölgesel ekran 1\nSlave / bölgesel mantık]
    E2[Bölgesel ekran 2\nSlave / bölgesel mantık]
    M1[Mikro modüller\nSlave / yerel kontrol + kalıcı durum]
    MN[Diğer ekran ve mikro modüller\nBenzersiz adresli slave]
    HA <-->|Ethernet / uygulama protokolü| GW
    GW <-->|P4'ün izin verdiği veri yolu\nveya P4'ün Ethernet'i| P4
    P4 <-->|Tek master tarafından zamanlanan trafik| BUS
    BUS <--> E1
    BUS <--> E2
    BUS <--> M1
    BUS <--> MN
```

### Waveshare için zorunlu entegrasyon notu

Waveshare 2-CH RS485 TO ETH (B) bir seri sunucu/dönüştürücü olarak değerlendirilmelidir; sırf hatta bağlı olması onu otomatik olarak adresli bir RS485 slave yapmaz. Şeffaf TCP–seri modunda Ethernet'ten gelen baytları doğrudan RS485'e aktarabilir. Bu durumda HA'nın doğrudan hatta sorgu/komut basması ikinci master etkisi yaratabilir.

Bu nedenle aşağıdaki iki seçenekten biri doğrulanmadan Waveshare'in aynı A/B hattında slave gibi çalıştığı kabul edilmeyecektir:

- P4'ün kontrol ettiği, P4'ün protokolüne uygun ve P4'ün hat erişim yetkisini koruyan bir gateway/yardımcı arayüz tasarımı; veya
- Waveshare'in RS485 saha hattından ayrılarak P4 ile Ethernet üzerinden haberleşmesi.

**Kural:** HA veya Waveshare, P4'ün izni dışında RS485 A/B hattına veri gönderemez. Waveshare'in gerçek çalışma modu ve firmware özellikleri ayrıca doğrulanacaktır.

## 4. Veri akışı

```mermaid
sequenceDiagram
    participant E as Bölgesel ekran
    participant P as ESP32-P4 (tek master)
    participant M as Mikro modül
    participant H as Home Assistant

    E->>P: Mantıksal cihaz adı + komut/istek
    P->>P: Adres çözümle, kuyruğa al, yetki ve sıra kontrolü
    P->>M: Adresli RS485 sorgu/komut
    M-->>P: Durum / komut sonucu / hata
    P->>P: CRC ve sıra kontrolü, cihaz kataloğunu güncelle
    P-->>E: İlgili ekran isteğinin yanıtı
    P-->>H: Olay/değişiklik bildirimi ve sıra numarası
    H-->>P: Uygulama katmanı aktarım onayı
```

- Ekran kendi bölgesel kararını verir; P4 fiziksel saha hattı erişimini sıraya koyar.
- P4 yanıtı doğru ekran/istek sahibine ilişkilendirir.
- Mikro modül, komutun alındığını ve fiziksel çıkışın gerçekleştiğini birbirinden ayrı durumlar olarak raporlamalıdır.
- P4'ün HA'ya iletimi RS485 sorgu döngüsünü bloke etmemelidir.

## 5. Kalıcı durum, yedekleme ve enerji dönüşü

### Mikro modülün kalıcı kaydı

Cihaz türüne göre en azından gerekli alanlar:
- Cihaz kimliği ve firmware/konfigürasyon sürümü.
- Son istenen çıkış durumu (desired state).
- Son doğrulanmış fiziksel durum (actual state) — geri bildirim varsa.
- Çalışma modu ve güvenlik kilitleri.
- Artan durum sürümü / kayıt sıra numarası.
- Son hata ve enerji kesintisi nedeni (uygunsa).

Kayıt ortamı donanım seçimine göre FRAM, EEPROM veya aşınma dengelemesi ve güç kesintisine dayanıklı kayıt düzeni olan flash olabilir. Her döngüde sınırsız yazma yapılmamalıdır; değişiklik bazlı kayıt, CRC, çift kayıt/atomik güncelleme ve yazma ömrü dikkate alınmalıdır.

### Enerji geri geldiğinde mikro modül açılış sırası

```mermaid
flowchart TD
    A[Besleme geri gelir / MCU başlar]
    B[Kalıcı kaydı oku ve CRC/sürüm doğrula]
    C[Sensör, limit switch ve fiziksel geri bildirimi oku]
    D{Kayıt geçerli mi ve güvenlik koşulları uygun mu?}
    E[Son güvenli hedefi uygula]
    F[Tanımlı güvenli başlangıç durumuna geç]
    G[Gerçek durumu ve kayıt sürümünü P4'e bildir]
    H[P4 cihaz kataloğunu günceller; HA'ya senkronize eder]
    A --> B --> C --> D
    D -->|Evet| E --> G
    D -->|Hayır| F --> G
    G --> H
```

**Öncelik:** Kayıtlı son istek, fiziksel gerçekliğin yerine geçmez. Klape/perde/aktüatör konumu sensörle doğrulanabiliyorsa fiziksel geri bildirim ve emniyet koşulları esas alınır. Sıkışma, limit hatası veya güvenlik kilidi varsa eski komut körlemesine uygulanmaz.

### P4'ün yerel yedeklemesi

P4, HA bağlantısından bağımsız olarak:
- cihaz kataloğunu ve yapılandırma sürümlerini,
- cihazların son bilinen durumlarını,
- komut kimliklerini ve sonuçlarını,
- olay kuyruğunu ve HA aktarım onaylarını,
- haberleşme hatalarını ve yeniden deneme kayıtlarını
yerel kalıcı depolamada tutar.

P4'ün hangi depolama ortamını kullanacağı (dahili flash, harici flash/SD vb.) kartın gerçek donanımına ve yazma ömrü/enerji kesintisi gereksinimine göre ayrıca seçilecektir.

## 6. HA çevrimdışı/çevrimiçi davranışı

- **HA çevrimdışı:** P4 RS485 yönetimini sürdürür; ekranlar P4 üzerinden çalışır; mikro modüller yerel kontrol ve kalıcı durum işlevlerini sürdürür. P4 olayları yerel kuyrukta saklar.
- **HA çevrimiçi:** P4, yeni olayları ve durum değişikliklerini sıra numarasıyla HA'ya aktarır. HA'nın kabul ettiği kayıtlar onaylanır.
- **Yeniden senkronizasyon:** Önce cihaz kimliği ve durum sürümü karşılaştırılır; eksik olaylar sıra numarasıyla aktarılır; son olarak güncel ve fiziksel olarak doğrulanmış saha durumu HA'ya bildirilir.
- **Çakışma kuralı:** HA'daki eski durum, mikro modülün daha yeni ve fiziksel olarak doğrulanmış durumunu otomatik olarak ezemez. HA'dan gelen bir komut yeni komut olarak yetki/öncelik kurallarından geçer; doğrudan geçmiş durum kopyalama şeklinde uygulanmaz.
- **Tekrar iletim:** Komut kimliği ve sıra numarası kullanılarak yinelenen komutların ikinci kez fiziksel etki oluşturması önlenir (idempotent komut tasarımı).

## 7. RS485 fiziksel katman — mevcut tasarım varsayımları

Mevcut konuşmada tarif edilen saha taslağı:
- P4 ana panoda hattın master ucunda.
- Yaklaşık 10 adresli cihaz, aynı A/B omurgasına bağlı.
- Ana kablo güzergâhı yaklaşık 15 m.
- Her cihaz için ana omurgadan yaklaşık 1 m CAT kablo kolu (stub).
- Hattın fiziksel ucunda 120 Ω terminasyon.

Tasarım notları:
- Tercih edilen topoloji tek omurga / line (daisy-chain) ve kısa stub bağlantılarıdır.
- RS485 hattı iki fiziksel uçtan uygun şekilde sonlandırılır. P4 fiziksel bir uçtaysa P4 ucunda ve hattın uzak fiziksel ucunda terminasyon gereksinimi değerlendirilir; yalnızca tek uçta direnç bırakma kararı kablo topolojisi ve transceiver tasarımına göre doğrulanmalıdır.
- Her modüle ayrı 120 Ω takılmaz. Terminasyon yalnızca fiziksel hat uçlarında bulunur.
- CAT kablonun bir bükümlü çifti A/B için kullanılmalı; ortak referans/topraklama, izolasyon ve ekran bağlantısı tüm cihazların elektriksel tasarımına göre belirlenmelidir.
- 15 m ve 10 cihaz bilgisi tek başına repeater gerektirmez; ancak kesin karar transceiver yükü (unit load), baud hızı, kablo karakteristiği, stub düzeni, terminasyon/bias ve ölçüm sonuçlarıyla verilir. İlk devreye alma düşük baud hızında yapılmalı; CRC/timeout sayaçları ve mümkünse osiloskopla sinyal bütünlüğü kontrol edilmelidir.
- Repeater/aktif hub şu an mimarinin zorunlu parçası değildir; saha testi gerektirirse eklenir.

## 8. P4 yazılım katmanları

1. **Communication Manager:** RS485 sürücüsü, tek-master scheduler, TX/RX yön kontrolü, timeout, retry, CRC, bus-idle ve hata sayaçları.
2. **Protocol / Message Router:** Mesaj çerçevesi, cihaz adresi, mesaj türü, kaynak ekran/istemci, komut kimliği, sıra numarası ve yanıt eşlemesi.
3. **Device Manager:** Benzersiz adres, mantıksal isim, bölge, cihaz türü, yetenekler, firmware ve çevrimiçi/çevrimdışı durumu.
4. **State & Event Manager:** İstenen/gerçek durum ayrımı, sürümleme, olay üretimi, kalıcı kuyruk ve tekrar iletim.
5. **HA Gateway:** Ethernet uygulama protokolü, kimlik doğrulama, bağlantı izleme, onay ve yeniden senkronizasyon.
6. **Local Persistence / Diagnostics:** Cihaz kataloğu, ayarlar, olay günlüğü, hata sayaçları ve açılış/çalışma logları.

Görevler birbirini bloklamamalıdır. HA ağ gecikmesi veya bağlantı kopması RS485 scheduler'ını durdurmamalıdır. P4 kapasitesi gerçek kart, RAM/PSRAM, Ethernet arabirimi, RS485 transceiver ve hedef mesaj hızlarıyla prototip testinde doğrulanacaktır.

## 9. Protokol için asgari mesaj alanları

Henüz byte seviyesinde protokol kararı verilmemiştir. Tasarımda aşağıdaki alanlar bulunmalıdır:
- protocol_version
- source_id (P4, ekran veya istemci)
- destination_id
- message_type (read, command, response, event, heartbeat, discovery)
- request_id / command_id
- sequence_number
- payload_length
- payload
- CRC/checksum
- gerektiğinde state_version ve timestamp/uptime

Ekranların istekleri P4'e yöneltilir. Saha cihazlarına adresli mesajları P4 gönderir. Slave cihazlar kendiliklerinden hatta veri basmaz; yalnızca P4'ün sorgusuna yanıt verir veya protokolde P4'ün tahsis ettiği zaman/izin içinde cevap verir.

## 10. Doğrulama planı — henüz yapılmadı

Bu mimari kayıt bir tasarım kararıdır; çalışan sistem veya test edilmiş sonuç değildir. Aşağıdaki testler yapılmadan donanım/yazılım `DOĞRULANDI` veya `KARARLI` olarak işaretlenmeyecektir.

1. P4 + iki slave ile tek-master sorgu/yanıt ve adres çakışması testi.
2. 10 cihaz, 15 m omurga ve yaklaşık 1 m stub düzeniyle düşük baud hızında CRC/timeout testi.
3. İki bölgesel ekranın aynı anda istek oluşturması; P4 kuyruğu ve yanıt eşlemesi testi.
4. HA bağlantısını kesip RS485 yerel kontrolünün sürdüğünü doğrulama.
5. HA geri geldiğinde olay kuyruğunun sıra numarasıyla aktarılması ve onaylanmış kayıtların tekrar edilmemesi.
6. Mikro modülde enerji kesme/geri verme; kalıcı kayıt, CRC ve fiziksel sensör kontrolüyle güvenli açılış testi.
7. P4 enerji kesme/geri verme; cihaz kataloğu, yerel olay kuyruğu ve HA senkronizasyonunun geri yüklenmesi.
8. Waveshare modelinin gerçek çalışma modunu doğrulama; HA'dan gelen baytların P4 izni olmadan A/B hattına çıkmadığını kanıtlama.
9. Tekrarlanan komut, eski durum paketi, yanlış CRC, timeout, cihaz kaybı ve adres çakışması hata enjeksiyon testleri.

Her başarılı kod sürümü, gerçek test logu ve log yorumu ilgili görev/sürüm klasöründe saklanacaktır. Henüz test edilmemiş bu mimari için örnek/temsili log, gerçek test kanıtı gibi kaydedilmeyecektir.

## 11. Açık teknik kararlar

- Waveshare 2-CH RS485 TO ETH (B) cihazının bu mimarideki kesin rolü ve güvenli entegrasyon modu.
- RS485 transceiver modelleri, unit-load toplamı, bias ve iki uç terminasyonunun devre tasarımı.
- P4 kartında kullanılacak RS485 UART/pinleri, Ethernet yolu ve kalıcı depolama ortamı.
- Mikro modüllerin kalıcı bellek türü ve aktüatör bazında güvenli enerji dönüşü politikası.
- HA ile P4 arasındaki uygulama protokolü (ör. MQTT, native TCP veya başka bir tanımlı API).
- Paket formatı, baud hızı, timeout, retry ve cihaz keşif kuralları.

## 12. Karar özeti

**P4 tek RS485 master ve trafik koordinatörüdür. Ekranlar bölgesel yazılım mantığını yürütür. Mikro modüller yerel kontrol ve kalıcı durum kaydının sahibidir. P4 merkezi yedek ve olay kuyruğu tutar. HA uzun süreli kayıt ve üst seviye otomasyon sağlar. HA kesintisi saha kontrolünü durdurmaz. Enerji dönüşünde mikro modüller kayıtlı durumu fiziksel geri bildirim ve emniyet koşullarıyla doğrular. Waveshare'in aynı hatta ikinci master etkisi yaratmasına izin verilmez.**

Bu karar tasarım temelidir; donanım uyumluluğu ve test sonuçları geldikçe açık teknik kararlar ayrıca kapatılacaktır.
