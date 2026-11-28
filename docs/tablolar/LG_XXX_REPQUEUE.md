---
hide:
  - navigation
---

# REPQUEUE

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_REPQUEUE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TASKID`<span class="ty">int?</span> |  |
| 3 | `QUEUEID`<span class="ty">varchar(37)?</span> | Kuyruk kimliği<span class="en">Queue ID</span> |
| 4 | `DEVTYPE`<span class="ty">smallint?</span> |  |
| 5 | `GRIDTYPE`<span class="ty">smallint?</span> |  |
| 6 | `CUSTDSGREF`<span class="ty">int?</span> |  |
| 7 | `FILTERREF`<span class="ty">int?</span> | Filtre referansı<span class="en">Filter reference</span> |
| 8 | `QUEUEDATE`<span class="ty">datetime?</span> | Kuyruğa alınma tarihi<span class="en">Queued date</span> |
| 9 | `QUEUETIME`<span class="ty">int?</span> | Kuyruğa alınma saati<span class="en">Queued time</span> |
| 10 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 11 | `RESULT`<span class="ty">smallint?</span> | Sonuç<span class="en">Result</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_REPQUEUE_I1 | evet | `LOGICALREF` |
