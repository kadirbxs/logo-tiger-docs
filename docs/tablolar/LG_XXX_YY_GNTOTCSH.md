---
hide:
  - navigation
---

# GNTOTCSH

<p class="lede">Kasa genel toplamları<span class="en">Cash register grand totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_GNTOTCSH</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Kasa referansı<span class="en">Cash register reference</span> |
| 3 | `TOTTYPE`<span class="ty">smallint?</span> | Nakit toplam türü<span class="en">Cash total type</span> |
| 4 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 5 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_GNTOTCSH_I1 | evet | `LOGICALREF` |
| I021_06_GNTOTCSH_I2 | evet | `CARDREF`, `TOTTYPE` |
