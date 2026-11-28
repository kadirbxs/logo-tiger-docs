---
hide:
  - navigation
---

# WFTASKPER

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WFTASKPER</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PERIODTYPE`<span class="ty">smallint?</span> | Periyot türü<span class="en">Period type</span> |
| 3 | `PERIOD`<span class="ty">smallint?</span> |  |
| 4 | `WEEKDAYS`<span class="ty">smallint?</span> |  |
| 5 | `MONTHDAYS`<span class="ty">smallint?</span> | Ayın günleri<span class="en">Days of the month</span> |
| 6 | `PERIODENDDATE`<span class="ty">datetime?</span> | Periyot bitiş tarihi<span class="en">Period end date</span> |
| 7 | `NONWORKDAYS`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WFTASKPER_I1 | evet | `LOGICALREF` |
