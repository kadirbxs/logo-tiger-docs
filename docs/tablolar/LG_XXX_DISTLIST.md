---
hide:
  - navigation
---

# DISTLIST

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_DISTLIST</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TSUSERNR`<span class="ty">smallint?</span> |  |
| 3 | `TSNAME`<span class="ty">varchar(51)?</span> |  |
| 4 | `TSLOGOADR`<span class="ty">varchar(25)?</span> |  |
| 5 | `TSMAILADR`<span class="ty">varchar(51)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_DISTLIST_I1 | evet | `LOGICALREF` |
