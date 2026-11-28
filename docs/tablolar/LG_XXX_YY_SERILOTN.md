---
hide:
  - navigation
---

# SERILOTN

<p class="lede">Seri/lot numaraları<span class="en">Serial/lot numbers</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_SERILOTN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>23</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Material reference</span> |
| 3 | `SLTYPE`<span class="ty">smallint?</span> | Lot / seri türü<span class="en">Lot / serial type</span> |
| 4 | `CODE`<span class="ty">varchar(101)?</span> | Lot / seri kodu<span class="en">Lot / serial code</span> |
| 5 | `NAME`<span class="ty">varchar(101)?</span> | Lot / seri açıklaması<span class="en">Lot / serial description</span> |
| 6 | `STATE`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 7 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 8 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 9 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 10 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 11 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 12 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 13 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 14 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 15 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 16 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 17 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 18 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 19 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 20 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 21 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 22 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 23 | `GROUPLOTNO`<span class="ty">varchar(101)?</span> | Grup lot numarası<span class="en">Group lot number</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_SERILOTN_I1 | evet | `LOGICALREF` |
| I021_06_SERILOTN_I2 | evet | `ITEMREF`, `VARIANTREF`, `SLTYPE`, `CODE` |
| I021_06_SERILOTN_I3 |  | `ITEMREF`, `VARIANTREF`, `SLTYPE`, `NAME` |
| I021_06_SERILOTN_I4 |  | `CODE`, `ITEMREF`, `VARIANTREF` |
