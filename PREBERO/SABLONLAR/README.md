# PREBERO — Ortak şablon merkezi

Bu klasör, PREBERO içindeki tüm modüller ve görevler için ortak dokümantasyon başlangıç noktasıdır. Yeni bir modül veya görev açılırken ilgili şablon buradan kopyalanır; şablonun kendisi deney kaydı olarak kullanılmaz.

## Şablonlar

- [Modül giriş dosyası](MODUL-README-SABLONU.md)
- [Görev tanımı](GOREV-SABLONU.md)
- [Deney raporu](DENEY-RAPOR-SABLONU.md)
- [İmalat kaydı](IMALAT-SABLONU.md)
- [Modül tarihçesi kaydı](TARIHCE-SABLONU.md)
- [Kod/YAML başlığı](KOD-BASLIK-SABLONU.md)

## Kullanım kuralları

1. Yeni modül açılırken önce modül klasörü, `README.md`, `HEDEFLER.md`, `GOREVLER/`, `IMALAT/` ve `TARIHCE.md` oluşturulur.
2. Her görev benzersiz bir kimlik alır: ör. `MOD3-GRV001`. Görev kimliği sonradan değiştirilmez.
3. Her görevde `GOREV.md` bulunur. Kod/YAML değiştikçe yeni sürüm dosyası açılır; eski sürümün üzerine yazılmaz.
4. Her sürümün gerçek test kanıtı kendi `LOG/` ve `RAPOR/` alanında tutulur. Ham veri değiştirilmeden korunur.
5. Her kod/YAML başlığında amaç, donanım ve gerçek bağlantılar, beklenen davranış, sürüm ve test durumu bulunur.
6. Başarılı testlerde gerçek log örneği ve satırların yorumu rapora eklenir. Başarısız ve sonuçsuz testler de korunur.
7. Modül tarihçesi ayrıntılı raporları kopyalamaz; öğrenilenleri ve kararları özetleyerek kanıt dosyalarına bağlantı verir.
8. Modülün güncel ilerlemesi yalnızca `PREBERO/DURUM.md` üzerinden takip edilir.

Modül 2 içindeki `SABLONLAR/` klasörü, o modüle özgü ayrıntılı kod ve deney raporu şablonlarını korur. Bu ortak klasör onları silmez veya geçersiz kılmaz.
