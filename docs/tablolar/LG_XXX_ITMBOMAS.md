---
hide:
  - navigation
---

# ITMBOMAS

<p class="lede">Malzeme - reçete atamaları<span class="en">Item to BOM assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ITMBOMAS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>18</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 3 | `BOMREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of material reference</span> |
| 4 | `RELTYPE`<span class="ty">smallint?</span> | Malzeme - reçete ilişkisi türü<span class="en">Item - bill of material relation type</span> |
| 5 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 6 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 7 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 8 | `MAXQUANTITY`<span class="ty">float?</span> | Azami miktar<span class="en">Maximum quantity</span> |
| 9 | `MINQUANTITY`<span class="ty">float?</span> | Asgari miktar<span class="en">Minimum quantity</span> |
| 10 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 11 | `STDCOSTFLAG`<span class="ty">smallint?</span> | Standart malzeme maliyetinde kullanılan reçete<span class="en">BOM used in standard material cost</span> |
| 12 | `FORMRP`<span class="ty">smallint?</span> | MRP için kullanılacak<span class="en">Will be used for MRP</span> |
| 13 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 14 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 15 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 16 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 17 | `REVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |
| 18 | `BOMTYPE`<span class="ty">smallint?</span> | Ürün reçetesi türü<span class="en">Bill of materials type</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `BOMREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ITMBOMAS_I1 | evet | `LOGICALREF` |
| I021_ITMBOMAS_I2 |  | `ITEMREF`, `BOMREF` |
| I021_ITMBOMAS_I3 |  | `REVREF` |
| I021_ITMBOMAS_I4 |  | `BOMREF`, `STDCOSTFLAG`, `FACTORYNR`, `BEGDATE`, `ENDDATE`, `ITEMREF` |
