---
hide:
  - navigation
---

# CASHFLOWCARD

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CASHFLOWCARD</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>20</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `REPCODE`<span class="ty">varchar(51)?</span> |  |
| 3 | `REPDESC`<span class="ty">varchar(201)?</span> |  |
| 4 | `SDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 5 | `FDATE`<span class="ty">datetime?</span> |  |
| 6 | `INCEXPTYP`<span class="ty">smallint?</span> | Gelir / gider türü<span class="en">Income / expense type</span> |
| 7 | `BANKDTYP`<span class="ty">smallint?</span> |  |
| 8 | `BANKCTYP`<span class="ty">smallint?</span> |  |
| 9 | `CSTCHCKS`<span class="ty">smallint?</span> |  |
| 10 | `CSTPNOTES`<span class="ty">smallint?</span> |  |
| 11 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 12 | `BRNCHSTRG1`<span class="ty">varchar(256)?</span> |  |
| 13 | `BRNCHSTRG2`<span class="ty">varchar(256)?</span> |  |
| 14 | `BRNCHSTRG3`<span class="ty">varchar(256)?</span> |  |
| 15 | `BRNCHSTRG4`<span class="ty">varchar(256)?</span> |  |
| 16 | `BRNCHSTRG5`<span class="ty">varchar(256)?</span> |  |
| 17 | `BRNCHSTRCAP`<span class="ty">varchar(251)?</span> |  |
| 18 | `USRNR`<span class="ty">int?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 19 | `STRMDATE`<span class="ty">datetime?</span> |  |
| 20 | `FTRMDATE`<span class="ty">datetime?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CASHFLOWCARD_I1 | evet | `LOGICALREF` |
| I021_06_CASHFLOWCARD_I2 | evet | `REPCODE` |
