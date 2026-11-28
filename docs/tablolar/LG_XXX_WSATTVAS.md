---
hide:
  - navigation
---

# WSATTVAS

<p class="lede">İş istasyonu özellik değeri atamaları<span class="en">Workstation characteristic value assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WSATTVAS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `WSATTRIBASGNREF`<span class="ty">int?</span> | İş istasyonu özellik ataması referansı<span class="en">Workstation characteristic assignment reference</span> |
| 3 | `WSATTRIBVALREF`<span class="ty">int?</span> | Özellik değeri referansı<span class="en">Characteristic value reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WSATTRIBASGNREF` | [WSATTASG](LG_XXX_WSATTASG.md) | `LOGICALREF` |  |
| `WSATTRIBVALREF` | [WSCHVAL](LG_XXX_WSCHVAL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WSATTVAS_I1 | evet | `LOGICALREF` |
| I021_WSATTVAS_I2 |  | `WSATTRIBASGNREF`, `WSATTRIBVALREF` |
| I021_WSATTVAS_I3 |  | `WSATTRIBVALREF`, `WSATTRIBASGNREF` |
