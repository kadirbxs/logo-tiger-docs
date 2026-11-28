---
hide:
  - navigation
---

# RECKEEPING

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_RECKEEPING</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>31</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 3 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 4 | `PURCHCREXML`<span class="ty">smallint?</span> |  |
| 5 | `PURCHCREEXCEL`<span class="ty">smallint?</span> |  |
| 6 | `PURCHCREXPRL`<span class="ty">smallint?</span> |  |
| 7 | `SALESCREXML`<span class="ty">smallint?</span> |  |
| 8 | `SALESCREEXCEL`<span class="ty">smallint?</span> |  |
| 9 | `SALESCREXPRL`<span class="ty">smallint?</span> |  |
| 10 | `IMPORTCREXML`<span class="ty">smallint?</span> |  |
| 11 | `IMPORTCREEXCEL`<span class="ty">smallint?</span> |  |
| 12 | `IMPORTCREXPRL`<span class="ty">smallint?</span> |  |
| 13 | `EXPORTCREXML`<span class="ty">smallint?</span> |  |
| 14 | `EXPORTCREEXCEL`<span class="ty">smallint?</span> |  |
| 15 | `EXPORTCREXPRL`<span class="ty">smallint?</span> |  |
| 16 | `PRODUCECREXML`<span class="ty">smallint?</span> |  |
| 17 | `PRODUCECREEXCEL`<span class="ty">smallint?</span> |  |
| 18 | `PRODUCECREXPRL`<span class="ty">smallint?</span> |  |
| 19 | `STOCKCREXML`<span class="ty">smallint?</span> |  |
| 20 | `STOCKCREEXCEL`<span class="ty">smallint?</span> |  |
| 21 | `STOCKCREXPRL`<span class="ty">smallint?</span> |  |
| 22 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 23 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 24 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 25 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 26 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 27 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 28 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 29 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 30 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 31 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_RECKEEPING_I1 | evet | `LOGICALREF` |
