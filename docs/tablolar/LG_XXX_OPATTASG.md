---
hide:
  - navigation
---

# OPATTASG

<p class="lede">Operasyon gereksinimi - iş istasyonu özellik atamaları<span class="en">Operation requirement workstation characteristic assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_OPATTASG</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `WSATTASGREF`<span class="ty">int?</span> | İş istasyonu özellik ataması referansı<span class="en">Workstation characteristic assignment reference</span> |
| 3 | `WSATTVALREF`<span class="ty">int?</span> | İş istasyonu özellik değeri ataması referansı<span class="en">Workstation characteristic value assignment reference</span> |
| 4 | `OPREQREF`<span class="ty">int?</span> | Operasyon ihtiyacı referansı<span class="en">Operation requirement reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WSATTASGREF` | [WSATTASG](LG_XXX_WSATTASG.md) | `LOGICALREF` |  |
| `WSATTVALREF` | [WSATTVAS](LG_XXX_WSATTVAS.md) | `LOGICALREF` |  |
| `OPREQREF` | [OPRTREQ](LG_XXX_OPRTREQ.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_OPATTASG_I1 | evet | `LOGICALREF` |
| I021_OPATTASG_I2 | evet | `WSATTASGREF`, `WSATTVALREF`, `OPREQREF` |
