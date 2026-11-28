---
hide:
  - navigation
---

# L_GIBLNSBRCTYPREL

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GIBLNSBRCTYPREL</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GIBLINERECTYPRELREF`<span class="ty">int?</span> |  |
| 3 | `GIBSUBRECTYPREF`<span class="ty">int?</span> | GİB alt kayıt türü referansı<span class="en">GIB sub-record type reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GIBLNSBRCTYPREL_I1 | evet | `LOGICALREF` |
