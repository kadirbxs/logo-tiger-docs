---
hide:
  - navigation
---

# PRCLSTDIV

<p class="lede">Fiyat kartı işyeri atamaları<span class="en">Price card branch assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PRCLSTDIV</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PARENTPRCREF`<span class="ty">int?</span> | Ana fiyat kartı referansı<span class="en">Parent price card reference</span> |
| 3 | `DIVCODES`<span class="ty">varchar(256)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PRCLSTDIV_I1 | evet | `LOGICALREF` |
| I021_PRCLSTDIV_I2 |  | `PARENTPRCREF` |
