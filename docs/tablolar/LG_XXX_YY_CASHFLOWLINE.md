---
hide:
  - navigation
---

# CASHFLOWLINE

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CASHFLOWLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CFCARDREF`<span class="ty">int?</span> | Nakit akış kartı referansı<span class="en">Cash flow card reference</span> |
| 3 | `INCEXPTYP`<span class="ty">smallint?</span> | Gelir / gider türü<span class="en">Income / expense type</span> |
| 4 | `CLIEREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 5 | `SDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 6 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 7 | `CARDTYPE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CASHFLOWLINE_I1 | evet | `LOGICALREF` |
