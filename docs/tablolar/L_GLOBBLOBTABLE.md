---
hide:
  - navigation
---

# L_GLOBBLOBTABLE

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GLOBBLOBTABLE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `OWNERNR`<span class="ty">smallint?</span> |  |
| 3 | `TYP`<span class="ty">smallint?</span> |  |
| 4 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GLOBBLOBTABLE_I1 | evet | `LOGICALREF` |
| GLOBBLOBTABLE_I2 |  | `OWNERNR` |
| GLOBBLOBTABLE_I3 | evet | `OWNERNR`, `TYP` |
