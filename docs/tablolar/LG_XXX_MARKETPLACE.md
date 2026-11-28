---
hide:
  - navigation
---

# MARKETPLACE

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MARKETPLACE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PAYERTYPE`<span class="ty">smallint?</span> |  |
| 3 | `PROVIDER`<span class="ty">varchar(101)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MARKETPLACE_I1 | evet | `LOGICALREF` |
