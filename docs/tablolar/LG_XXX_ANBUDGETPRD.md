---
hide:
  - navigation
---

# ANBUDGETPRD

<p class="lede">Analitik bütçe satırı dönem dağılımları<span class="en">Analytic budget line period breakdowns</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ANBUDGETPRD</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>20</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BDGTREF`<span class="ty">int?</span> | Bütçe referansı<span class="en">Budget reference</span> |
| 3 | `BDGTLNREF`<span class="ty">int?</span> |  |
| 4 | `BDGTPRDREF`<span class="ty">int?</span> |  |
| 5 | `PRDNO`<span class="ty">smallint?</span> | Dönem numarası<span class="en">Period number</span> |
| 6 | `PRDBEGDATE`<span class="ty">datetime?</span> | Dönem başlangıç tarihi<span class="en">Period start date</span> |
| 7 | `PRDENDDATE`<span class="ty">datetime?</span> | Dönem bitiş tarihi<span class="en">Period end date</span> |
| 8 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 9 | `CRSACCREF`<span class="ty">int?</span> |  |
| 10 | `CRSRACCREF`<span class="ty">int?</span> |  |
| 11 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 12 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 13 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 14 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 15 | `BDGTREVFCREF`<span class="ty">int?</span> |  |
| 16 | `BDGTREVNO`<span class="ty">smallint?</span> | Bütçe revizyon numarası<span class="en">Budget revision number</span> |
| 17 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 18 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 19 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 20 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ANBUDGETPRD_I1 | evet | `LOGICALREF` |
