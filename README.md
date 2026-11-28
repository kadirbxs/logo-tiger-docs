# Logo Tiger 3 Veritabanı Rehberi

Logo Tiger 3 / Tiger 3 Enterprise için TR+EN veritabanı dokümantasyonu: tablolar, alanlar, fiş türü kodları (TRCODE, IOCODE, MODULENR, SIGN…), ilişkiler ve indexler.

Site: https://kadirbxs.github.io/logo-tiger-docs/

- Yalnızca şema, alan açıklamaları ve kod anlamları yayınlanır; hiçbir şirket verisi içermez.
- Fiş türü kodları, fişler arası bağlantılar üzerinden gerçek bir veritabanında doğrulanmıştır.

## Yapı

| Klasör | İçerik |
|---|---|
| `extract/` | Salt-okunur veri çıkarma ve doğrulama scriptleri. Ham çıktılar git'e girmez. |
| `data/` | Tek doğru kaynak: tablo, alan, açıklama ve kod verisi |
| `tools/` | Veriyi içe alma, sayfa üretme ve kontrol araçları |
| `docs/` | MkDocs Material sitesi |

## Yerelde çalıştırma

```bash
python -m venv .venv && .venv/Scripts/pip install -r requirements.txt
python tools/ingest.py && python tools/gen_pages.py
python tools/check.py
mkdocs serve
```

## Lisans

- İçerik (`docs/`, `data/`): [CC BY 4.0](LICENSE-CONTENT)
- Kod (`tools/`, `extract/`): [MIT](LICENSE)
- Alan açıklamalarının bir bölümü ugurozpinar/Logo çalışmasından uyarlanmıştır (Apache-2.0). Ayrıntılar için [NOTICE](NOTICE) dosyasına bakın.

Logo ve Tiger, Logo Yazılım'ın ticari markalarıdır. Bu proje Logo Yazılım ile bağlantılı değildir.
