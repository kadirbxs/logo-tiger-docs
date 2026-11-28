---
hide:
  - navigation
---

# STFCEXTINF

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_STFCEXTINF</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STFCREF`<span class="ty">int?</span> | Malzeme fişleri referansı<span class="en">Item vouchers reference</span> |
| 3 | `ARTDESGES`<span class="ty">varchar(17)?</span> | Ticaret cinsi<span class="en">Business type</span> |
| 4 | `VERKEHRSZ`<span class="ty">varchar(17)?</span> | Verkehrszweign |
| 5 | `VERFAHREN`<span class="ty">varchar(17)?</span> | Verfahren (Export-Import) |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_STFCEXTINF_I1 | evet | `LOGICALREF` |
| I021_06_STFCEXTINF_I2 | evet | `STFCREF` |
