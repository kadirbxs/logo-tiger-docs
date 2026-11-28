---
hide:
  - navigation
---

# CLCTNPARAM

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CLCTNPARAM</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>23</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CLLOGOID`<span class="ty">varchar(25)?</span> |  |
| 3 | `CLREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 4 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 5 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 6 | `AMOUNT`<span class="ty">float?</span> |  |
| 7 | `OPTYPE`<span class="ty">smallint?</span> |  |
| 8 | `ISGRP`<span class="ty">smallint?</span> |  |
| 9 | `EINVTYPE1`<span class="ty">smallint?</span> |  |
| 10 | `EINVTYPE2`<span class="ty">smallint?</span> |  |
| 11 | `EINVTYPE3`<span class="ty">smallint?</span> |  |
| 12 | `EINVTYPE4`<span class="ty">smallint?</span> |  |
| 13 | `EINVTYPE5`<span class="ty">smallint?</span> |  |
| 14 | `EINVTYPE6`<span class="ty">smallint?</span> |  |
| 15 | `EINVTYPE7`<span class="ty">smallint?</span> |  |
| 16 | `EINVTYPE8`<span class="ty">smallint?</span> |  |
| 17 | `EINVTYPE9`<span class="ty">smallint?</span> |  |
| 18 | `EINVTYPE10`<span class="ty">smallint?</span> |  |
| 19 | `EINVTYPE11`<span class="ty">smallint?</span> |  |
| 20 | `EINVTYPE12`<span class="ty">smallint?</span> |  |
| 21 | `EINVTYPE13`<span class="ty">smallint?</span> |  |
| 22 | `EINVTYPE14`<span class="ty">smallint?</span> |  |
| 23 | `EINVTYPE15`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CLCTNPARAM_I1 | evet | `LOGICALREF` |
