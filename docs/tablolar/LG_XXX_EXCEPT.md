---
hide:
  - navigation
---

# EXCEPT

<p class="lede">Çalışma takvimi istisnaları<span class="en">Calendar exceptions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_EXCEPT</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>24</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Beginning date</span> |
| 3 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 4 | `BEGTIME`<span class="ty">int?</span> | Başlangıç zamanı<span class="en">Beginning time</span> |
| 5 | `ENDTIME`<span class="ty">int?</span> | Bitiş saati<span class="en">End time</span> |
| 6 | `WORKINGDAY`<span class="ty">smallint?</span> | Çalışma günü<span class="en">Working day</span> |
| 7 | `LINEEXP`<span class="ty">varchar(51)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 8 | `SOURCETYPE`<span class="ty">smallint?</span> | Kaynak tipi<span class="en">Resource type</span> |
| 9 | `SOURCEREF`<span class="ty">int?</span> | Kaynak referansı<span class="en">Resource reference</span> |
| 10 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 11 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 12 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 13 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 14 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 15 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 16 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 17 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 18 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 19 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 20 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 21 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 22 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 23 | `COSTFACTOR`<span class="ty">float?</span> | Maliyet katsayısı<span class="en">Cost factor</span> |
| 24 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `SOURCEREF` | [EMPLOYEE](LG_XXX_EMPLOYEE.md) | `LOGICALREF` | SOURCETYPE = 0 |
| `SOURCEREF` | [EMPGROUP](LG_XXX_EMPGROUP.md) | `LOGICALREF` | SOURCETYPE = 1 |
| `SOURCEREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` | SOURCETYPE = 2 |
| `SOURCEREF` | [WSGRPF](LG_XXX_WSGRPF.md) | `LOGICALREF` | SOURCETYPE = 3 |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_EXCEPT_I1 | evet | `LOGICALREF` |
| I021_EXCEPT_I2 |  | `BEGDATE`, `ENDDATE` |
| I021_EXCEPT_I3 |  | `SITEID`, `ORGLOGICREF` |
