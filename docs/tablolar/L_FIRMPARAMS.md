---
hide:
  - navigation
---

# L_FIRMPARAMS

<p class="lede">Firma parametreleri<span class="en">Company parameters</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_FIRMPARAMS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `MODULENR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 4 | `GROUPNR`<span class="ty">smallint?</span> | Parametre grubu numarası<span class="en">Parameter group number</span> |
| 5 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 6 | `VALUE`<span class="ty">varchar(201)?</span> | Parametre değeri<span class="en">Parameter value</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| FIRMPARAMS_I1 | evet | `LOGICALREF` |
| FIRMPARAMS_I2 | evet | `FIRMNR`, `CODE` |
