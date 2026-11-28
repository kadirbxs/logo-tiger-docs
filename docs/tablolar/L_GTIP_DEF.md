---
hide:
  - navigation
---

# L_GTIP_DEF

<p class="lede">GTİP kod açıklamaları<span class="en">Customs tariff (GTIP) code descriptions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GTIP_DEF</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GTIPREF`<span class="ty">int?</span> |  |
| 3 | `INDEX_`<span class="ty">int?</span> |  |
| 4 | `DESCRIPTION`<span class="ty">varchar(151)?</span> | Açıklama<span class="en">Description</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GTIP_DEF_I1 | evet | `LOGICALREF` |
| GTIP_DEF_I2 |  | `GTIPREF` |
| GTIP_DEF_I3 | evet | `GTIPREF`, `INDEX_` |
