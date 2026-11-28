---
hide:
  - navigation
---

# ACCCRREL

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ACCCRREL</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 3 | `AREF`<span class="ty">int?</span> |  |
| 4 | `CREF`<span class="ty">int?</span> |  |
| 5 | `PREF`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ACCCRREL_I1 | evet | `LOGICALREF` |
| I021_ACCCRREL_I2 |  | `AREF` |
| I021_ACCCRREL_I3 | evet | `AREF`, `LINENO_` |
| I021_ACCCRREL_I4 |  | `AREF`, `CREF` |
| I021_ACCCRREL_I5 |  | `AREF`, `PREF` |
