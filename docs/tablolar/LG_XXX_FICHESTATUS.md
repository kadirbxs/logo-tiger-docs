---
hide:
  - navigation
---

# FICHESTATUS

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FICHESTATUS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TYP`<span class="ty">smallint?</span> |  |
| 3 | `NAME`<span class="ty">varchar(251)?</span> | Adı<span class="en">Name</span> |
| 4 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 5 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 6 | `DEFAULT_`<span class="ty">smallint?</span> | Varsayılan<span class="en">Default</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FICHESTATUS_I1 | evet | `LOGICALREF` |
| I021_FICHESTATUS_I2 | evet | `TYP`, `NAME` |
