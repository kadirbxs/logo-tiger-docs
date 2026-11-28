---
hide:
  - navigation
---

# FICHEOBJECT

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_FICHEOBJECT</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 3 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 4 | `OBJECTTYPE`<span class="ty">smallint?</span> | Nesne türü<span class="en">Object type</span> |
| 5 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_FICHEOBJECT_I1 | evet | `LOGICALREF` |
