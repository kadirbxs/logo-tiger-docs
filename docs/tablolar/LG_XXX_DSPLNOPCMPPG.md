---
hide:
  - navigation
---

# DSPLNOPCMPPG

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_DSPLNOPCMPPG</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRODORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 3 | `DISPLINEREF`<span class="ty">int?</span> | İş emri referansı<span class="en">Work order reference</span> |
| 4 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 5 | `DETLINE`<span class="ty">smallint?</span> | Detay satırı<span class="en">Detail line</span> |
| 6 | `PARENTITEMREF`<span class="ty">int?</span> |  |
| 7 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 8 | `CONSUMPAMNT`<span class="ty">float?</span> |  |
| 9 | `WASTEAMNT`<span class="ty">float?</span> |  |
| 10 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_DSPLNOPCMPPG_I1 | evet | `LOGICALREF` |
| I021_DSPLNOPCMPPG_I2 |  | `PRODORDREF` |
| I021_DSPLNOPCMPPG_I3 |  | `DISPLINEREF` |
| I021_DSPLNOPCMPPG_I4 |  | `PARENTITEMREF`, `LINENO_` |
