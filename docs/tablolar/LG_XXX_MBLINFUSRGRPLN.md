---
hide:
  - navigation
---

# MBLINFUSRGRPLN

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MBLINFUSRGRPLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `MBLINFUSERREF`<span class="ty">int?</span> |  |
| 3 | `MBLINFGROUPREF`<span class="ty">int?</span> |  |
| 4 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `MBLTYPE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MBLINFUSRGRPLN_I1 | evet | `LOGICALREF` |
