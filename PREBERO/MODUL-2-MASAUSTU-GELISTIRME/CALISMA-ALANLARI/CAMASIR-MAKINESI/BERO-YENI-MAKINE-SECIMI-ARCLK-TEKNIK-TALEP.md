# BERO yeni çamaşır makinesi seçimi — Arçelik teknik görüşme talebi

**Kayıt tarihi:** 2026-12-16  
**Durum:** TASLAK / SATIN ALMA ÖNCESİ BEKLEMEDE  
**Kullanım zamanı:** BERO için yeni çamaşır makinesi satın alma/tedarik kararı gündeme geldiğinde Arçelik'e gönderilecek.  
**Önemli proje ayrımı:** Mevcut çamaşır makinesi yalnızca PREBERO araştırma ve uzun dönem veri toplama platformudur. BERO'ya kurulmayacaktır. BERO için ileride ayrı ve yeni bir makine seçilecektir. Bu kayıt, BERO'nun yeni makine seçim sürecine aittir.

## Amaç

BERO'ya entegre edilecek yeni Arçelik çamaşır makinesinde, makinenin kendi elektronik kartları arasındaki haberleşmeyi **pasif olarak dinleyerek** erişilebilir çalışma verilerini okumak istiyoruz. Makineye komut göndermek, kontrol yazılımını değiştirmek veya güvenlik mekanizmalarını devre dışı bırakmak hedeflenmemektedir.

Haberleşme biçimi henüz UART olarak varsayılmamıştır. UART, RS485, tek telli seri haberleşme veya üreticinin kullandığı başka bir arayüz olabilir. Fiziksel arayüz, elektriksel seviyeler ve protokol seçilen modelin dokümantasyonu ve ölçümüyle doğrulanacaktır.

## Arçelik'e gönderilecek e-posta taslağı

**Konu:** BERO Akıllı Ev Projesi – Çamaşır Makinesi Haberleşme Arayüzü ve Model Önerisi Talebi

Merhaba,

Ev otomasyonu, enerji izleme ve cihaz davranışlarının analizine yönelik geliştirmekte olduğumuz **BERO** projesi kapsamında Arçelik ile teknik bir iş birliği olanağını değerlendirmek istiyoruz.

BERO, evdeki elektrikli cihazların enerji tüketimini ve çalışma davranışlarını izleyen, analiz eden ve ev otomasyon sistemiyle bütünleştiren modüler bir sistemdir.

Çamaşır makinesi özelinde iki aşamalı bir geliştirme çalışmamız bulunuyor:

### 1. PREBERO – Araştırma ve geliştirme aşaması

Mevcut bir çamaşır makinesinden akım, güç, ses ve titreşim verileri toplayarak makinenin çalışma programlarını ve operasyon aşamalarını tanımaya yönelik bir model geliştiriyoruz.

Amacımız; makinenin su alma, tambur hareketi, ısıtma, durulama, sıkma gibi çalışma aşamalarını ve farklı programların davranışlarını veriler üzerinden tanımlayabilmek.

### 2. BERO – Yeni makine entegrasyonu

BERO sisteminde kullanılmak üzere yeni bir Arçelik çamaşır makinesi seçmeyi düşünüyoruz.

Bu aşamada özellikle makinenin kontrol kartları arasındaki haberleşmenin pasif olarak izlenebilmesiyle ilgileniyoruz. Haberleşme altyapısının teknik olarak uygun olması durumunda ESP32 tabanlı bir donanımla verileri yalnızca dinleyerek okumak istiyoruz.

Makineye komut göndermek veya mevcut kontrol yazılımına müdahale etmek hedefimiz değildir. Önceliğimiz, makinenin çalışma durumu ve program aşamaları hakkında erişilebilir bilgileri güvenli biçimde okuyabilmektir.

### Arçelik'ten teknik olarak rica ettiklerimiz

1. Haberleşme hatları pasif olarak izlenmeye uygun olan çamaşır makinesi modellerinin önerilmesi.
2. Ana kontrol kartı ile ekran/kullanıcı arayüzü arasındaki haberleşme altyapısının (UART, RS485, tek telli seri haberleşme veya kullanılan diğer protokoller) paylaşılması.
3. Uygun olması halinde haberleşme protokolü, veri paketleri ve teknik bağlantı dokümantasyonuna erişim.
4. Makinenin program, çalışma aşaması, sıcaklık, devir ve hata durumları gibi bilgilerinin elektronik arayüz üzerinden okunup okunamayacağının açıklanması.
5. Bu tür bir Ar-Ge çalışması için teknik açıdan uygun gördüğünüz model veya ürün ailesinin önerilmesi.
6. Gerekirse teknik ekibinizle görüşerek projenin kapsamının değerlendirilmesi.

BERO projesinin amacı, Arçelik cihazlarının mevcut çalışma güvenliğini ve kontrol mekanizmasını değiştirmek değil; cihazlardan elde edilebilen verileri kullanarak daha gelişmiş enerji izleme, durum analizi ve akıllı ev otomasyonu geliştirmektir.

Gerekli görülmesi halinde teknik ayrıntıları ve geliştirme mimarisini ekibinizle paylaşabiliriz. Gizlilik anlaşması kapsamında teknik doküman incelemesine de açığız.

Konuyla ilgili teknik ekibinizin değerlendirmesini ve model önerilerinizi rica ederiz.

Saygılarımızla,

**BERO Projesi**

## Model seçiminde teknik kontrol listesi

- [ ] Modelin tam ticari adı ve ürün kodu kaydedildi.
- [ ] Ana kontrol kartı ve kullanıcı arayüzü kartı parça numaraları belirlendi.
- [ ] Kartlar arası fiziksel haberleşme hattı belirlendi.
- [ ] Protokol ve elektriksel sinyal seviyeleri üretici dokümanı veya güvenli ölçümle doğrulandı.
- [ ] Pasif dinleme için uygun bağlantı yöntemi teyit edildi.
- [ ] Haberleşme verisinde program/aşama/durum/hata bilgilerinin bulunup bulunmadığı belirlendi.
- [ ] Üretici onayı, garanti ve servis koşulları değerlendirildi.
- [ ] ESP32 ile yalnızca alıcı/dinleyici prototipinin güvenli şekilde uygulanabilirliği incelendi.

## Teknik ve güvenlik sınırları

- TX/RX ifadesi belirli bir UART protokolü olduğu anlamına gelmez; arayüz keşfedilmeden bağlantı yapılmaz.
- Kart üzerindeki lojik seviyeler ölçülmeden ESP32 GPIO pinlerine doğrudan bağlantı yapılmaz.
- Şebeke gerilimi bulunan kartlarda ölçüm ve bağlantı, uygun izolasyon ve yetkin elektriksel güvenlik prosedürleri olmadan yapılmaz.
- İlk prototip yalnızca pasif dinleme yapar; hatta veri göndermez.
- Üreticinin izni, servis/garanti koşulları ve güvenli bağlantı yöntemi satın alma öncesinde netleştirilir.

## Süreç notu

Bu kayıt bir iletişim ve model seçimi hazırlığıdır. Arçelik'e henüz gönderilmemiştir; herhangi bir model önerisi, protokol erişimi veya üretici onayı alınmış değildir. BERO için makine satın alma gündeme geldiğinde bu taslak güncellenip gönderilecektir.
