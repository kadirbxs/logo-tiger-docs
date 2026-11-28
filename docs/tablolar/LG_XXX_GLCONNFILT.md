---
hide:
  - navigation
---

# GLCONNFILT

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_GLCONNFILT</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CONNECTIONREF`<span class="ty">int?</span> |  |
| 3 | `SELNR`<span class="ty">smallint?</span> |  |
| 4 | `SELTYPE`<span class="ty">smallint?</span> |  |
| 5 | `GRPVALUE`<span class="ty">varchar(25)?</span> |  |
| 6 | `BEGVALUE`<span class="ty">varchar(25)?</span> | Başlangıç değeri<span class="en">Start value</span> |
| 7 | `ENDVALUE`<span class="ty">varchar(25)?</span> | Bitiş değeri<span class="en">End value</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_GLCONNFILT_I1 | evet | `LOGICALREF` |
| I021_GLCONNFILT_I2 | evet | `LOGICALREF`, `CONNECTIONREF` |
