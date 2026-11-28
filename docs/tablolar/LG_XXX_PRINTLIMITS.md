---
hide:
  - navigation
---

# PRINTLIMITS

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PRINTLIMITS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FORMID`<span class="ty">int?</span> | Form numarası<span class="en">Form ID</span> |
| 3 | `PRNLIMIT`<span class="ty">smallint?</span> | Yazdırma limiti<span class="en">Print limit</span> |
| 4 | `TYP`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PRINTLIMITS_I1 | evet | `LOGICALREF` |
