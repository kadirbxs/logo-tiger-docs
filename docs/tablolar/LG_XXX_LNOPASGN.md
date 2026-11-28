---
hide:
  - navigation
---

# LNOPASGN

<p class="lede">Reçete satırı - operasyon atamaları<span class="en">BOM line to operation assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_LNOPASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BOMREVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |
| 3 | `BOMLINEREF`<span class="ty">int?</span> | Ürün reçetesi satırı referansı<span class="en">Bill of material line reference</span> |
| 4 | `ROUTINGREF`<span class="ty">int?</span> | Üretim rotası referansı<span class="en">Production route reference</span> |
| 5 | `ROUTLINEREF`<span class="ty">int?</span> | Üretim rota satırı referansı<span class="en">Production route line reference</span> |
| 6 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 7 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 8 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 9 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 10 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 11 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 12 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `BOMREVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `BOMLINEREF` | [BOMLINE](LG_XXX_BOMLINE.md) | `LOGICALREF` |  |
| `ROUTINGREF` | [ROUTING](LG_XXX_ROUTING.md) | `LOGICALREF` |  |
| `ROUTLINEREF` | [RTNGLINE](LG_XXX_RTNGLINE.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_LNOPASGN_I1 | evet | `LOGICALREF` |
| I021_LNOPASGN_I2 |  | `BOMREVREF`, `BOMLINEREF` |
| I021_LNOPASGN_I3 | evet | `ROUTLINEREF`, `BOMLINEREF` |
| I021_LNOPASGN_I4 |  | `BOMREVREF` |
