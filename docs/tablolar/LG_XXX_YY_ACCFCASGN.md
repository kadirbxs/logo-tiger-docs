---
hide:
  - navigation
---

# ACCFCASGN

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ACCFCASGN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACCFCREF`<span class="ty">int?</span> |  |
| 3 | `FCREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 4 | `TYP`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ACCFCASGN_I1 | evet | `LOGICALREF` |
| I021_06_ACCFCASGN_I2 |  | `ACCFCREF`, `FCREF` |
| I021_06_ACCFCASGN_I3 |  | `FCREF`, `ACCFCREF` |
