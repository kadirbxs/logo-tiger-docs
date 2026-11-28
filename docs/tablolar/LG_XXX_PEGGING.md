---
hide:
  - navigation
---

# PEGGING

<p class="lede">Üretim karşılama bağlantıları<span class="en">Production pegging links</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PEGGING</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>22</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PEGTYPE`<span class="ty">smallint?</span> | Hareket bağlantısı türü<span class="en">Transaction connection type</span> |
| 3 | `PEGREF`<span class="ty">int?</span> | Hareket bağlantısı referansı<span class="en">Transaction connection reference</span> |
| 4 | `RELTYPE`<span class="ty">smallint?</span> | İlişki türü<span class="en">Relation type</span> |
| 5 | `PRODORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 6 | `SUBCONTREF`<span class="ty">int?</span> | Fason sipariş referansı<span class="en">Subcontracting order reference</span> |
| 7 | `PORDFICHEREF`<span class="ty">int?</span> | Sipariş fişi referansı<span class="en">Order voucher reference</span> |
| 8 | `PORDLINEREF`<span class="ty">int?</span> | Sipariş satırı referansı<span class="en">Order line reference</span> |
| 9 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 10 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 11 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 12 | `CANCHANGE`<span class="ty">smallint?</span> | Değişebilir<span class="en">Changeable</span> |
| 13 | `DISPLINEREF`<span class="ty">int?</span> | İş emri referansı<span class="en">Work order reference</span> |
| 14 | `PRODLINEREF`<span class="ty">int?</span> | Üretim emri satır referansı<span class="en">Production order line reference</span> |
| 15 | `OTHERPEGREF`<span class="ty">int?</span> | Diğer bağlantı (pegging) kaydı referansı<span class="en">Other pegging reference</span> |
| 16 | `PERIODNR`<span class="ty">int?</span> | Periyot numarası<span class="en">Period number</span> |
| 17 | `MRPPROPREF`<span class="ty">int?</span> | MRP önerisi referansı<span class="en">MRP proposal reference</span> |
| 18 | `PDEMFICHEREF`<span class="ty">int?</span> | Talep fişi referansı<span class="en">Demand slip reference</span> |
| 19 | `PDEMLINEREF`<span class="ty">int?</span> | Talep satırı referansı<span class="en">Demand line reference</span> |
| 20 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 21 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 22 | `PRODORDTYP`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PRODORDREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |
| `PORDFICHEREF` | [ORFICHE](LG_XXX_YY_ORFICHE.md) | `LOGICALREF` |  |
| `PORDLINEREF` | [ORFLINE](LG_XXX_YY_ORFLINE.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `DISPLINEREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `PRODLINEREF` | [POLINE](LG_XXX_POLINE.md) | `LOGICALREF` |  |
| `OTHERPEGREF` | [PEGGING](LG_XXX_PEGGING.md) | `LOGICALREF` |  |
| `MRPPROPREF` | [MRPPROPOSAL](LG_XXX_MRPPROPOSAL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PEGGING_I1 | evet | `LOGICALREF` |
| I021_PEGGING_I2 |  | `PEGTYPE`, `PEGREF` |
| I021_PEGGING_I3 |  | `PEGREF`, `PEGTYPE`, `RELTYPE` |
| I021_PEGGING_I4 |  | `PORDFICHEREF` |
| I021_PEGGING_I5 |  | `PORDLINEREF` |
