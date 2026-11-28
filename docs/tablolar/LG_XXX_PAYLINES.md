---
hide:
  - navigation
---

# PAYLINES

<p class="lede">Ödeme planı satırları<span class="en">Payment plan lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PAYLINES</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>19</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PAYPLANREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 3 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `AFTERDAYS`<span class="ty">smallint?</span> | Tarihe eklenecek gün sayısı<span class="en">Number of days added to the date</span> |
| 5 | `FORMULA`<span class="ty">varchar(31)?</span> | Formül<span class="en">Formula</span> |
| 6 | `CONDITION`<span class="ty">varchar(51)?</span> | Koşul<span class="en">Condition</span> |
| 7 | `DAY_`<span class="ty">varchar(8)?</span> | Gün<span class="en">Day</span> |
| 8 | `MOUNTH`<span class="ty">varchar(6)?</span> | Ay<span class="en">Month</span> |
| 9 | `YEAR_`<span class="ty">varchar(6)?</span> | Yıl<span class="en">Year</span> |
| 10 | `RNDVALUE`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 11 | `ABSDATE`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 12 | `DATETYPE`<span class="ty">smallint?</span> | Tarih türü<span class="en">Date type</span> |
| 13 | `DISCRATE`<span class="ty">float?</span> | İndirim oranı<span class="en">Discount rate</span> |
| 14 | `PAYMENTTYPE`<span class="ty">smallint?</span> | Ödeme türü<span class="en">Payment type</span> |
| 15 | `BANKACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 16 | `REPAYDEFREF`<span class="ty">int?</span> | Geri ödeme planı referansı<span class="en">Repayment plan reference</span> |
| 17 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 18 | `GLOBALCODE`<span class="ty">varchar(11)?</span> | Global kod<span class="en">Global code</span> |
| 19 | `CASHREF`<span class="ty">int?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PAYPLANREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `BANKACCREF` | [BANKACC](LG_XXX_BANKACC.md) | `LOGICALREF` |  |
| `REPAYDEFREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PAYLINES_I1 | evet | `LOGICALREF` |
| I021_PAYLINES_I2 | evet | `PAYPLANREF`, `LINENO_` |
