---
hide:
  - navigation
---

# MRPITEM

<p class="lede">MRP malzemeleri<span class="en">MRP items</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MRPITEM</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `HEADERREF`<span class="ty">int?</span> | MRP başlığı referansı<span class="en">MRP header reference</span> |
| 3 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartları referansı<span class="en">Item cards reference</span> |
| 4 | `CHANGED`<span class="ty">smallint?</span> | Değişmiş / değişmemiş<span class="en">Changed? / not changed?</span> |
| 5 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MRPITEM_I1 | evet | `LOGICALREF` |
| I021_MRPITEM_I2 | evet | `HEADERREF`, `ITEMREF`, `VARIANTREF` |
