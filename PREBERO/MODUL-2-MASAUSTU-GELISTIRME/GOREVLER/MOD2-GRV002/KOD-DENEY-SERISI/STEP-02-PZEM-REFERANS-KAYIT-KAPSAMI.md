# STEP-02 — PZEM referans kayıt kapsamı kontrolü

- **Proje:** PREBERO / MOD2-GRV002
- **Durum:** BEKLİYOR — bu adımda BERO YAML değişikliği yapılmayacak.
- **Yük:** Sabit 100 W akkor ampul
- **Amaç:** STEP-01'deki referans sorununun tekrar etmemesi için PZEM'in gereken telemetriyi birkaç dakika boyunca HA history içine gerçekten yazdığını doğrulamak.

## Kontrol edilecek entity'ler

Aynı PZEM cihazından aşağıdaki değerlerin tamamı test boyunca erişilebilir ve zaman damgalı olmalıdır:

- Gerilim (V)
- Akım (A)
- Aktif güç (W)
- Güç faktörü (PF)
- Frekans (Hz), entity mevcutsa

## Uygulama

1. 100 W akkor ampulü sabit tut; test boyunca anahtarlama veya yük değişimi yapma.
2. PZEM ve BERO kayıtlarını aynı birkaç dakikalık zaman aralığında başlat.
3. Home Assistant history'de PZEM V/I/P/PF değerlerinin tek kayıtla sınırlı kalmadığını, tekrar eden yayınların kaydedildiğini kontrol et.
4. Her entity için kayıt sayısı, ilk/son timestamp ve unavailable/unknown boşluklarını not et.
5. PZEM frekans entity'si yoksa veya unavailable ise bunu eksik veri olarak kaydet; değer üretme.
6. PZEM'in kayıtları eksikse önce HA recorder/entity geçmişi sorununu çöz; BERO ölçüm kodunda değişiklik yapma.

PZEM'in nominal 5 saniyelik yayın düzeni referans alınabilir; asıl kabul ölçütü, test süresinde tekrar eden zaman damgalı değerlerin gerçekten history'ye yazılmasıdır.

## Çıkış

Kısa bir kontrol raporu:
- Test başlangıç/bitiş zamanı (UTC ve gerekirse yerel saat)
- Yük bilgisi
- Her PZEM entity'sinin kayıt sayısı ve kapsadığı zaman aralığı
- Unavailable/unknown aralıkları
- BERO ve PZEM saatlerinin eşleştirilmesinde gözlenen fark

## Başarı koşulu

Gerilim, akım, aktif güç ve PF için aynı birkaç dakikalık aralıkta tekrarlanan PZEM history kayıtları elde edilmesi. Frekans varsa aynı şekilde kaydedilir; yoksa STEP-02 başarısını tek başına engellemez ancak eksikliği belirtilir.

**STEP-02 tamamlanmadan STEP-03 YAML'ına geçilmez.**
