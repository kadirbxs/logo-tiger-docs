---
hide:
  - navigation
---

# TARGETS

<p class="lede">Satış elemanı hedefleri<span class="en">Salesperson targets</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_TARGETS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>27</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(17)?</span> | Hedef kodu<span class="en">Target code</span> |
| 3 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Hedef açıklama<span class="en">Target description</span> |
| 4 | `TYP`<span class="ty">smallint?</span> | Hedef türü<span class="en">Target type</span> |
| 5 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 6 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 7 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 8 | `STCODE`<span class="ty">varchar(25)?</span> | Malzeme kodu<span class="en">Item code</span> |
| 9 | `STGROUPCODE`<span class="ty">varchar(25)?</span> | Malzeme grup kodu<span class="en">Item group code</span> |
| 10 | `TARGETSALEAMOUNT`<span class="ty">float?</span> | Hedef satış miktarı<span class="en">Target sales quantity</span> |
| 11 | `SALEAMOUNTLIMIT`<span class="ty">float?</span> | Satış miktarı limiti<span class="en">Sales quantity limit</span> |
| 12 | `NETSALEAMOUNT`<span class="ty">float?</span> | Net satış miktarı<span class="en">Net sales quantity</span> |
| 13 | `SALEDISCOUNTLIMIT`<span class="ty">float?</span> | Satış indirimi limiti<span class="en">Sales discount limit</span> |
| 14 | `SALEEXPENSELIMIT`<span class="ty">float?</span> | Satış masraf limiti<span class="en">Sales surcharge limit</span> |
| 15 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 16 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 17 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 18 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 19 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 20 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 21 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 22 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 23 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 24 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 25 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 26 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 27 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `SALESMANREF` | L_SLSMAN | `LOGICALREF` |  |
| `STCODE` | [ITEMS](LG_XXX_ITEMS.md) | `CODE` |  |
| `STGROUPCODE` | [ITEMS](LG_XXX_ITEMS.md) | `STGRPCODE` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_TARGETS_I1 | evet | `LOGICALREF` |
| I021_TARGETS_I2 | evet | `SALESMANREF`, `CODE` |
| I021_TARGETS_I3 |  | `SALESMANREF`, `DEFINITION_` |
| I021_TARGETS_I4 |  | `SALESMANREF` |
