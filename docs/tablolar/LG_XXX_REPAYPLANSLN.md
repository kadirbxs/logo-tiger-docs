---
hide:
  - navigation
---

# REPAYPLANSLN

<p class="lede">Banka geri ödeme planı satırları<span class="en">Bank repayment plan lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_REPAYPLANSLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>19</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `REPAYPLANREF`<span class="ty">int?</span> | Geri ödeme planları referansı<span class="en">Back payment plans reference</span> |
| 3 | `LINENO_`<span class="ty">smallint?</span> | Geri ödeme planı satır numarası<span class="en">Back payment plan line number</span> |
| 4 | `FORMULA`<span class="ty">varchar(31)?</span> | Geri ödeme planı formülü<span class="en">Repayment plan formula</span> |
| 5 | `CONDITION`<span class="ty">varchar(51)?</span> | Geri ödeme plan koşulu<span class="en">Back payment plan condition</span> |
| 6 | `DAY`<span class="ty">varchar(8)?</span> | Geri ödeme plan günü<span class="en">Back payment plan day</span> |
| 7 | `MONTH`<span class="ty">varchar(6)?</span> | Geri ödeme planı ayı<span class="en">Repayment plan month</span> |
| 8 | `YEAR`<span class="ty">varchar(6)?</span> | Geri ödeme planı yılı<span class="en">Back payment plan year</span> |
| 9 | `RNDVALUE`<span class="ty">float?</span> | Geri ödeme planı yuvarlama tabanı<span class="en">Back payment plan rounding base</span> |
| 10 | `DISCRATE`<span class="ty">float?</span> | Geri ödeme planı indirim oranı<span class="en">Back payment plan discount rate</span> |
| 11 | `POSCOMSN`<span class="ty">float?</span> | Geri ödeme planı hizmet komisyonu<span class="en">Back payment plan service commission</span> |
| 12 | `POINTCOMSN`<span class="ty">float?</span> | Geri ödeme planı puan komisyonu<span class="en">Back payment plan point commission</span> |
| 13 | `DUEDIFFCOMSN`<span class="ty">float?</span> | Geri ödeme planı vade farkı<span class="en">Repayment plan due date difference charge</span> |
| 14 | `CALCTYPE`<span class="ty">smallint?</span> | Tutar hesabı<span class="en">Amount account</span> |
| 15 | `REPAYDAY`<span class="ty">varchar(8)?</span> | Geri ödeme günü<span class="en">Back payment day</span> |
| 16 | `REPAYMONTH`<span class="ty">varchar(6)?</span> | Geri ödeme ayı<span class="en">Back payment month</span> |
| 17 | `FORMULA1`<span class="ty">varchar(31)?</span> | Formül 1<span class="en">Formula 1</span> |
| 18 | `FORMULA2`<span class="ty">varchar(31)?</span> | Formül 2<span class="en">Formula 2</span> |
| 19 | `FORMULA3`<span class="ty">varchar(31)?</span> | Formül 3<span class="en">Formula 3</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_REPAYPLANSLN_I1 | evet | `LOGICALREF` |
| I021_REPAYPLANSLN_I2 | evet | `REPAYPLANREF`, `LINENO_` |
