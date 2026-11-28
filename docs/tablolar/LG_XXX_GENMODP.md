---
hide:
  - navigation
---

# GENMODP

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_GENMODP</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `MODULENR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 3 | `LEVEL_`<span class="ty">smallint?</span> | Seviye<span class="en">Level</span> |
| 4 | `PARENTREF`<span class="ty">int?</span> | Üst kayıt referansı<span class="en">Parent record reference</span> |
| 5 | `OWNERREF`<span class="ty">int?</span> |  |
| 6 | `INDEX_`<span class="ty">int?</span> |  |
| 7 | `IVALUE`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_GENMODP_I1 | evet | `LOGICALREF` |
| I021_GENMODP_I2 | evet | `MODULENR`, `LEVEL_`, `PARENTREF`, `OWNERREF`, `INDEX_` |
