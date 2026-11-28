---
hide:
  - navigation
---

# MRPPROPOSAL

<p class="lede">MRP önerileri<span class="en">MRP proposals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MRPPROPOSAL</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>15</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PROPOSALTYPE`<span class="ty">smallint?</span> | Öneri türü<span class="en">Proposal type</span> |
| 3 | `PROPOSALDATE`<span class="ty">datetime?</span> | Öneri tarihi<span class="en">Proposal date</span> |
| 4 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 5 | `UNITREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 6 | `AMOUNT`<span class="ty">float?</span> | Önerilen miktar<span class="en">Proposed quantity</span> |
| 7 | `CLREF`<span class="ty">int?</span> | Müşteri referansı<span class="en">Client reference</span> |
| 8 | `BOMREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of material reference</span> |
| 9 | `REVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of material revision reference</span> |
| 10 | `PEGGEDAMOUNT`<span class="ty">float?</span> | Gerçekleşen miktar<span class="en">Realized amount</span> |
| 11 | `PARENTPROPREF`<span class="ty">int?</span> | Ana öneri referansı<span class="en">Parent proposal reference</span> |
| 12 | `SOURCETYPE`<span class="ty">smallint?</span> | Kaynak türü<span class="en">Source type</span> |
| 13 | `SOURCEREF`<span class="ty">int?</span> | Kaynak referansı<span class="en">Source reference</span> |
| 14 | `MOVEDTODEMAND`<span class="ty">smallint?</span> | Talep kısmına<span class="en">Move to demand</span> |
| 15 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UNITREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `CLREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `BOMREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `REVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `PARENTPROPREF` | [MRPPROPOSAL](LG_XXX_MRPPROPOSAL.md) | `LOGICALREF` |  |
| `SOURCEREF` | [MRPHEAD](LG_XXX_MRPHEAD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MRPPROPOSAL_I1 | evet | `LOGICALREF` |
| I021_MRPPROPOSAL_I2 |  | `ITEMREF`, `VARIANTREF`, `PROPOSALDATE` |
