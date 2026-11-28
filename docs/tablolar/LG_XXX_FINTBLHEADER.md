---
hide:
  - navigation
---

# FINTBLHEADER

<p class="lede">Mali tablo tanımları<span class="en">Financial statement definitions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FINTBLHEADER</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>24</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TABTYPE`<span class="ty">smallint?</span> | Tablo türü<span class="en">Table type</span> |
| 3 | `TABNAME`<span class="ty">varchar(81)?</span> | Tablo adı<span class="en">Table name</span> |
| 4 | `ITEMSZ`<span class="ty">smallint?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 5 | `TOTALTYP`<span class="ty">smallint?</span> | Toplam tipi<span class="en">Total type</span> |
| 6 | `CURRTYP`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 7 | `REPLEVEL`<span class="ty">smallint?</span> | Rapor seviyesi<span class="en">Report level</span> |
| 8 | `TABLEMULT`<span class="ty">int?</span> | Tablo katsayısı<span class="en">Table factor</span> |
| 9 | `TABLEGENEXP`<span class="ty">varchar(31)?</span> | Tablo açıklaması<span class="en">Table general description</span> |
| 10 | `TABLEEXP`<span class="ty">varchar(81)?</span> | Tablo açıklaması<span class="en">Table description</span> |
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
| 24 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FINTBLHEADER_I1 | evet | `LOGICALREF` |
| I021_FINTBLHEADER_I2 |  | `TABTYPE`, `TABNAME` |
