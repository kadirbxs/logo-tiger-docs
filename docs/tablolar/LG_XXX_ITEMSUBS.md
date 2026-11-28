---
hide:
  - navigation
---

# ITEMSUBS

<p class="lede">Malzeme alternatifleri<span class="en">Item substitutes</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ITEMSUBS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>17</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `MAINITEMREF`<span class="ty">int?</span> | Ana malzeme referansı<span class="en">Main item reference</span> |
| 3 | `SUBITEMREF`<span class="ty">int?</span> | Alternatif malzeme referansı<span class="en">Alternative item reference</span> |
| 4 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 6 | `CONVFACT1`<span class="ty">float?</span> | Katsayı 1<span class="en">Factor 1</span> |
| 7 | `CONVFACT2`<span class="ty">float?</span> | Katsayı 2<span class="en">Factor 2</span> |
| 8 | `MAXQUANTITY`<span class="ty">float?</span> | Azami miktar<span class="en">Maximum quantity</span> |
| 9 | `MINQUANTITY`<span class="ty">float?</span> | Asgari miktar<span class="en">Minimum quantity</span> |
| 10 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 11 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 12 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 13 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 14 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 15 | `MAINVRNTREF`<span class="ty">int?</span> | Ana varyant referansı<span class="en">Main variant reference</span> |
| 16 | `SUBVRNTREF`<span class="ty">int?</span> | Alternatif varyant referansı<span class="en">Alternative variant reference</span> |
| 17 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ITEMSUBS_I1 | evet | `LOGICALREF` |
| I021_ITEMSUBS_I2 |  | `MAINITEMREF`, `MAINVRNTREF`, `SUBITEMREF`, `SUBVRNTREF`, `PRIORITY` |
| I021_ITEMSUBS_I3 |  | `SUBITEMREF`, `SUBVRNTREF`, `MAINITEMREF`, `MAINVRNTREF` |
| I021_ITEMSUBS_I4 |  | `MAINITEMREF`, `MAINVRNTREF`, `LINENO_` |
