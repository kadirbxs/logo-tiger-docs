---
hide:
  - navigation
---

# MOBILEASSET

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MOBILEASSET</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TELNUMBER`<span class="ty">varchar(51)?</span> | Telefon numarası<span class="en">Phone number</span> |
| 3 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 4 | `CYPHCODE`<span class="ty">varchar(17)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 5 | `SPECODE`<span class="ty">varchar(17)?</span> | Özel kod<span class="en">Special code</span> |
| 6 | `SOURCETYPE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MOBILEASSET_I1 | evet | `LOGICALREF` |
