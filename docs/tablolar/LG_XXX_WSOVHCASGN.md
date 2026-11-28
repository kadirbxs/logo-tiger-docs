---
hide:
  - navigation
---

# WSOVHCASGN

<p class="lede">İş istasyonu - genel gider merkezi atamaları<span class="en">Workstation to overhead center assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WSOVHCASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 3 | `OVHDCENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Overhead center reference</span> |
| 4 | `HASACTIVITYRIGHT`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `OVHDCENTERREF` | [OVRHDCENTER](LG_XXX_OVRHDCENTER.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WSOVHCASGN_I1 | evet | `LOGICALREF` |
| I021_WSOVHCASGN_I2 |  | `OVHDCENTERREF` |
| I021_WSOVHCASGN_I3 |  | `WSREF` |
