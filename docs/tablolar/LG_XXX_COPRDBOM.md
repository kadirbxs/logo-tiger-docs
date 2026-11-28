---
hide:
  - navigation
---

# COPRDBOM

<p class="lede">Reçete yan ürün atamaları<span class="en">BOM co-product assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_COPRDBOM</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BOMMASTERREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of material reference</span> |
| 3 | `BOMREVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |
| 4 | `COPRODREF`<span class="ty">int?</span> | Ek ürün referansı<span class="en">Co-Product reference</span> |
| 5 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 6 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 7 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 8 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 9 | `COPRODVRNTREF`<span class="ty">int?</span> | Ek ürün varyant referansı<span class="en">Co-product variant reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `BOMMASTERREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `BOMREVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `COPRODREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_COPRDBOM_I1 | evet | `LOGICALREF` |
| I021_COPRDBOM_I2 | evet | `BOMMASTERREF`, `BOMREVREF`, `COPRODREF`, `COPRODVRNTREF` |
| I021_COPRDBOM_I3 | evet | `COPRODREF`, `COPRODVRNTREF`, `BOMMASTERREF`, `BOMREVREF` |
