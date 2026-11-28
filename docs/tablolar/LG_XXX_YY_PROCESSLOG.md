---
hide:
  - navigation
---

# PROCESSLOG

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PROCESSLOG</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CURRENTDATE`<span class="ty">datetime?</span> |  |
| 3 | `CURRENTTIME`<span class="ty">int?</span> |  |
| 4 | `DATATYPE`<span class="ty">smallint?</span> |  |
| 5 | `GENEXP`<span class="ty">smallint?</span> |  |
| 6 | `ACTION_`<span class="ty">smallint?</span> |  |
| 7 | `MAINDOC`<span class="ty">smallint?</span> |  |
| 8 | `MAINREF`<span class="ty">int?</span> |  |
| 9 | `MESSSAGESTR`<span class="ty">varchar(251)?</span> | Mesaj metni<span class="en">Message text</span> |
| 10 | `DETAILSTR`<span class="ty">varchar(251)?</span> | Ayrıntı<span class="en">Details</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PROCESSLOG_I1 | evet | `LOGICALREF` |
