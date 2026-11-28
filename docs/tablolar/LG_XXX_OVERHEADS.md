---
hide:
  - navigation
---

# OVERHEADS

<p class="lede">Genel gider kartları<span class="en">Overhead cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_OVERHEADS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>33</dd></div>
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
| 6 | `UNITCODE`<span class="ty">varchar(11)?</span> | Birim kodu<span class="en">Unit code</span> |
| 7 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 8 | `ACTIVITY`<span class="ty">smallint?</span> | Genel gider türü aktivitesi<span class="en">Is overhead type activity</span> |
| 9 | `REFLECTACCREF`<span class="ty">int?</span> | Yansıtılan genel muhasebe hesabı referansı<span class="en">Reflected general ledger account reference</span> |
| 10 | `BUDGETDIFACCREF`<span class="ty">int?</span> | Bütçe farkları genel muhasebe hesabı referansı<span class="en">Budget differences general ledger account reference</span> |
| 11 | `CPCTYDIFACCREF`<span class="ty">int?</span> | Kapasite farkı muhasebe hesabı referansı<span class="en">Capacity differences general ledger account reference</span> |
| 12 | `PRDCTVDIFACCREF`<span class="ty">int?</span> | Verimlilik farkı muhasebe hesabı referansı<span class="en">Productivity differences general ledger account reference</span> |
| 13 | `REFLECTCENTER`<span class="ty">int?</span> | Yansıtma masraf merkezi referansı<span class="en">Reflection cost center reference</span> |
| 14 | `BUDGETCENTER`<span class="ty">int?</span> | Bütçe farkları masraf merkezi referansı<span class="en">Budget differences cost center reference</span> |
| 15 | `CPCTYCENTER`<span class="ty">int?</span> | Kapasite farkı masraf merkezi referansı<span class="en">Capacity differences cost center reference</span> |
| 16 | `PRDCTVCENTER`<span class="ty">int?</span> | Verimlilik farkı masraf merkezi referansı<span class="en">Productivity differences cost center reference</span> |
| 17 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 18 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 19 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 20 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 21 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 22 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 23 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 24 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 25 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 26 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 27 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 28 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 29 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 30 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 31 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 32 | `GRPCODENR`<span class="ty">smallint?</span> |  |
| 33 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `REFLECTACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `BUDGETDIFACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CPCTYDIFACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `PRDCTVDIFACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `REFLECTCENTER` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `BUDGETCENTER` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `CPCTYCENTER` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PRDCTVCENTER` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_OVERHEADS_I1 | evet | `LOGICALREF` |
| I021_OVERHEADS_I2 | evet | `CODE` |
| I021_OVERHEADS_I3 |  | `DEFINITION` |
| I021_OVERHEADS_I4 | evet | `ACTIVE`, `CODE` |
| I021_OVERHEADS_I5 |  | `ACTIVE`, `DEFINITION` |
