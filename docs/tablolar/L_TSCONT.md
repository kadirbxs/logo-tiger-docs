---
hide:
  - navigation
---

# L_TSCONT

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_TSCONT</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PARAMNAME`<span class="ty">varchar(255)?</span> |  |
| 3 | `REPORTTYPE`<span class="ty">smallint?</span> |  |
| 4 | `NEWPRINTER`<span class="ty">varchar(255)?</span> |  |
| 5 | `ASCII_SKG`<span class="ty">smallint?</span> |  |
| 6 | `ASCII_KA`<span class="ty">smallint?</span> |  |
| 7 | `ASCII_SS`<span class="ty">smallint?</span> |  |
| 8 | `ASCII_AK`<span class="ty">varchar(6)?</span> |  |
| 9 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| TSCONT_I1 | evet | `LOGICALREF` |
