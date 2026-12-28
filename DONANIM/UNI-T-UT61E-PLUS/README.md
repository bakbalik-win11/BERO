# UNI-T UT61E+ — Donanım Kaydı

- **Üretici:** UNI-T
- **Model:** UT61E+
- **Kategori:** Dijital multimetre (DMM)
- **Envanter durumu:** MEVCUT — kullanıcı 2026-12-28 tarihinde cihazın kendisinde bulunduğunu açıkça teyit etti.
- **Kayıt kaynağı:** Kullanıcı beyanı. Seri numarası, donanım revizyonu, aksesuarlar ve kalibrasyon sertifikası henüz kaydedilmedi.
- **Kullanım alanı:** BERO Modül 2 masaüstü laboratuvarında düşük gerilim AC mV/V ve DC ölçümleri; SCT akım trafosu sekonder/burden çıkışının ADC'den bağımsız ölçümü.
- **İlgili çalışma:** [MOD2-GRV003 — SCT akım aralığı ve sinyal kalitesi](../../PREBERO/MODUL-2-MASAUSTU-GELISTIRME/GOREVLER/MOD2-GRV003/GOREV.md).

## SCT013 gerilim-akım karakterizasyonunda kullanım

Bu deneyde ESP32, ADS1115 ve BERO yazılımı kullanılmadan:
- **X ekseni:** PZEM ile ölçülen primer akım (A).
- **Y ekseni:** UT61E+ ile SCT013 sekonder/burden uçlarında ölçülen AC RMS gerilim (V).
- Her yük basamağında yük kararlı hale geldikten sonra PZEM akımı ve UT61E+ AC gerilimi birlikte kaydedilir.
- Ölçüm kademesi, gösterge çözünürlüğü, frekans ve yük notu ham tabloya eklenir.
- Sonuçlar akım-gerilim grafiğinde incelenir; doğrusallık, sapma ve olası doyum değerlendirilir.

## Ölçüm sınırları ve güvenlik

- Kullanılacak AC ölçüm kademesi ve üretici doğruluk koşulları cihazın resmi UT61E+ kullanım kılavuzundan teyit edilmelidir.
- Bu DMM kalibrasyon sertifikalı laboratuvar standardı olarak kabul edilmez; bağımsız karşılaştırma ölçü aletidir.
- Yalnızca CT'nin güvenli, düşük gerilimli sekonder/burden çıkışında AC voltaj ölçümü yapılır. DMM probları voltaj girişlerinde olmalı; akım girişleri kullanılmamalıdır.
- CT sekonder/burden yolu primer akımı varken kesinlikle açık devre bırakılmaz. Bağlantı değişiklikleri enerjisiz durumda yapılır.
- Sensörün sekonder/burden devresi, direnç güç sınırı ve hedef akım aralığı doğrulanmadan 15 A testi yapılmaz.

## Önceki kayıtlarla ilişki

Önceki MOD2-GRV002 deney planlarında UT61E+ “satın alma adayı / teslim bekleniyor” olarak yazılmıştı. Bu ifade tarihsel plan durumudur ve kullanıcının 2026-12-28 tarihli fiziksel sahiplik teyidiyle güncelliğini yitirmiştir. Bu donanım kaydı mevcut envanter durumunu esas alır.

## Eksik envanter alanları

- Seri numarası / cihaz kimliği
- Donanım revizyonu
- Prob ve aksesuar listesi
- Kılavuz/revizyon doğrulaması
- Kalibrasyon durumu veya sertifikası

Bu alanlar kanıt sağlandığında doldurulacaktır; şimdilik varsayım yapılmamıştır.
