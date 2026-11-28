---
hide:
  - navigation
---

# SECTORSUB

<p class="lede">Alt sektör tanımları<span class="en">Sub-sector definitions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SECTORSUB</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `MAINSECTORREF`<span class="ty">int?</span> |  |
| 3 | `CODE`<span class="ty">varchar(51)?</span> | Kod<span class="en">Code</span> |
| 4 | `EXPLANATION`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Explanation</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SECTORSUB_I1 | evet | `LOGICALREF` |
| I021_SECTORSUB_I2 |  | `CODE` |
| I021_SECTORSUB_I3 |  | `EXPLANATION` |
