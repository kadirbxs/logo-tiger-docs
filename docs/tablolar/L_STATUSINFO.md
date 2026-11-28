---
hide:
  - navigation
---

# L_STATUSINFO

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_STATUSINFO</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INFOTYP`<span class="ty">smallint?</span> |  |
| 3 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 4 | `DESCRIPTION`<span class="ty">varchar(201)?</span> | Açıklama<span class="en">Description</span> |
| 5 | `FROMWHERE`<span class="ty">smallint?</span> |  |
| 6 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| STATUSINFO_I1 | evet | `LOGICALREF` |
| STATUSINFO_I2 | evet | `INFOTYP`, `NR`, `FROMWHERE` |
