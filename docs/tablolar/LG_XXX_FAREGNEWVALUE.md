---
hide:
  - navigation
---

# FAREGNEWVALUE

<p class="lede">Sabit kıymet yeni değer kayıtları<span class="en">Fixed asset new value records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FAREGNEWVALUE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FAREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 4 | `NEWVALUE`<span class="ty">float?</span> | Yeni değer<span class="en">New value</span> |
| 5 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 6 | `ACCFLG`<span class="ty">smallint?</span> |  |
| 7 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 8 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 9 | `NEWREPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden yeni değer<span class="en">New value in reporting currency</span> |
| 10 | `DEPTABTYP`<span class="ty">smallint?</span> |  |
| 11 | `LINEEXP`<span class="ty">varchar(251)?</span> | Satır açıklaması<span class="en">Line description</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FAREGNEWVALUE_I1 | evet | `LOGICALREF` |
