# GitHub Actions doğrulaması — Run #32

- **Tarih:** 2026-11-28
- **Workflow run:** [46173451043](https://github.com/bakbalik-win11/BERO/actions/runs/46173451043)
- **Doğrulanan commit:** `53442fe67a1890490a805b07332494b04156633a`
- **Job:** Markdown links and YAML syntax
- **Job sonucu:** success

## Gerçek CI çıktısı

```text
test_duplicate_explicit_key_is_rejected ... ok
test_duplicate_key_inside_merged_anchor_is_rejected ... ok
test_esphome_custom_tags_are_accepted ... ok
test_explicit_key_can_override_merged_value ... ok
test_multiple_merge_sources_are_accepted ... ok

Ran 5 tests in 0.002s
OK

Markdown files checked: 146
Relative Markdown links checked: 158
YAML files parsed: 16
PASS: repository Markdown links and YAML syntax are valid.
Scope: local relative links and YAML syntax only; no ESPHome build or hardware test.
```

## Yorum

- Beş YAML loader regresyon testi geçti.
- 146 Markdown dosyası, 158 yerel göreli bağlantı ve 16 YAML dosyası denetlendi.
- Yerel Markdown bağlantıları ve YAML sözdizimi bu commit için geçerlidir.
- Bu CI işi ESPHome derlemesi yapmaz; ESP32'ye yükleme, Home Assistant davranışı, sensör doğruluğu veya fiziksel güvenlik testi değildir.
- Run #32, kod inceleme belgesinin eklendiği sonraki commit'ten önceki `53442fe...` commit'ini doğrulamıştır. Yeni eklenen kod inceleme dosyası ve sonraki DURUM güncellemesi henüz bu run'ın kapsamına dahil değildir; bunlar için yeni CI çalışması gerekir.
