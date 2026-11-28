---
hide:
  - navigation
---

# DOCSCHEMA

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DOCSCHEMA</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>13</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `HEADERREF`<span class="ty">int?</span> |  |
| 3 | `DOCGROUP`<span class="ty">smallint?</span> |  |
| 4 | `XMLOPTYPE`<span class="ty">smallint?</span> |  |
| 5 | `DOCTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 6 | `DOCTRCODE`<span class="ty">smallint?</span> | Belge işlem türü<span class="en">Document transaction type</span> |
| 7 | `DOCPLUGID`<span class="ty">smallint?</span> |  |
| 8 | `STRGHDOC`<span class="ty">smallint?</span> |  |
| 9 | `STRGHTR`<span class="ty">smallint?</span> |  |
| 10 | `STRGHPLUGID`<span class="ty">smallint?</span> |  |
| 11 | `CROSSDOC`<span class="ty">smallint?</span> |  |
| 12 | `CROSSTR`<span class="ty">smallint?</span> |  |
| 13 | `CROSSPLUGID`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DOCSCHEMA_I1 | evet | `LOGICALREF` |
| I021_06_DOCSCHEMA_I2 |  | `XMLOPTYPE`, `DOCTYPE`, `DOCTRCODE` |
| I021_06_DOCSCHEMA_I3 |  | `DOCGROUP` |
