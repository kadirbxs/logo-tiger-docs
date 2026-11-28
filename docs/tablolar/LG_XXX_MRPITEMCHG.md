---
hide:
  - navigation
---

# MRPITEMCHG

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MRPITEMCHG</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartları referansı<span class="en">Item cards reference</span> |
| 3 | `PARITEMREF`<span class="ty">int?</span> | Malzeme kartları referansı<span class="en">Item cards reference</span> |
| 4 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MRPITEMCHG_I1 | evet | `LOGICALREF` |
