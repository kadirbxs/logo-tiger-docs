---
hide:
  - navigation
---

# ORDCMFINTRANS

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ORDCMFINTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TRANSREF`<span class="ty">int?</span> |  |
| 3 | `ORDFICHEREF`<span class="ty">int?</span> | Sipariş fişi referansı<span class="en">Order reference</span> |
| 4 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 6 | `AMOUNT`<span class="ty">float?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ORDCMFINTRANS_I1 | evet | `LOGICALREF` |
