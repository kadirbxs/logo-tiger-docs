---
hide:
  - navigation
---

# L_PRICEINDEX

<p class="lede">Fiyat endeksleri<span class="en">Price indices</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_PRICEINDEX</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `IDXTYPREF`<span class="ty">int?</span> |  |
| 3 | `IDXDATE`<span class="ty">datetime?</span> | Endeks tarihi<span class="en">Index date</span> |
| 4 | `PRICEIDX`<span class="ty">float?</span> | Fiyat endeksi<span class="en">Price index</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| PRICEINDEX_I1 | evet | `LOGICALREF` |
| PRICEINDEX_I2 | evet | `IDXTYPREF`, `IDXDATE` |
