---
hide:
  - navigation
---

# L_CAPIPERIOD

<p class="lede">Firma dönem tanımları<span class="en">Company period definitions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIPERIOD</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NR`<span class="ty">smallint?</span> | Dönem numarası<span class="en">Period number</span> |
| 3 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 4 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 5 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 6 | `ACTIVE`<span class="ty">smallint?</span> | Aktif dönem<span class="en">Active period</span> |
| 7 | `KEY1`<span class="ty">smallint?</span> |  |
| 8 | `KEY2`<span class="ty">smallint?</span> |  |
| 9 | `KEY3`<span class="ty">smallint?</span> |  |
| 10 | `KEY4`<span class="ty">smallint?</span> |  |
| 11 | `PERLOCALCTYPE`<span class="ty">smallint?</span> | Dönem yerel para birimi<span class="en">Period local currency type</span> |
| 12 | `PERREPCURR`<span class="ty">smallint?</span> | Dönem raporlama dövizi<span class="en">Period reporting currency</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIPERIOD_I1 | evet | `LOGICALREF` |
| CAPIPERIOD_I2 | evet | `FIRMNR`, `NR` |
