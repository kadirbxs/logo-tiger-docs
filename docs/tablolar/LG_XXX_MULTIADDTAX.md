---
hide:
  - navigation
---

# MULTIADDTAX

<p class="lede">Kart bazında çoklu ek vergi atamaları<span class="en">Multiple additional tax assignments per card</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MULTIADDTAX</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDTYPE`<span class="ty">smallint?</span> |  |
| 3 | `CARDREF`<span class="ty">int?</span> |  |
| 4 | `ADDTAXREF`<span class="ty">int?</span> | Ek vergi referansı<span class="en">Additional tax reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MULTIADDTAX_I1 | evet | `LOGICALREF` |
