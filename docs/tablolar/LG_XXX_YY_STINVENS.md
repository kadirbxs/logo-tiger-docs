---
hide:
  - navigation
---

# STINVENS

<p class="lede">Malzeme aylık alış/satış toplamları<span class="en">Item monthly purchase/sales totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_STINVENS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>20</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STOCKREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 3 | `INVENNO`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 4 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 5 | `SALES_AMOUNT`<span class="ty">float?</span> | Satış miktarı<span class="en">Sales quantity</span> |
| 6 | `SALES_CASHAMNT`<span class="ty">float?</span> | Satış tutarı<span class="en">Sales amount</span> |
| 7 | `SALES_CURRAMNT`<span class="ty">float?</span> | Satış tutarı (RD)<span class="en">Sales amount (reporting currency)</span> |
| 8 | `SALES_VATAMNT`<span class="ty">float?</span> | Satış KDV tutarı<span class="en">Sales VAT amount</span> |
| 9 | `SALES_DISCAMNT`<span class="ty">float?</span> | Satış indirim tutarı<span class="en">Sales discount amount</span> |
| 10 | `SALES_RETAMNT`<span class="ty">float?</span> |  |
| 11 | `PURCHASES_AMOUNT`<span class="ty">float?</span> | Alımlar miktarı<span class="en">Purchase quantitiy</span> |
| 12 | `PURCHASES_CASHAMNT`<span class="ty">float?</span> | Alımlar tutarı<span class="en">Purchase amount</span> |
| 13 | `PURCHASES_CURRAMNT`<span class="ty">float?</span> | Alım tutarı (raporlama dövizi)<span class="en">Purchase amount (reporting currency)</span> |
| 14 | `PURCHASES_VATAMNT`<span class="ty">float?</span> | Alım KDV tutarı<span class="en">Purchase VAT amount</span> |
| 15 | `PURCHASES_DISCAMNT`<span class="ty">float?</span> | Alım indirim tutarı<span class="en">Purchase discount amount</span> |
| 16 | `PURCHASES_RETAMNT`<span class="ty">float?</span> | Alım iade tutarı<span class="en">Purchase return amount</span> |
| 17 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 18 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 19 | `MTRLINC`<span class="ty">smallint?</span> |  |
| 20 | `VIRTUALINVEN`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_STINVENS_I1 | evet | `LOGICALREF` |
| I021_06_STINVENS_I2 | evet | `STOCKREF`, `INVENNO`, `MONTH_`, `PURCHASES_AMOUNT` |
