---
hide:
  - navigation
---

# VRNTGENERICINF

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_VRNTGENERICINF</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TYP`<span class="ty">smallint?</span> |  |
| 3 | `CARDREF`<span class="ty">int?</span> |  |
| 4 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 5 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 6 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 7 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 8 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_VRNTGENERICINF_I1 | evet | `LOGICALREF` |
| I021_VRNTGENERICINF_I2 | evet | `TYP`, `CARDREF` |
| I021_VRNTGENERICINF_I3 |  | `TYP`, `ITEMREF` |
