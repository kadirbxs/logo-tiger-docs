---
hide:
  - navigation
---

# L_POSDEFS

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_POSDEFS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CHARTREF`<span class="ty">int?</span> |  |
| 3 | `WORKID`<span class="ty">int?</span> |  |
| 4 | `UPID`<span class="ty">int?</span> |  |
| 5 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 6 | `DEPTNR`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 7 | `CODE`<span class="ty">varchar(33)?</span> | Kod<span class="en">Code</span> |
| 8 | `EXP`<span class="ty">varchar(81)?</span> | Açıklama<span class="en">Explanation</span> |
| 9 | `UNITNR`<span class="ty">smallint?</span> |  |
| 10 | `ASSISTANT`<span class="ty">smallint?</span> |  |
| 11 | `EXPCENTER`<span class="ty">varchar(17)?</span> | Masraf merkezi kodu<span class="en">Cost center code</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| POSDEFS_I1 | evet | `CHARTREF`, `WORKID` |
| POSDEFS_I2 | evet | `CHARTREF`, `UPID`, `CODE` |
| POSDEFS_I3 | evet | `LOGICALREF` |
