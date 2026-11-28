---
hide:
  - navigation
---

# PAASDT

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PAASDT</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `REPORTID`<span class="ty">int?</span> |  |
| 3 | `FILTERID`<span class="ty">int?</span> |  |
| 4 | `PAASID`<span class="ty">int?</span> |  |
| 5 | `PAASNAME`<span class="ty">varchar(256)?</span> |  |
| 6 | `CREATEDDATE`<span class="ty">int?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 7 | `CREATEDTIME`<span class="ty">int?</span> | Oluşturma saati<span class="en">Creation time</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PAASDT_I1 | evet | `LOGICALREF` |
| I021_PAASDT_I2 | evet | `PAASID` |
