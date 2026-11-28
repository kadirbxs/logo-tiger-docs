---
hide:
  - navigation
---

# AUTOCTEMPLATE

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_AUTOCTEMPLATE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>14</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TYP`<span class="ty">smallint?</span> |  |
| 3 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 4 | `INCREMENT_`<span class="ty">smallint?</span> | Artış değeri<span class="en">Increment</span> |
| 5 | `CHARREF`<span class="ty">int?</span> |  |
| 6 | `LENGTH`<span class="ty">smallint?</span> | Uzunluk<span class="en">Length</span> |
| 7 | `SSTART`<span class="ty">varchar(25)?</span> |  |
| 8 | `SEND`<span class="ty">varchar(25)?</span> |  |
| 9 | `CHARVALREF`<span class="ty">int?</span> | Özellik değeri referansı<span class="en">Characteristic value reference</span> |
| 10 | `CHARABBREV`<span class="ty">varchar(25)?</span> |  |
| 11 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 12 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 13 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 14 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_AUTOCTEMPLATE_I1 | evet | `LOGICALREF` |
| I021_AUTOCTEMPLATE_I2 |  | `ITEMREF`, `LINENR` |
