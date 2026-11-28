# Repository Integrity — CI Doğrulama Kaydı

**Tarih:** 2026-11-28  
**Workflow:** `Repository integrity`  
**Run:** #15  
**Run ID:** `46171474981`  
**Denetlenen commit:** `7994b6003d1d9fc576369773836166028a3c955f`  
**Sonuç:** PASS

## 1. Çalıştırılan testler

Komut:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions çıktısı:

```text
test_duplicate_explicit_key_is_rejected ... ok
test_duplicate_key_inside_merged_anchor_is_rejected ... ok
test_esphome_custom_tags_are_accepted ... ok
test_explicit_key_can_override_merged_value ... ok
test_multiple_merge_sources_are_accepted ... ok

Ran 5 tests in 0.004s

OK
```

## 2. Depo bütünlük denetimi

Komut:

```bash
python scripts/check_repo_integrity.py
```

GitHub Actions çıktısı:

```text
Markdown files checked: 141
Relative Markdown links checked: 151
YAML files parsed: 16
PASS: repository Markdown links and YAML syntax are valid.
Scope: local relative links and YAML syntax only; no ESPHome build or hardware test.
```

## 3. Teknik yorum

- Açıkça yinelenen YAML anahtarı reddediliyor.
- Geçerli YAML merge ile miras alınan değerin açıkça değiştirilmesi kabul ediliyor.
- Birden fazla merge kaynağı kabul ediliyor.
- Merge anchor'ının kendi içindeki yinelenen açık anahtar reddediliyor.
- ESPHome `!secret` ve `!lambda` etiketleri sözdizimi denetiminden geçiyor.
- Depodaki 141 Markdown dosyasının 151 göreli bağlantısı mevcut dosya/klasör hedefine çözülüyor.
- 16 YAML dosyası PyYAML ile ayrıştırılıyor.

**PASS sınırı:** Bu sonuç yalnızca yukarıdaki beş regresyon testi, yerel Markdown göreli bağlantıları ve YAML sözdizimi içindir. ESPHome firmware derlemesi, pin/elektrik güvenliği, OTA yüklemesi veya fiziksel donanım davranışı doğrulanmış değildir. Harici URL erişimi ve Markdown başlık (#anchor) hedefleri de bu kontrolün kapsamı dışındadır.

## 4. Kaynak

GitHub Actions run: https://github.com/bakbalik-win11/BERO/actions/runs/46171474981
