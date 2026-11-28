---
hide:
  - navigation
---

# WSGRPASS

<p class="lede">İş istasyonu - grup atamaları<span class="en">Workstation to group assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WSGRPASS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `WSGRPREF`<span class="ty">int?</span> | İş istasyonu grubu referansı<span class="en">Workstation group reference</span> |
| 3 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 4 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 5 | `DOMINSHFTGRP`<span class="ty">smallint?</span> | Kullanılacak vardiya<span class="en">Its shift will be used</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WSGRPREF` | [WSGRPF](LG_XXX_WSGRPF.md) | `LOGICALREF` |  |
| `WSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WSGRPASS_I1 | evet | `LOGICALREF` |
| I021_WSGRPASS_I2 |  | `WSGRPREF`, `PRIORITY`, `WSREF` |
| I021_WSGRPASS_I3 |  | `WSREF`, `WSGRPREF` |
