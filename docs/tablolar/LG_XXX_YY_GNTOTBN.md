---
hide:
  - navigation
---

# GNTOTBN

<p class="lede">Banka genel toplamları<span class="en">Bank grand totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_GNTOTBN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 3 | `TOTTYP`<span class="ty">smallint?</span> | Banka toplam türü<span class="en">Bank total type</span> |
| 4 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 5 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 6 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 7 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_GNTOTBN_I1 | evet | `LOGICALREF` |
| I021_06_GNTOTBN_I2 | evet | `CARDREF`, `TOTTYP` |
