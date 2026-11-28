# Repository Integrity — Run #29

- **Tarih:** 2026-11-28
- **Workflow:** Repository integrity
- **Run:** [GitHub Actions #29](https://github.com/bakbalik-win11/BERO/actions/runs/46173375529)
- **Commit:** `c2a5960e5fdc22832c32f95c567fb16b40d5e4f6`
- **Durum:** PASS

## Gerçek CI çıktısı

```text
Ran 5 tests in 0.002s
OK
Markdown files checked: 145
Relative Markdown links checked: 158
YAML files parsed: 16
PASS: repository Markdown links and YAML syntax are valid.
Scope: local relative links and YAML syntax only; no ESPHome build or hardware test.
```

## Yorum

- Beş YAML loader regresyon testi geçti.
- 145 Markdown dosyası ve 158 yerel göreli bağlantı kontrol edildi.
- 16 YAML dosyası sözdizimi kontrolünden geçti.
- MOD2-GRV002 sonuç raporu, görev/plan bağlantıları ve PREBERO durum bağlantıları doğrulandı.
- Bu CI çalışması ESPHome derlemesi, cihaza yükleme, sensör kalibrasyonu, elektriksel güvenlik veya fiziksel donanım davranışını doğrulamaz.

## Önceki bağlantı düzeltmesi

Run #23, yeni MOD2-GRV002 rapor bağlantısının yanlış göreli yola yöneltilmesi nedeniyle başarısız oldu. Bağlantı düzeltildikten sonra Run #25, #27 ve #29 başarılı oldu. Run #23 tarihsel başarısızlık kaydı olarak korunur.
