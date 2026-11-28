---
hide:
  - navigation
---

# CHARSETASGN

<p class="lede">Özellik seti özellik atamaları<span class="en">Characteristic set assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_CHARSETASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CHARSETREF`<span class="ty">int?</span> | Özellik seti referansı<span class="en">Characteristic set reference</span> |
| 3 | `CHARCODEREF`<span class="ty">int?</span> | Özellik kodu referansı<span class="en">Characteristic code reference</span> |
| 4 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 6 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 7 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_CHARSETASGN_I1 | evet | `LOGICALREF` |
| I021_CHARSETASGN_I2 | evet | `CHARSETREF`, `CHARCODEREF` |
| I021_CHARSETASGN_I3 | evet | `CHARCODEREF`, `CHARSETREF` |
