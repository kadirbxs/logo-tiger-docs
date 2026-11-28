---
hide:
  - navigation
---

# SPECTEMPLATES

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_SPECTEMPLATES</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `HEADERREF`<span class="ty">int?</span> |  |
| 3 | `DOCTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 4 | `EDOCTYPE`<span class="ty">smallint?</span> | E-Belge türü<span class="en">E-Document type</span> |
| 5 | `SPECCODE`<span class="ty">varchar(11)?</span> |  |
| 6 | `TEMPLATENAME`<span class="ty">varchar(201)?</span> | Şablon adı<span class="en">Template name</span> |
| 7 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_SPECTEMPLATES_I1 | evet | `LOGICALREF` |
| I021_06_SPECTEMPLATES_I2 | evet | `HEADERREF`, `DOCTYPE`, `EDOCTYPE`, `SPECCODE` |
