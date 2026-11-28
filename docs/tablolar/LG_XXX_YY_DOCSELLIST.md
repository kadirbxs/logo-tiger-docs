---
hide:
  - navigation
---

# DOCSELLIST

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DOCSELLIST</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DOCGROUP`<span class="ty">smallint?</span> |  |
| 3 | `XMLOPTYPE`<span class="ty">smallint?</span> |  |
| 4 | `DOCTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 5 | `TRCODE`<span class="ty">smallint?</span> |  |
| 6 | `SELDOC`<span class="ty">smallint?</span> |  |
| 7 | `SELTR`<span class="ty">smallint?</span> |  |
| 8 | `CROSS_`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DOCSELLIST_I1 | evet | `LOGICALREF` |
| I021_06_DOCSELLIST_I2 |  | `DOCTYPE`, `TRCODE` |
