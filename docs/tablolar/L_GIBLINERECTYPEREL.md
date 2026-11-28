---
hide:
  - navigation
---

# L_GIBLINERECTYPEREL

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GIBLINERECTYPEREL</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GIBDOCLINETYPREF`<span class="ty">int?</span> |  |
| 3 | `GIBRECTYPREF`<span class="ty">int?</span> | GİB kayıt türü referansı<span class="en">GIB record type reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GIBLINERECTYPEREL_I1 | evet | `LOGICALREF` |
