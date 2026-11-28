---
hide:
  - navigation
---

# ACCOUNTTEMPLATES

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ACCOUNTTEMPLATES</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 3 | `TRCODE`<span class="ty">smallint?</span> |  |
| 4 | `TYP`<span class="ty">smallint?</span> |  |
| 5 | `LASTPARTLEVEL`<span class="ty">smallint?</span> |  |
| 6 | `LASTCODE`<span class="ty">varchar(101)?</span> |  |
| 7 | `USECARDCODE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ACCOUNTTEMPLATES_I1 | evet | `LOGICALREF` |
| I021_ACCOUNTTEMPLATES_I2 | evet | `TRCODE`, `TYP` |
