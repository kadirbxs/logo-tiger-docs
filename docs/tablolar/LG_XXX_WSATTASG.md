---
hide:
  - navigation
---

# WSATTASG

<p class="lede">İş istasyonu özellik atamaları<span class="en">Workstation characteristic assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WSATTASG</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 3 | `WSATTRIBREF`<span class="ty">int?</span> | Özellik kodu referansı<span class="en">Characteristic code reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `WSATTRIBREF` | [WSCHCODE](LG_XXX_WSCHCODE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WSATTASG_I1 | evet | `LOGICALREF` |
| I021_WSATTASG_I2 |  | `WSREF`, `WSATTRIBREF` |
| I021_WSATTASG_I3 |  | `WSATTRIBREF`, `WSREF` |
