---
hide:
  - navigation
---

# ANBDGTREVPRD

<p class="lede">Analitik bütçe revizyon satırı dönem dağılımları<span class="en">Analytic budget revision line period breakdowns</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ANBDGTREVPRD</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>21</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 3 | `FTIME`<span class="ty">int?</span> | Fiş saati<span class="en">Voucher time</span> |
| 4 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 5 | `BDGTREF`<span class="ty">int?</span> | Bütçe referansı<span class="en">Budget reference</span> |
| 6 | `BDALLOCFCREF`<span class="ty">int?</span> |  |
| 7 | `BDREVFCREF`<span class="ty">int?</span> |  |
| 8 | `BDREVLNREF`<span class="ty">int?</span> |  |
| 9 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 10 | `CRSACCREF`<span class="ty">int?</span> |  |
| 11 | `CRSRACCREF`<span class="ty">int?</span> |  |
| 12 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 13 | `PRDNO`<span class="ty">smallint?</span> | Dönem numarası<span class="en">Period number</span> |
| 14 | `PRDBEGDATE`<span class="ty">datetime?</span> | Dönem başlangıç tarihi<span class="en">Period start date</span> |
| 15 | `PRDENDDATE`<span class="ty">datetime?</span> | Dönem bitiş tarihi<span class="en">Period end date</span> |
| 16 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 17 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 18 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 19 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 20 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 21 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ANBDGTREVPRD_I1 | evet | `LOGICALREF` |
| I021_06_ANBDGTREVPRD_I2 | evet | `BDREVFCREF`, `BDREVLNREF`, `LINENO_` |
