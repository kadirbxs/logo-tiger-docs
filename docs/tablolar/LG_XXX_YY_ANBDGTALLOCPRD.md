---
hide:
  - navigation
---

# ANBDGTALLOCPRD

<p class="lede">Analitik bütçe aktarım satırı dönem dağılımları<span class="en">Analytic budget allocation line period breakdowns</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ANBDGTALLOCPRD</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>24</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 3 | `FTIME`<span class="ty">int?</span> | Fiş saati<span class="en">Voucher time</span> |
| 4 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 5 | `SRCBDGTREF`<span class="ty">int?</span> | Kaynak bütçe referansı<span class="en">Source budget reference</span> |
| 6 | `DSTBDGTREF`<span class="ty">int?</span> |  |
| 7 | `BDALLOCFCREF`<span class="ty">int?</span> |  |
| 8 | `BDALLOCLNREF`<span class="ty">int?</span> |  |
| 9 | `SRCACCREF`<span class="ty">int?</span> | Kaynak hesap referansı<span class="en">Source account reference</span> |
| 10 | `SRCCRSACCREF`<span class="ty">int?</span> |  |
| 11 | `SRCCRSRACCREF`<span class="ty">int?</span> |  |
| 12 | `DSTACCREF`<span class="ty">int?</span> |  |
| 13 | `DSTCRSACCREF`<span class="ty">int?</span> |  |
| 14 | `DSTCRSRACCREF`<span class="ty">int?</span> |  |
| 15 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 16 | `PRDNO`<span class="ty">smallint?</span> | Dönem numarası<span class="en">Period number</span> |
| 17 | `PRDBEGDATE`<span class="ty">datetime?</span> | Dönem başlangıç tarihi<span class="en">Period start date</span> |
| 18 | `PRDENDDATE`<span class="ty">datetime?</span> | Dönem bitiş tarihi<span class="en">Period end date</span> |
| 19 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 20 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 21 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 22 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 23 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 24 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ANBDGTALLOCPRD_I1 | evet | `LOGICALREF` |
| I021_06_ANBDGTALLOCPRD_I2 | evet | `BDALLOCFCREF`, `BDALLOCLNREF`, `LINENO_` |
