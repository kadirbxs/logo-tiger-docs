---
hide:
  - navigation
---

# EXIMBUSTYP

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_EXIMBUSTYP</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | İthalat/İhracat iş kodu<span class="en">Import / export business code</span> |
| 3 | `DEFINITION_`<span class="ty">varchar(51)?</span> | İthalat/İhracat iş açıklaması<span class="en">Import / export business definition</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_EXIMBUSTYP_I1 | evet | `LOGICALREF` |
| I021_EXIMBUSTYP_I2 | evet | `CODE` |
