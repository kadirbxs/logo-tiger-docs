---
hide:
  - navigation
---

# L_GIBRECTYPE

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GIBRECTYPE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GIBCODE`<span class="ty">varchar(21)?</span> | GİB kodu<span class="en">Revenue administration (GIB) code</span> |
| 3 | `GIBDEF`<span class="ty">varchar(101)?</span> | GİB açıklaması<span class="en">Revenue administration (GIB) description</span> |
| 4 | `FCTYPE`<span class="ty">smallint?</span> |  |
| 5 | `SUBRECUSETYPE`<span class="ty">smallint?</span> |  |
| 6 | `CONSTSUBRECTYPREF`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GIBRECTYPE_I1 | evet | `LOGICALREF` |
