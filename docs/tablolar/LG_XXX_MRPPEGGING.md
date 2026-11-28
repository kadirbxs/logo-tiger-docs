---
hide:
  - navigation
---

# MRPPEGGING

<p class="lede">MRP bağlantıları<span class="en">MRP pegging</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MRPPEGGING</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PARENTTYPE`<span class="ty">smallint?</span> |  |
| 3 | `PARENTREF`<span class="ty">int?</span> | Ana referansı<span class="en">Parent reference</span> |
| 4 | `CHILDTYPE`<span class="ty">smallint?</span> | Alt kayıt türü<span class="en">Child record type</span> |
| 5 | `CHILDREF`<span class="ty">int?</span> | Alt kayıt referansı<span class="en">Child record reference</span> |
| 6 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 7 | `UNITREF`<span class="ty">int?</span> | Ana birim referansı (malz. kartı)<span class="en">Main unit reference on item card</span> |
| 8 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 9 | `ORDPERIOD`<span class="ty">int?</span> | Periyot numarası<span class="en">Period number</span> |
| 10 | `HEADERREF`<span class="ty">int?</span> | MRP başlığı referansı<span class="en">MRP header reference</span> |
| 11 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PARENTREF` | [ORFICHE](LG_XXX_YY_ORFICHE.md) | `LOGICALREF` | PARENTTYPE = 1 |
| `PARENTREF` | [MRPLINE](LG_XXX_MRPLINE.md) | `LOGICALREF` | PARENTTYPE = 3 |
| `PARENTREF` | [MRPPROPOSAL](LG_XXX_MRPPROPOSAL.md) | `LOGICALREF` | PARENTTYPE = 4 |
| `PARENTREF` | [ORFICHE](LG_XXX_YY_ORFICHE.md) | `LOGICALREF` | PARENTTYPE = 5 |
| `PARENTREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` | PARENTTYPE = 6 |
| `CHILDREF` | [MRPLINE](LG_XXX_MRPLINE.md) | `LOGICALREF` | CHILDTYPE = 3 |
| `CHILDREF` | [MRPPROPOSAL](LG_XXX_MRPPROPOSAL.md) | `LOGICALREF` | CHILDTYPE = 4 |
| `CHILDREF` | [ORFICHE](LG_XXX_YY_ORFICHE.md) | `LOGICALREF` | CHILDTYPE = 5 |
| `CHILDREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` | CHILDTYPE = 6 |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UNITREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MRPPEGGING_I1 | evet | `LOGICALREF` |
| I021_MRPPEGGING_I2 |  | `PARENTTYPE`, `HEADERREF`, `PARENTREF` |
| I021_MRPPEGGING_I3 |  | `CHILDTYPE`, `CHILDREF` |
