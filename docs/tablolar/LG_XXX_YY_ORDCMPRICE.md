---
hide:
  - navigation
---

# ORDCMPRICE

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ORDCMPRICE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ORDFICHEREF`<span class="ty">int?</span> | Sipariş fişi referansı<span class="en">Order reference</span> |
| 3 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `PRICETYPECODE`<span class="ty">varchar(21)?</span> |  |
| 5 | `PRICE`<span class="ty">float?</span> |  |
| 6 | `DEFAULTFLG`<span class="ty">smallint?</span> | Varsayılan<span class="en">Default</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ORDCMPRICE_I1 | evet | `LOGICALREF` |
