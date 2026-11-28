---
hide:
  - navigation
---

# WORKFLOWCARD

<p class="lede">İş akış kartları<span class="en">Workflow cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WORKFLOWCARD</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>40</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `WORKPLACE`<span class="ty">int?</span> | İşyeri<span class="en">Work location</span> |
| 7 | `ACTIONTYPE`<span class="ty">smallint?</span> | Hareket<span class="en">Transaction</span> |
| 8 | `ACTIVE`<span class="ty">smallint?</span> | Kullanımda / kullanım dışı<span class="en">Active / passive</span> |
| 9 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 10 | `WFUSERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 11 | `WFROLEREF`<span class="ty">int?</span> | İş akışı rolü referansı<span class="en">Workflow role reference</span> |
| 12 | `CONDITION`<span class="ty">varchar(251)?</span> | Koşul<span class="en">Condition</span> |
| 13 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 14 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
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
| 28 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 29 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 30 | `NEXTWFREF`<span class="ty">int?</span> | Sonraki iş akışı referansı<span class="en">Next workflow reference</span> |
| 31 | `STATUSGRPA`<span class="ty">smallint?</span> |  |
| 32 | `STATUSGRPB`<span class="ty">smallint?</span> |  |
| 33 | `STATUSGRPC`<span class="ty">smallint?</span> |  |
| 34 | `STATUSGRPD`<span class="ty">smallint?</span> |  |
| 35 | `STATUSGRPE`<span class="ty">smallint?</span> |  |
| 36 | `STATUSGRPF`<span class="ty">smallint?</span> |  |
| 37 | `PROCTYPE`<span class="ty">smallint?</span> |  |
| 38 | `MSGTEMPREF`<span class="ty">int?</span> | Mesaj şablonu referansı<span class="en">Message template reference</span> |
| 39 | `CARDTYPE`<span class="ty">smallint?</span> |  |
| 40 | `MODULE_`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WFROLEREF` | [WFLOWROLE](LG_XXX_WFLOWROLE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WORKFLOWCARD_I1 | evet | `LOGICALREF` |
| I021_WORKFLOWCARD_I2 | evet | `CODE`, `CARDTYPE` |
| I021_WORKFLOWCARD_I3 | evet | `ACTIVE`, `CODE`, `CARDTYPE` |
