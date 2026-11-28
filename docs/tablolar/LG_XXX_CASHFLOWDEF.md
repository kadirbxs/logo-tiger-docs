---
hide:
  - navigation
---

# CASHFLOWDEF

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_CASHFLOWDEF</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(51)?</span> | Kod<span class="en">Code</span> |
| 3 | `NAME`<span class="ty">varchar(201)?</span> | Adı<span class="en">Name</span> |
| 4 | `TYP`<span class="ty">smallint?</span> |  |
| 5 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_CASHFLOWDEF_I1 | evet | `LOGICALREF` |
