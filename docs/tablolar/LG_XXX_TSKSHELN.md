---
hide:
  - navigation
---

# TSKSHELN

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_TSKSHELN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TSLEVEL`<span class="ty">smallint?</span> |  |
| 3 | `TSPROCESSNAME`<span class="ty">varchar(101)?</span> |  |
| 4 | `TSPROCESSID`<span class="ty">int?</span> |  |
| 5 | `TSPARAMS`<span class="ty">varchar(251)?</span> |  |
| 6 | `TSWAITTIME`<span class="ty">smallint?</span> |  |
| 7 | `TSBEGINALERT`<span class="ty">smallint?</span> |  |
| 8 | `TSENDALERT`<span class="ty">smallint?</span> |  |
| 9 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 10 | `TASKREF`<span class="ty">int?</span> |  |
| 11 | `OLDTASK`<span class="ty">varchar(25)?</span> |  |
| 12 | `APPROXTIME`<span class="ty">varchar(25)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_TSKSHELN_I1 | evet | `LOGICALREF` |
| I021_TSKSHELN_I2 | evet | `TASKREF`, `LINENR`, `LOGICALREF` |
