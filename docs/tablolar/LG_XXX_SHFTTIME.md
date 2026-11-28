---
hide:
  - navigation
---

# SHFTTIME

<p class="lede">Vardiya saatleri<span class="en">Shift times</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SHFTTIME</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SHIFTREF`<span class="ty">int?</span> | Vardiya referansı<span class="en">Shift reference</span> |
| 3 | `BEGTIME`<span class="ty">int?</span> | Başlangıç zamanı<span class="en">Beginning time</span> |
| 4 | `ENDTIME`<span class="ty">int?</span> | Bitiş saati<span class="en">End time</span> |
| 5 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 6 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `COSTFACTOR`<span class="ty">float?</span> | Maliyet katsayısı<span class="en">Cost factor</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `SHIFTREF` | [SHIFT](LG_XXX_SHIFT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SHFTTIME_I1 | evet | `LOGICALREF` |
| I021_SHFTTIME_I2 |  | `SHIFTREF` |
| I021_SHFTTIME_I3 |  | `SITEID`, `ORGLOGICREF` |
