---
hide:
  - navigation
---

# STLNIOPEGGING

<p class="lede">Malzeme giriş-çıkış hareketi bağlantıları<span class="en">Item inbound-outbound transaction links</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_STLNIOPEGGING</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STOCKREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 3 | `OUTSTTRREF`<span class="ty">int?</span> |  |
| 4 | `OUTSTFCREF`<span class="ty">int?</span> |  |
| 5 | `OUTSTTRDATE`<span class="ty">datetime?</span> |  |
| 6 | `INSTTRREF`<span class="ty">int?</span> |  |
| 7 | `INSTFCREF`<span class="ty">int?</span> |  |
| 8 | `INSTTRDATE`<span class="ty">datetime?</span> |  |
| 9 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 10 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 11 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_STLNIOPEGGING_I1 | evet | `LOGICALREF` |
| I021_06_STLNIOPEGGING_I2 |  | `STOCKREF`, `VARIANTREF` |
| I021_06_STLNIOPEGGING_I3 |  | `OUTSTTRREF` |
| I021_06_STLNIOPEGGING_I4 |  | `INSTTRREF` |
| I021_06_STLNIOPEGGING_I5 |  | `STOCKREF`, `VARIANTREF`, `OUTSTTRDATE` |
| I021_06_STLNIOPEGGING_I6 |  | `STOCKREF`, `VARIANTREF`, `INSTTRREF` |
| I021_06_STLNIOPEGGING_I7 |  | `OUTSTTRREF`, `LINENR` |
| I021_06_STLNIOPEGGING_I8 |  | `INSTTRREF`, `LINENR` |
