---
hide:
  - navigation
---

# EMCENTER

<p class="lede">Masraf merkezleri<span class="en">Cost centers</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_EMCENTER</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>27</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(101)?</span> | Masraf merkezi kodu<span class="en">Cost center code</span> |
| 3 | `DEFINITION_`<span class="ty">varchar(101)?</span> | Masraf merkezi adı<span class="en">Cost center name</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `UNITS`<span class="ty">varchar(5)?</span> | Birim<span class="en">Unit</span> |
| 7 | `ADDINFOREF`<span class="ty">int?</span> | Ek bilgi referansı<span class="en">Additional info reference</span> |
| 8 | `EXTENREF`<span class="ty">int?</span> |  |
| 9 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 10 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 11 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 12 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 13 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 14 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 15 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 16 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 17 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 18 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 19 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 20 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 21 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 22 | `ORGLOGICALREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 23 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 24 | `SPECODE4`<span class="ty">varchar(11)?</span> | Özel kod 4<span class="en">Special code 4</span> |
| 25 | `SPECODE5`<span class="ty">varchar(11)?</span> | Özel kod 5<span class="en">Special code 5</span> |
| 26 | `SPECODE2`<span class="ty">varchar(11)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 27 | `SPECODE3`<span class="ty">varchar(11)?</span> | Özel kod 3<span class="en">Special code 3</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_EMCENTER_I1 | evet | `LOGICALREF` |
| I021_EMCENTER_I2 | evet | `CODE` |
| I021_EMCENTER_I3 |  | `DEFINITION_` |
| I021_EMCENTER_I4 | evet | `ACTIVE`, `CODE` |
| I021_EMCENTER_I5 |  | `ACTIVE`, `DEFINITION_` |
