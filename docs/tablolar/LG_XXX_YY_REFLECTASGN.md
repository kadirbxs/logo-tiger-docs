---
hide:
  - navigation
---

# REFLECTASGN

<p class="lede">Yansıtma atamaları<span class="en">Reflection assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_REFLECTASGN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `REFLECTREF`<span class="ty">int?</span> | Yansıtma referansı<span class="en">Reflection reference</span> |
| 3 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 4 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 5 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 6 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Begin date</span> |
| 7 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 8 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_REFLECTASGN_I1 | evet | `LOGICALREF` |
| I021_06_REFLECTASGN_I2 |  | `ACCFICHEREF`, `FICHETYPE` |
