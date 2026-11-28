---
hide:
  - navigation
---

# ITEMCATEGORYLINE

<p class="lede">Malzeme kategorisi satırları<span class="en">Item category lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ITEMCATEGORYLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMCATEGORYREF`<span class="ty">int?</span> | Malzeme kategorisi referansı<span class="en">Item category reference</span> |
| 3 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 4 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ITEMCATEGORYLINE_I1 | evet | `LOGICALREF` |
| I021_ITEMCATEGORYLINE_I2 | evet | `ITEMCATEGORYREF`, `LINENO_` |
| I021_ITEMCATEGORYLINE_I3 | evet | `ITEMREF`, `ITEMCATEGORYREF` |
