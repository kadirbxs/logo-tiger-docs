---
hide:
  - navigation
---

# DECARDS

<p class="lede">İndirim/masraf kartları<span class="en">Discount/expense cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_DECARDS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>30</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDTYPE`<span class="ty">smallint?</span> | İndirim / masraf kart türü<span class="en">Discount / surcharge card type</span> |
| 3 | `CODE`<span class="ty">varchar(17)?</span> | İndirim / masraf kart kodu<span class="en">Discount / surcharge card code</span> |
| 4 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 5 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 6 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 7 | `FORMULA`<span class="ty">varchar(251)?</span> | Formül<span class="en">Formula</span> |
| 8 | `RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 9 | `VAT`<span class="ty">float?</span> | KDV<span class="en">VAT</span> |
| 10 | `COUNTER`<span class="ty">int?</span> | Sayaç<span class="en">Counter</span> |
| 11 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 12 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 13 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 14 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 15 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 16 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 17 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 18 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 19 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 20 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 21 | `UNITSTR`<span class="ty">varchar(5)?</span> | Birim<span class="en">Unit</span> |
| 22 | `LPRODSTAT`<span class="ty">smallint?</span> | Üretim durumu<span class="en">Production status</span> |
| 23 | `ACTIVE`<span class="ty">smallint?</span> | İndirim / masraf kart durumu<span class="en">Discount / surcharge card status</span> |
| 24 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 25 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 26 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 27 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 28 | `EXTACCESSFLAGS`<span class="ty">int?</span> | Dış ortam erişim seçenekleri (e-iş, satış noktası)<span class="en">External access options (e-business, point of sale)</span> |
| 29 | `STOPPAGEDISC`<span class="ty">smallint?</span> |  |
| 30 | `GLOBALCODE`<span class="ty">varchar(11)?</span> | Global kod<span class="en">Global code</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_DECARDS_I1 | evet | `LOGICALREF` |
| I021_DECARDS_I2 | evet | `CARDTYPE`, `CODE` |
| I021_DECARDS_I3 |  | `CARDTYPE`, `DEFINITION_` |
| I021_DECARDS_I4 | evet | `CARDTYPE`, `ACTIVE`, `CODE` |
| I021_DECARDS_I5 |  | `CARDTYPE`, `ACTIVE`, `DEFINITION_` |
