---
hide:
  - navigation
---

# INVENVALLN

<p class="lede">Envanter değerleme satırları<span class="en">Inventory valuation lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_INVENVALLN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>29</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BATCHREF`<span class="ty">int?</span> |  |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 5 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 6 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 7 | `USREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 8 | `UINFO1`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 9 | `UINFO2`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 10 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 11 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 12 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 13 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 14 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 15 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 16 | `INVTURNOVER`<span class="ty">float?</span> |  |
| 17 | `INVENAMOUNT`<span class="ty">float?</span> |  |
| 18 | `INVENPRICE`<span class="ty">float?</span> |  |
| 19 | `INVENTOTAL`<span class="ty">float?</span> |  |
| 20 | `SALESPRICE`<span class="ty">float?</span> | Satış fiyatı<span class="en">Sales price</span> |
| 21 | `LASTSPRICE`<span class="ty">float?</span> |  |
| 22 | `FIFOCOST`<span class="ty">float?</span> | FIFO maliyeti<span class="en">FIFO cost</span> |
| 23 | `LIFOCOST`<span class="ty">float?</span> | LIFO maliyeti<span class="en">LIFO cost</span> |
| 24 | `USERPRICE`<span class="ty">float?</span> |  |
| 25 | `VALUETOTAL`<span class="ty">float?</span> |  |
| 26 | `VALUEDEC`<span class="ty">float?</span> |  |
| 27 | `VALUEINC`<span class="ty">float?</span> |  |
| 28 | `DEBITACCREF`<span class="ty">int?</span> |  |
| 29 | `CREDITACCREF`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_INVENVALLN_I1 | evet | `LOGICALREF` |
| I021_06_INVENVALLN_I2 | evet | `BATCHREF`, `LINENR` |
