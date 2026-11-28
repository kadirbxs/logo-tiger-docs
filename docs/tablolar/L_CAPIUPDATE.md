---
hide:
  - navigation
---

# L_CAPIUPDATE

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIUPDATE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 3 | `HR`<span class="ty">smallint?</span> |  |
| 4 | `MIN_`<span class="ty">smallint?</span> | Dakika<span class="en">Minute</span> |
| 5 | `SEC`<span class="ty">smallint?</span> | Saniye<span class="en">Second</span> |
| 6 | `MSEC`<span class="ty">smallint?</span> | Milisaniye<span class="en">Millisecond</span> |
| 7 | `UPDATES`<span class="ty">varchar(51)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIUPDATE_I1 | evet | `LOGICALREF` |
| CAPIUPDATE_I2 | evet | `UPDATES` |
