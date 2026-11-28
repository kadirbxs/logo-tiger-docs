---
hide:
  - navigation
---

# L_ORGDEFS

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_ORGDEFS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CHARTID`<span class="ty">int?</span> |  |
| 3 | `REVDATE`<span class="ty">datetime?</span> |  |
| 4 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 5 | `CODE`<span class="ty">varchar(9)?</span> | Kod<span class="en">Code</span> |
| 6 | `EXP`<span class="ty">varchar(41)?</span> | Açıklama<span class="en">Explanation</span> |
| 7 | `GROUPING`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| ORGDEFS_I1 | evet | `CODE`, `REVDATE` |
| ORGDEFS_I2 | evet | `CHARTID`, `REVDATE` |
| ORGDEFS_I3 | evet | `LOGICALREF` |
