---
hide:
  - navigation
---

# CSPAYMENT

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CSPAYMENT</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>17</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PAYTYPE`<span class="ty">smallint?</span> |  |
| 3 | `BNACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 4 | `CSHACCREF`<span class="ty">int?</span> |  |
| 5 | `CASHTRNSREF`<span class="ty">int?</span> | Kasa hareketi referansı<span class="en">Cash transaction reference</span> |
| 6 | `BNFCREF`<span class="ty">int?</span> |  |
| 7 | `CLFCREF`<span class="ty">int?</span> | Cari hesap fişi referansı<span class="en">Account voucher reference</span> |
| 8 | `CSREF`<span class="ty">int?</span> | Çek/senet referansı<span class="en">Cheque/promissory note reference</span> |
| 9 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 10 | `AMOUNT`<span class="ty">float?</span> | Tutar<span class="en">Amount</span> |
| 11 | `DUEDIFFAMNT`<span class="ty">float?</span> | Vade farkı tutarı<span class="en">Due date difference amount</span> |
| 12 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 13 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 14 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 15 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 16 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 17 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CSPAYMENT_I1 | evet | `LOGICALREF` |
