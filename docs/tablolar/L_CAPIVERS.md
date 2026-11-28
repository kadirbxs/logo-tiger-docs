---
hide:
  - navigation
---

# L_CAPIVERS

<p class="lede">Firma veritabanı sürüm bilgileri<span class="en">Company database version information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIVERS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 3 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 4 | `MAJDBVERS`<span class="ty">smallint?</span> |  |
| 5 | `MINDBVERS`<span class="ty">smallint?</span> | Asgari veritabanı sürümü<span class="en">Minimum database version</span> |
| 6 | `RELDBVERS`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIVERS_I1 | evet | `LOGICALREF` |
| CAPIVERS_I2 | evet | `FIRMNR`, `NR` |
