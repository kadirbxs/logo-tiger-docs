---
hide:
  - navigation
---

# EXCDIFFTRANS

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EXCDIFFTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>13</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 3 | `MODNR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 4 | `TRCODE`<span class="ty">smallint?</span> |  |
| 5 | `CLOSEDMODNR`<span class="ty">smallint?</span> | Kapatılan işlemin modül numarası<span class="en">Module number of the closed transaction</span> |
| 6 | `CLOSEDTRCODE`<span class="ty">smallint?</span> | Kapatılan işlemin işlem türü<span class="en">Transaction type of the closed transaction</span> |
| 7 | `CLOSEDSOURCEFREF`<span class="ty">int?</span> | Kapatılan işlemin kaynak fiş referansı<span class="en">Source voucher reference of the closed transaction</span> |
| 8 | `CLOSINGMODNR`<span class="ty">smallint?</span> | Kapatan işlemin modül numarası<span class="en">Module number of the closing transaction</span> |
| 9 | `CLOSINGTRCODE`<span class="ty">smallint?</span> | Kapatan işlemin işlem türü<span class="en">Transaction type of the closing transaction</span> |
| 10 | `CLOSINGSOURCEFREF`<span class="ty">int?</span> | Kapatan işlemin kaynak fiş referansı<span class="en">Source voucher reference of the closing transaction</span> |
| 11 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 12 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 13 | `CCURRENCY`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EXCDIFFTRANS_I1 | evet | `LOGICALREF` |
