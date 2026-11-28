---
hide:
  - navigation
---

# DIVATRANS

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DIVATRANS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ENTITYTPYE`<span class="ty">smallint?</span> |  |
| 3 | `EXPORTDATETIME`<span class="ty">varchar(33)?</span> |  |
| 4 | `IMPORTDATETIME`<span class="ty">varchar(33)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DIVATRANS_I1 | evet | `LOGICALREF` |
