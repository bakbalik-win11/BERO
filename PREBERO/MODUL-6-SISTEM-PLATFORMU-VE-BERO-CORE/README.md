# Modül 6 — Sistem Platformu ve BERO Core

## Modülün rolü

BERO'nun Home Assistant'tan bağımsız çekirdek servislerini, Raspberry Pi tabanlı sunucu yerleşimini, yerel haberleşme/test altyapısını ve ekran/terminal rollerini tasarlamak ve aşamalı olarak doğrulamak.

Home Assistant ayrı bir sistem ve entegrasyon katmanıdır; BERO Core'un çalışması HA'ya bağlı olmayacaktır. Bu modül, mevcut PREBERO ölçüm deneylerini değiştirmez ve MOD2 görevlerinin yerine geçmez.

## Yaşam döngüsü durumu

**HAZIRLIK** — mimari ve geçiş planı açıldı; fiziksel kurulum ve yazılım testleri yapılmadı.

Son güncelleme: 2026-12-30. Dayanak: kullanıcıyla kararlaştırılan donanım yerleşimi ve geçiş sırası.

## Çalışma alanları

- Hedefler: `HEDEFLER.md`
- Görevler: `GOREVLER/`
- Mimari: `MIMARI/BERO-CORE-HEDEF-MIMARISI.md`
- Modül tarihçesi: `TARIHCE.md`

## Görev listesi

| Görev kimliği | Amaç | Durum | Ana kayıt |
|---|---|---|---|
| MOD6-GRV001 | 2 GB Pi 4 üzerinde yeni HA kurulumu ve geçiş doğrulaması | AÇIK / plan | [GOREV.md](GOREVLER/MOD6-GRV001/GOREV.md) |
| MOD6-GRV002 | USB–RS485 adaptörüyle Modbus RTU laboratuvar testleri | AÇIK / plan | [GOREV.md](GOREVLER/MOD6-GRV002/GOREV.md) |
| MOD6-GRV003 | Argon Pi 4 8 GB üzerinde BERO Core dönüşümü | BEKLEMEDE / HA geçiş kapısına bağlı | [GOREV.md](GOREVLER/MOD6-GRV003/GOREV.md) |
| MOD6-GRV004 | Ekran ve terminal donanım envanteri; rol/konum kararı yok | AÇIK / envanter | [GOREV.md](GOREVLER/MOD6-GRV004/GOREV.md) |\n| MOD6-GRV005 | ESP32-S3 SuperMini ile tekli sesli asistan prototipi | AÇIK / donanım teyidi bekliyor | [GOREV.md](GOREVLER/MOD6-GRV005/GOREV.md) |

## Donanım ve veri ilişkileri

Ortak donanım kayıtları `DONANIM/` ve fiziksel cihaz envanteri `ENVANTER/` altında tek kaynak olarak tutulur. Modül görevleri bu kayıtlara referans verir; donanım tanımları burada kopyalanmaz.

İlgili mimari ve donanım rol kaydı:
- [BERO Core hedef mimarisi](MIMARI/BERO-CORE-HEDEF-MIMARISI.md)
- [Ekran ve terminal rol planı](../../../DONANIM/BERO-EKRAN-VE-TERMINAL-ROL-PLANI.md)

## Yeni çalışma kuralı

Her görev kendi `GOREV.md`, sürümlü kod (gerekiyorsa), `LOG/` ve `RAPOR/` kayıtlarını taşır. Donanım kurulumları, derleme, yükleme ve fiziksel testler ayrı ayrı raporlanır. Test edilmemiş hiçbir bileşen DOĞRULANDI/KARARLI olarak işaretlenmez.
