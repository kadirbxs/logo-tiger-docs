---
hide:
  - navigation
---

# PAASDASH

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PAASDASH</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PANELNAME`<span class="ty">varchar(101)?</span> |  |
| 3 | `ID`<span class="ty">int?</span> |  |
| 4 | `SENDDATE`<span class="ty">int?</span> |  |
| 5 | `SENDTIME`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PAASDASH_I1 | evet | `LOGICALREF` |
