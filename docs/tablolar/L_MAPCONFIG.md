---
hide:
  - navigation
---

# L_MAPCONFIG

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_MAPCONFIG</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INFOTECHID`<span class="ty">varchar(51)?</span> |  |
| 3 | `CREATIONDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 4 | `WARNINGS`<span class="ty">smallint?</span> |  |
| 5 | `ACTIVATED`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| MAPCONFIG_I1 | evet | `LOGICALREF` |
