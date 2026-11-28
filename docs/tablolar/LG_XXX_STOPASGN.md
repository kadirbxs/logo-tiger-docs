---
hide:
  - navigation
---

# STOPASGN

<p class="lede">Duruş nedeni - iş istasyonu atamaları<span class="en">Stop reason to workstation assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_STOPASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 3 | `CAUSEREF`<span class="ty">int?</span> | Sebep referansı<span class="en">Reason reference</span> |
| 4 | `AFFECTSCOST`<span class="ty">smallint?</span> | Maliyeti etkiler<span class="en">Affects cost</span> |
| 5 | `AFFECTSPLAN`<span class="ty">smallint?</span> | Planı etkiler<span class="en">Affects plan</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `CAUSEREF` | [STOPCAUSE](LG_XXX_STOPCAUSE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_STOPASGN_I1 | evet | `LOGICALREF` |
| I021_STOPASGN_I2 | evet | `WSREF`, `CAUSEREF` |
