---
hide:
  - navigation
---

# STLINECOST

<p class="lede">Malzeme hareketi toplanmış maliyetleri<span class="en">Item transaction rolled-up costs</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_STLINECOST</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>32</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STTRANSREF`<span class="ty">int?</span> | Malzeme hareketi referansı<span class="en">Item transaction reference</span> |
| 3 | `ROLLUPMATERIALCOST`<span class="ty">float?</span> |  |
| 4 | `ROLLUPWSCOST`<span class="ty">float?</span> |  |
| 5 | `ROLLUPLABORCOST`<span class="ty">float?</span> |  |
| 6 | `ROLLUPOVERHCOST`<span class="ty">float?</span> |  |
| 7 | `ROLLUPTOTALCOST`<span class="ty">float?</span> |  |
| 8 | `ROLLUPMATERIALRPCOST`<span class="ty">float?</span> |  |
| 9 | `ROLLUPWSRPCOST`<span class="ty">float?</span> |  |
| 10 | `ROLLUPLABORRPCOST`<span class="ty">float?</span> |  |
| 11 | `ROLLUPOVERHRPCOST`<span class="ty">float?</span> |  |
| 12 | `ROLLUPTOTALRPCOST`<span class="ty">float?</span> |  |
| 13 | `ROLLUPOVERHCOSTG1`<span class="ty">float?</span> |  |
| 14 | `ROLLUPOVERHCOSTG2`<span class="ty">float?</span> |  |
| 15 | `ROLLUPOVERHCOSTG3`<span class="ty">float?</span> |  |
| 16 | `ROLLUPOVERHCOSTG4`<span class="ty">float?</span> |  |
| 17 | `ROLLUPOVERHCOSTG5`<span class="ty">float?</span> |  |
| 18 | `ROLLUPOVERHCOSTG6`<span class="ty">float?</span> |  |
| 19 | `ROLLUPOVERHCOSTG7`<span class="ty">float?</span> |  |
| 20 | `ROLLUPOVERHCOSTG8`<span class="ty">float?</span> |  |
| 21 | `ROLLUPOVERHCOSTG9`<span class="ty">float?</span> |  |
| 22 | `ROLLUPOVERHCOSTG10`<span class="ty">float?</span> |  |
| 23 | `ROLLUPOVERHRPCOSTG1`<span class="ty">float?</span> |  |
| 24 | `ROLLUPOVERHRPCOSTG2`<span class="ty">float?</span> |  |
| 25 | `ROLLUPOVERHRPCOSTG3`<span class="ty">float?</span> |  |
| 26 | `ROLLUPOVERHRPCOSTG4`<span class="ty">float?</span> |  |
| 27 | `ROLLUPOVERHRPCOSTG5`<span class="ty">float?</span> |  |
| 28 | `ROLLUPOVERHRPCOSTG6`<span class="ty">float?</span> |  |
| 29 | `ROLLUPOVERHRPCOSTG7`<span class="ty">float?</span> |  |
| 30 | `ROLLUPOVERHRPCOSTG8`<span class="ty">float?</span> |  |
| 31 | `ROLLUPOVERHRPCOSTG9`<span class="ty">float?</span> |  |
| 32 | `ROLLUPOVERHRPCOSTG10`<span class="ty">float?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_STLINECOST_I1 | evet | `LOGICALREF` |
| I021_06_STLINECOST_I2 | evet | `STTRANSREF` |
