---
hide:
  - navigation
---

# STSHIPPEDAMOUNT

<p class="lede">Sipariş satırı sevk miktarları<span class="en">Order line shipped quantities</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_STSHIPPEDAMOUNT</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TRANSREF`<span class="ty">int?</span> |  |
| 3 | `ORDTRANSREF`<span class="ty">int?</span> | Sipariş satırı referansı<span class="en">Order line reference</span> |
| 4 | `SHIPPEDAMOUNT`<span class="ty">float?</span> | Sevk edilen miktar<span class="en">Shipped quantity</span> |
| 5 | `SHIPPEDRSRVAMT`<span class="ty">float?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_STSHIPPEDAMOUNT_I1 | evet | `LOGICALREF` |
| I021_06_STSHIPPEDAMOUNT_I2 |  | `TRANSREF`, `ORDTRANSREF` |
