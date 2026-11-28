---
hide:
  - navigation
---

# BOMVRNTFORMULA

<p class="lede">Reçete satırı varyant formülleri<span class="en">BOM line variant formulas</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_BOMVRNTFORMULA</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>15</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BOMLREF`<span class="ty">int?</span> |  |
| 3 | `TYP`<span class="ty">smallint?</span> |  |
| 4 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `MAINITEMREF`<span class="ty">int?</span> |  |
| 6 | `MAINCHARREF`<span class="ty">int?</span> |  |
| 7 | `OPERATOR`<span class="ty">smallint?</span> | Operatör<span class="en">Operator</span> |
| 8 | `ASGTYP`<span class="ty">smallint?</span> |  |
| 9 | `CARDREF`<span class="ty">int?</span> |  |
| 10 | `LOGICOP`<span class="ty">smallint?</span> |  |
| 11 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 12 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 13 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 14 | `ISITEMREFCBOML`<span class="ty">smallint?</span> |  |
| 15 | `MAINVALREF`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_BOMVRNTFORMULA_I1 | evet | `LOGICALREF` |
| I021_BOMVRNTFORMULA_I2 |  | `BOMLREF`, `TYP`, `LINENR` |
| I021_BOMVRNTFORMULA_I3 |  | `BOMLREF`, `TYP`, `ASGTYP` |
