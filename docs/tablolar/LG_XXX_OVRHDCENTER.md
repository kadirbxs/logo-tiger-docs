---
hide:
  - navigation
---

# OVRHDCENTER

<p class="lede">Genel gider merkezleri<span class="en">Overhead centers</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_OVRHDCENTER</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>30</dd></div>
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
| 6 | `EXPCENTERREF`<span class="ty">int?</span> | Masraf merkezi hesap referansı<span class="en">Cost center account reference</span> |
| 7 | `CENTERTYPE`<span class="ty">smallint?</span> | Genel gider malzeme türü<span class="en">Overhead item type</span> |
| 8 | `CPCTYDRIVER`<span class="ty">smallint?</span> | Kapasite birimi<span class="en">Capacity unit</span> |
| 9 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 10 | `DISTRATE`<span class="ty">float?</span> | Hizmet dağıtım oranı<span class="en">Service distributing rate</span> |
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
| 21 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 22 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 23 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 24 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 25 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 26 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 27 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 28 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 29 | `EXPCENTERSPECODE`<span class="ty">varchar(11)?</span> | Masraf merkezi özel kodu<span class="en">Cost center special code</span> |
| 30 | `EXPBRANCH`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `EXPCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_OVRHDCENTER_I1 | evet | `LOGICALREF` |
| I021_OVRHDCENTER_I2 | evet | `CODE` |
| I021_OVRHDCENTER_I3 |  | `DEFINITION` |
| I021_OVRHDCENTER_I4 | evet | `ACTIVE`, `CODE` |
| I021_OVRHDCENTER_I5 |  | `ACTIVE`, `DEFINITION` |
