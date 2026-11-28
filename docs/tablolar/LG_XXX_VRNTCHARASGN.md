---
hide:
  - navigation
---

# VRNTCHARASGN

<p class="lede">Varyant özellik atamaları<span class="en">Variant characteristic assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_VRNTCHARASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 3 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 4 | `CHARCODEREF`<span class="ty">int?</span> | Özellik kodu referansı<span class="en">Characteristic code reference</span> |
| 5 | `CHARVALREF`<span class="ty">int?</span> | Özellik değeri referansı<span class="en">Characteristic value reference</span> |
| 6 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 7 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 8 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 9 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 10 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_VRNTCHARASGN_I1 | evet | `LOGICALREF` |
| I021_VRNTCHARASGN_I2 | evet | `VARIANTREF`, `CHARCODEREF`, `CHARVALREF` |
| I021_VRNTCHARASGN_I3 |  | `VARIANTREF`, `LINENR` |
| I021_VRNTCHARASGN_I4 | evet | `ITEMREF`, `VARIANTREF`, `CHARCODEREF`, `CHARVALREF` |
| I021_VRNTCHARASGN_I5 |  | `ITEMREF`, `VARIANTREF`, `LINENR` |
| I021_VRNTCHARASGN_I6 |  | `CHARVALREF`, `CHARCODEREF`, `VARIANTREF` |
| I021_VRNTCHARASGN_I7 |  | `VARIANTREF` |
