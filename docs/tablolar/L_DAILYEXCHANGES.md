---
hide:
  - navigation
---

# L_DAILYEXCHANGES

<p class="lede">Günlük döviz kurları<span class="en">Daily exchange rates</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_DAILYEXCHANGES</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATE_`<span class="ty">int?</span> | Tarih<span class="en">Date</span> |
| 3 | `CRTYPE`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 4 | `RATES1`<span class="ty">float?</span> | Döviz alış kuru<span class="en">Buying rate</span> |
| 5 | `RATES2`<span class="ty">float?</span> | Döviz satış kuru<span class="en">Selling rate</span> |
| 6 | `RATES3`<span class="ty">float?</span> | Efektif alış kuru<span class="en">Banknote buying rate</span> |
| 7 | `RATES4`<span class="ty">float?</span> | Efektif satış kuru<span class="en">Banknote selling rate</span> |
| 8 | `EDATE`<span class="ty">datetime?</span> |  |
| 9 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 10 | `APPROVEDATE`<span class="ty">int?</span> | Onay tarihi<span class="en">Approval date</span> |
| 11 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| DAILYEXCHANGES_I1 | evet | `LREF` |
| DAILYEXCHANGES_I2 | evet | `CRTYPE`, `DATE_` |
| DAILYEXCHANGES_I3 | evet | `DATE_`, `CRTYPE` |
| DAILYEXCHANGES_I4 | evet | `CRTYPE`, `EDATE`, `LREF` |
| DAILYEXCHANGES_I5 | evet | `EDATE`, `CRTYPE`, `LREF` |
| DAILYEXCHANGES_I6 |  | `GLOBALID` |
