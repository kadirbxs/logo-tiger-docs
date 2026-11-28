---
hide:
  - navigation
---

# DATAEXCHHISTORY

<p class="lede">Veri aktarım geçmişi<span class="en">Data exchange history</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DATAEXCHHISTORY</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>18</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DOCTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 3 | `DOCREF`<span class="ty">int?</span> | Belge referansı<span class="en">Document reference</span> |
| 4 | `LOGOID`<span class="ty">varchar(25)?</span> | Logo ID |
| 5 | `SAVETYPE`<span class="ty">smallint?</span> |  |
| 6 | `OPTYPE`<span class="ty">smallint?</span> |  |
| 7 | `TRANSID`<span class="ty">varchar(41)?</span> |  |
| 8 | `TRANSTYPE`<span class="ty">smallint?</span> |  |
| 9 | `CREATEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 10 | `CREATEDTIME`<span class="ty">int?</span> | Oluşturma saati<span class="en">Creation time</span> |
| 11 | `DESCRIPTION`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 12 | `AUTOPACKREF`<span class="ty">int?</span> |  |
| 13 | `DOCMODDATE`<span class="ty">datetime?</span> | Belgenin değiştirilme tarihi<span class="en">Document modification date</span> |
| 14 | `DOCMODHOUR`<span class="ty">smallint?</span> | Belgenin değiştirilme saati<span class="en">Document modification hour</span> |
| 15 | `DOCMODMIN`<span class="ty">smallint?</span> | Belgenin değiştirilme dakikası<span class="en">Document modification minute</span> |
| 16 | `DOCMODSEC`<span class="ty">smallint?</span> | Belgenin değiştirilme saniyesi<span class="en">Document modification second</span> |
| 17 | `RECVPACKID`<span class="ty">varchar(51)?</span> |  |
| 18 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DATAEXCHHISTORY_I1 | evet | `LOGICALREF` |
| I021_06_DATAEXCHHISTORY_I2 |  | `DOCTYPE`, `DOCREF` |
| I021_06_DATAEXCHHISTORY_I3 |  | `TRANSTYPE`, `DOCREF` |
