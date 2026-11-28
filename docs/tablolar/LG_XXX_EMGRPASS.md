---
hide:
  - navigation
---

# EMGRPASS

<p class="lede">Çalışan - çalışan grubu atamaları<span class="en">Employee to employee group assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_EMGRPASS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `EMPGRPREF`<span class="ty">int?</span> | Çalışan grup referansı<span class="en">Employee group reference</span> |
| 3 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 4 | `EMPREF`<span class="ty">int?</span> | Çalışan referansı<span class="en">Employee reference</span> |
| 5 | `DOMINSHFTGRP`<span class="ty">smallint?</span> | Kullanılacak vardiya<span class="en">Its shift will be used</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `EMPGRPREF` | [EMPGROUP](LG_XXX_EMPGROUP.md) | `LOGICALREF` |  |
| `EMPREF` | [EMPLOYEE](LG_XXX_EMPLOYEE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_EMGRPASS_I1 | evet | `LOGICALREF` |
| I021_EMGRPASS_I2 | evet | `EMPGRPREF`, `PRIORITY`, `EMPREF` |
| I021_EMGRPASS_I3 | evet | `EMPREF`, `EMPGRPREF` |
