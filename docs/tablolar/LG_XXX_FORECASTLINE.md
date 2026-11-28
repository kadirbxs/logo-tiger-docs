---
hide:
  - navigation
---

# FORECASTLINE

<p class="lede">Talep tahmini satırları<span class="en">Demand forecast lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FORECASTLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>15</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `HEADREF`<span class="ty">int?</span> | Tahmin başlığı referansı<span class="en">Forecast header reference</span> |
| 3 | `PERIODNO`<span class="ty">smallint?</span> | Periyot numarası<span class="en">Period number</span> |
| 4 | `PERIODCOUNT`<span class="ty">smallint?</span> | Periyot sayısı<span class="en">Number of periods</span> |
| 5 | `GROUPCODE1`<span class="ty">varchar(25)?</span> |  |
| 6 | `GROUPCODE2`<span class="ty">varchar(51)?</span> |  |
| 7 | `STOCKREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 8 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 9 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 10 | `UOMSTR`<span class="ty">varchar(12)?</span> |  |
| 11 | `PREVAMOUNT`<span class="ty">float?</span> |  |
| 12 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 13 | `CASTAMOUNT`<span class="ty">float?</span> |  |
| 14 | `ERRVAL`<span class="ty">float?</span> | Hata değeri<span class="en">Error value</span> |
| 15 | `METHODNO`<span class="ty">smallint?</span> | Tahmin yöntemi numarası<span class="en">Forecasting method number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FORECASTLINE_I1 | evet | `LOGICALREF` |
