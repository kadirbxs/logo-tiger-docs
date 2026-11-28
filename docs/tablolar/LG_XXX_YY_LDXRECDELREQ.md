---
hide:
  - navigation
---

# LDXRECDELREQ

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_LDXRECDELREQ</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>14</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DOCTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 3 | `DOCREF`<span class="ty">int?</span> | Belge referansı<span class="en">Document reference</span> |
| 4 | `DOCTRCODE`<span class="ty">smallint?</span> | Belge işlem türü<span class="en">Document transaction type</span> |
| 5 | `DOCNUMBER`<span class="ty">varchar(26)?</span> | Belge numarası<span class="en">Document number</span> |
| 6 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 7 | `DOCAUXCODE`<span class="ty">varchar(25)?</span> |  |
| 8 | `DOCDESC`<span class="ty">varchar(51)?</span> | Belge açıklaması<span class="en">Document description</span> |
| 9 | `ARPLID`<span class="ty">varchar(25)?</span> |  |
| 10 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 11 | `PARAM1`<span class="ty">int?</span> |  |
| 12 | `PARAM2`<span class="ty">varchar(25)?</span> |  |
| 13 | `PARAM3`<span class="ty">int?</span> |  |
| 14 | `PARAM4`<span class="ty">varchar(25)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_LDXRECDELREQ_I1 | evet | `LOGICALREF` |
