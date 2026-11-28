---
hide:
  - navigation
---

# FOLDER

<p class="lede">Doküman dizin bilgileri<span class="en">Document directory information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_FOLDER</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 3 | `FPATH`<span class="ty">varchar(201)?</span> | Dosya yolu<span class="en">Path of file</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_FOLDER_I1 | evet | `LOGICALREF` |
| I021_06_FOLDER_I2 |  | `LINETYPE` |
