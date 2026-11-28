---
hide:
  - navigation
---

# DISTLINE

<p class="lede">Dağıtım şablonu satırları<span class="en">Distribution template lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_DISTLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DISTTEMPREF`<span class="ty">int?</span> | Dağıtım şablonu referansı<span class="en">Distribution template reference</span> |
| 3 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 4 | `DISTFACT`<span class="ty">float?</span> | Dağıtım katsayısı<span class="en">Distribution factor</span> |
| 5 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 6 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `DISTTEMPREF` | [DISTTEMP](LG_XXX_DISTTEMP.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_DISTLINE_I1 | evet | `LOGICALREF` |
| I021_DISTLINE_I2 | evet | `DISTTEMPREF`, `LINENO_` |
| I021_DISTLINE_I3 |  | `ITEMREF` |
