---
hide:
  - navigation
---

# DISTVEHICLE

<p class="lede">Dağıtım araçları<span class="en">Distribution vehicles</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_DISTVEHICLE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>47</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `DEFINITION`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `PLAQUE`<span class="ty">varchar(13)?</span> | Plaka<span class="en">Plate</span> |
| 7 | `WIDTH`<span class="ty">float?</span> | Genişlik<span class="en">Width</span> |
| 8 | `LENGTH`<span class="ty">float?</span> | Uzunluk<span class="en">Length</span> |
| 9 | `HEIGHT`<span class="ty">float?</span> | Yükseklik<span class="en">Height</span> |
| 10 | `AREA`<span class="ty">float?</span> | Alan<span class="en">Area</span> |
| 11 | `VOLUME_`<span class="ty">float?</span> | Hacim<span class="en">Volume</span> |
| 12 | `WEIGHT`<span class="ty">float?</span> | Ağırlık<span class="en">Weight</span> |
| 13 | `WIDTHREF`<span class="ty">int?</span> | Genişlik birimi referansı<span class="en">Width unit reference</span> |
| 14 | `LENGTHREF`<span class="ty">int?</span> | Uzunluk birimi referansı<span class="en">Length unit reference</span> |
| 15 | `HEIGHTREF`<span class="ty">int?</span> | Yükseklik birimi referansı<span class="en">Height unit reference</span> |
| 16 | `AREAREF`<span class="ty">int?</span> | Alan referansı<span class="en">Area reference</span> |
| 17 | `VOLUMEREF`<span class="ty">int?</span> | Hacim birimi referansı<span class="en">Volume unit reference</span> |
| 18 | `WEIGHTREF`<span class="ty">int?</span> | Ağırlık birimi referansı<span class="en">Weight unit reference</span> |
| 19 | `SCORE`<span class="ty">float?</span> | Puan<span class="en">Score</span> |
| 20 | `USER1`<span class="ty">varchar(51)?</span> | Kullanıcı 1<span class="en">User 1</span> |
| 21 | `USER2`<span class="ty">varchar(51)?</span> | Kullanıcı 2<span class="en">User 2</span> |
| 22 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 23 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 24 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 25 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 26 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 27 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 28 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 29 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 30 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 31 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 32 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 33 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 34 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 35 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 36 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 37 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 38 | `UNITCOST`<span class="ty">float?</span> | Birim maliyet<span class="en">Unit cost</span> |
| 39 | `UNITCOSTCODE`<span class="ty">varchar(11)?</span> |  |
| 40 | `WAITINGPRICE`<span class="ty">float?</span> |  |
| 41 | `FIXEDPRICE`<span class="ty">float?</span> |  |
| 42 | `MINIMALPRICE`<span class="ty">float?</span> |  |
| 43 | `ITMSPECODE`<span class="ty">varchar(11)?</span> |  |
| 44 | `ITMSPECODE2`<span class="ty">varchar(11)?</span> |  |
| 45 | `ITMSPECODE3`<span class="ty">varchar(11)?</span> |  |
| 46 | `ITMSPECODE4`<span class="ty">varchar(11)?</span> |  |
| 47 | `ITMSPECODE5`<span class="ty">varchar(11)?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WIDTHREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `LENGTHREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `HEIGHTREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `AREAREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `VOLUMEREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `WEIGHTREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_DISTVEHICLE_I1 | evet | `LOGICALREF` |
| I021_DISTVEHICLE_I2 | evet | `CODE` |
| I021_DISTVEHICLE_I3 |  | `DEFINITION` |
| I021_DISTVEHICLE_I4 | evet | `ACTIVE`, `CODE` |
| I021_DISTVEHICLE_I5 |  | `ACTIVE`, `DEFINITION` |
