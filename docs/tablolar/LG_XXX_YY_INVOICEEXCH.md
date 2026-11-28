---
hide:
  - navigation
---

# INVOICEEXCH

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_INVOICEEXCH</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>29</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 3 | `ADDDISCOUNTSX`<span class="ty">float?</span> |  |
| 4 | `TOTALDISCOUNTSX`<span class="ty">float?</span> |  |
| 5 | `TOTALDISCOUNTEDX`<span class="ty">float?</span> |  |
| 6 | `ADDEXPENSESX`<span class="ty">float?</span> |  |
| 7 | `TOTALEXPENSESX`<span class="ty">float?</span> |  |
| 8 | `DISTEXPENSEX`<span class="ty">float?</span> |  |
| 9 | `TOTALDEPOZITOX`<span class="ty">float?</span> |  |
| 10 | `TOTALPROMOTIONSX`<span class="ty">float?</span> |  |
| 11 | `VATINCGROSSX`<span class="ty">float?</span> |  |
| 12 | `TOTALVATX`<span class="ty">float?</span> |  |
| 13 | `GROSSTOTALX`<span class="ty">float?</span> |  |
| 14 | `TOTALADDTAXX`<span class="ty">float?</span> |  |
| 15 | `TOTALEXADDTAXX`<span class="ty">float?</span> |  |
| 16 | `BAGKURX`<span class="ty">float?</span> |  |
| 17 | `STOPAJX`<span class="ty">float?</span> |  |
| 18 | `SSDFX`<span class="ty">float?</span> |  |
| 19 | `BORSAX`<span class="ty">float?</span> |  |
| 20 | `KOMISYONX`<span class="ty">float?</span> |  |
| 21 | `KOMKDVX`<span class="ty">float?</span> |  |
| 22 | `EK1X`<span class="ty">float?</span> |  |
| 23 | `EK2X`<span class="ty">float?</span> |  |
| 24 | `EK3X`<span class="ty">float?</span> |  |
| 25 | `EK4X`<span class="ty">float?</span> |  |
| 26 | `EK5X`<span class="ty">float?</span> |  |
| 27 | `TOTALSERVICESX`<span class="ty">float?</span> |  |
| 28 | `ADDEXPENSESVATX`<span class="ty">float?</span> |  |
| 29 | `TOTALEXPENSESVATX`<span class="ty">float?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_INVOICEEXCH_I1 | evet | `LOGICALREF` |
| I021_06_INVOICEEXCH_I2 | evet | `FICHEREF` |
