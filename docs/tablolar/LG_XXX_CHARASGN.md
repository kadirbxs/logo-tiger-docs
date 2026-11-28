---
hide:
  - navigation
---

# CHARASGN

<p class="lede">Malzeme özellik atamaları<span class="en">Item characteristic assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_CHARASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 3 | `CHARCODEREF`<span class="ty">int?</span> | Malzeme özellik kodu referansı<span class="en">Item characteristic code reference</span> |
| 4 | `CHARVALREF`<span class="ty">int?</span> | Malzeme özellik değeri referansı<span class="en">Item characteristic value reference</span> |
| 5 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 6 | `MATRIXLOC`<span class="ty">smallint?</span> | Matris stok yeri bilgisi<span class="en">Matrix location info</span> |
| 7 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `CHARCODEREF` | [CHARCODE](LG_XXX_CHARCODE.md) | `LOGICALREF` |  |
| `CHARVALREF` | [CHARVAL](LG_XXX_CHARVAL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_CHARASGN_I1 | evet | `LOGICALREF` |
| I021_CHARASGN_I2 | evet | `ITEMREF`, `CHARCODEREF`, `CHARVALREF` |
| I021_CHARASGN_I3 | evet | `CHARCODEREF`, `CHARVALREF`, `ITEMREF` |
| I021_CHARASGN_I4 |  | `ITEMREF`, `LINENR` |
| I021_CHARASGN_I5 | evet | `CHARVALREF`, `CHARCODEREF`, `ITEMREF` |
| I021_CHARASGN_I6 | evet | `CHARCODEREF`, `ITEMREF`, `CHARVALREF` |
