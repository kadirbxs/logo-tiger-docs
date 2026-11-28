---
hide:
  - navigation
---

# EMUHACCSUBACCASGN

<p class="lede">Muhasebe hesabı alt hesap atamaları<span class="en">GL account sub-account assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_EMUHACCSUBACCASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 3 | `SUBACCOUNTREF`<span class="ty">int?</span> | Alt hesap referansı<span class="en">Sub-account reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_EMUHACCSUBACCASGN_I1 | evet | `LOGICALREF` |
| I021_EMUHACCSUBACCASGN_I2 |  | `ACCOUNTREF` |
| I021_EMUHACCSUBACCASGN_I3 |  | `ACCOUNTREF`, `SUBACCOUNTREF` |
