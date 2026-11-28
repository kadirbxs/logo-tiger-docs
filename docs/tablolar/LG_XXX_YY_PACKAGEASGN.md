---
hide:
  - navigation
---

# PACKAGEASGN

<p class="lede">Paket - fiş satırı atamaları<span class="en">Package to document line assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PACKAGEASGN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>13</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PACKFICHEREF`<span class="ty">int?</span> | Paket fişi referansı<span class="en">Package slip reference</span> |
| 3 | `PACKLNREF`<span class="ty">int?</span> | Paket fişi satırı referansı<span class="en">Package slip line reference</span> |
| 4 | `PARENTPACKLNREF`<span class="ty">int?</span> | Üst paket satırı referansı<span class="en">Parent package line reference</span> |
| 5 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 6 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 7 | `ASGNFICHETYPE`<span class="ty">smallint?</span> | İlişkili fiş türü<span class="en">Type of related voucher</span> |
| 8 | `ASGNFICHEREF`<span class="ty">int?</span> | İlişkili fiş referansı<span class="en">Related voucher reference</span> |
| 9 | `ASGNTRANSREF`<span class="ty">int?</span> | İlişkili hareket referansı<span class="en">Related transaction reference</span> |
| 10 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 11 | `ASGNSLTRANREF`<span class="ty">int?</span> | İlişkili seri/lot hareketi referansı<span class="en">Related serial/lot transaction reference</span> |
| 12 | `MAINITEMLNREF`<span class="ty">int?</span> | Paket fişi satırı referansı<span class="en">Package voucher line reference</span> |
| 13 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PACKFICHEREF` | [PACKAGEFICHE](LG_XXX_YY_PACKAGEFICHE.md) | `LOGICALREF` |  |
| `PACKLNREF` | [PACKAGEFCLN](LG_XXX_YY_PACKAGEFCLN.md) | `LOGICALREF` |  |
| `PARENTPACKLNREF` | [PACKAGEFCLN](LG_XXX_YY_PACKAGEFCLN.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `ASGNFICHEREF` | [ORFICHE](LG_XXX_YY_ORFICHE.md) | `LOGICALREF` |  |
| `ASGNFICHEREF` | [STFICHE](LG_XXX_YY_STFICHE.md) | `LOGICALREF` |  |
| `ASGNTRANSREF` | [ORFLINE](LG_XXX_YY_ORFLINE.md) | `LOGICALREF` |  |
| `ASGNTRANSREF` | [STLINE](LG_XXX_YY_STLINE.md) | `LOGICALREF` |  |
| `ASGNSLTRANREF` | [SLTRANS](LG_XXX_YY_SLTRANS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PACKAGEASGN_I1 | evet | `LOGICALREF` |
| I021_06_PACKAGEASGN_I2 |  | `PACKFICHEREF` |
| I021_06_PACKAGEASGN_I3 | evet | `PACKLNREF` |
