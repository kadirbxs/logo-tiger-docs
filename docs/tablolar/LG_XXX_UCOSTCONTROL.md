---
hide:
  - navigation
---

# UCOSTCONTROL

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_UCOSTCONTROL</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CONTROLTYPE`<span class="ty">smallint?</span> |  |
| 3 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 4 | `METHODNAME`<span class="ty">varchar(256)?</span> |  |
| 5 | `CATEGORYNAME`<span class="ty">varchar(41)?</span> |  |
| 6 | `SUCCESSTYPE`<span class="ty">smallint?</span> |  |
| 7 | `ACTIONTYPE`<span class="ty">smallint?</span> |  |
| 8 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 9 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_UCOSTCONTROL_I1 | evet | `LOGICALREF` |
