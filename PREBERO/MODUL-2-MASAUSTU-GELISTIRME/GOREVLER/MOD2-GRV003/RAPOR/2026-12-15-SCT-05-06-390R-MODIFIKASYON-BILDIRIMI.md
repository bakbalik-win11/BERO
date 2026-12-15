# SCT-05/06 — 390 Ω direnç modifikasyonu / 2026-12-15

## Amaç
SCT013 100 A / 1 V gerilim çıkışlı akım trafosunu, çekirdek ve sarım yapısını değiştirmeden kart üzerindeki dirençleri değiştirerek 5–6 A / 1 V hedefli sensör adayına uyarlamak.

## Kullanıcı tarafından bildirilen fiziksel işlem
- Orijinal kartta bulunan 220 Ω (işaret: 2200) ve 22 Ω (işaret: 22R0) SMD dirençlerin söküldüğü bildirildi.
- Bu iki direnç yerine tek 390 Ω direnç takıldığı bildirildi.
- Hedef konfigürasyon: 5–6 A primer akımda yaklaşık 1 V RMS sekonder çıkış.

## Görsel kanıt sınırı
Sohbette 2026-12-15 tarihinde paylaşılan yakın plan fotoğraf üzerinde 2200 ve 22R0 işaretli iki eski direnç hâlâ takılı görünmektedir. Bu nedenle fotoğraf işlem öncesi durum olarak değerlendirilmiştir; 390 Ω montajının görsel kanıtı değildir. İşlem sonrası fotoğraf henüz arşivlenmemiştir.

## Doğrulama durumu
- Fiziksel modifikasyon: Kullanıcı beyanına göre yapıldı.
- Montaj sonrası fotoğraf: Bekliyor.
- Enerjisiz direnç değeri, lehim köprüsü/pad kontrolü ve sekonder sürekliliği: Bekliyor.
- Kontrollü primer akım basamaklarında sekonder Vrms ölçümü: Bekliyor.
- 5–6 A / 1 V hedef kabulü: Bekliyor.
- BERO yazılımı/katsayısı: Bu fiziksel değişiklik nedeniyle değiştirilmedi.

## Güvenlik
Akım trafosunun sekonder/burden devresi primerden akım geçerken açık devre bırakılmamalıdır. Elektriksel test yalnız uygun izolasyonlu, kontrollü düzende yapılmalıdır. ADC veya BERO bağlantısına geçmeden önce sekonder çıkış seviyesi ve analog giriş sınırları doğrulanmalıdır.

## Sonraki adım
Montaj sonrası fotoğrafı ve enerjisiz kontrolleri kaydet; ardından bilinen primer akım noktalarında referans akım, sekonder Vrms, frekans ve ölçüm cihazı bilgilerini kaydet. 5–6 A noktasında yaklaşık 1 V RMS ve ara noktalarda tekrarlanabilir/doğrusal davranış görülmeden sensörü doğrulanmış kabul etme.
