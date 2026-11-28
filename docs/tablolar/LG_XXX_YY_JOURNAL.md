---
hide:
  - navigation
---

# JOURNAL

<p class="lede">İşyeri bazında son yevmiye bilgileri<span class="en">Last journal entry information by branch</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_JOURNAL</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BRANCHNR`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 3 | `LSTJNDATE`<span class="ty">int?</span> | Son yevmiye tarihi<span class="en">Last journal date</span> |
| 4 | `LSTJNUMBER`<span class="ty">int?</span> | Son yevmiye numarası<span class="en">Last journal number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_JOURNAL_I1 | evet | `LOGICALREF` |
| I021_06_JOURNAL_I2 | evet | `BRANCHNR`, `LSTJNDATE`, `LSTJNUMBER` |
