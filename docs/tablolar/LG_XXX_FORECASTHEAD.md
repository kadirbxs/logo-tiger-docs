---
hide:
  - navigation
---

# FORECASTHEAD

<p class="lede">Talep tahmini başlıkları<span class="en">Demand forecast headers</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FORECASTHEAD</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>18</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `RUNDATE`<span class="ty">datetime?</span> |  |
| 7 | `USERNO`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 8 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 9 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 10 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 11 | `SOURCETYPE`<span class="ty">smallint?</span> |  |
| 12 | `PERIODTYPE`<span class="ty">smallint?</span> | Periyot türü<span class="en">Period type</span> |
| 13 | `GROUPTYPE`<span class="ty">smallint?</span> |  |
| 14 | `AMOUNTTYPE`<span class="ty">smallint?</span> |  |
| 15 | `GRPVARIANT`<span class="ty">smallint?</span> |  |
| 16 | `CORRECTION`<span class="ty">smallint?</span> |  |
| 17 | `EXTCOUNT`<span class="ty">smallint?</span> |  |
| 18 | `CYCLECOUNT`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FORECASTHEAD_I1 | evet | `LOGICALREF` |
| I021_FORECASTHEAD_I2 | evet | `CODE` |
