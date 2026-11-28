---
hide:
  - navigation
---

# L_PRICEINDEXTYP

<p class="lede">Fiyat endeksi türleri<span class="en">Price index types</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_PRICEINDEXTYP</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TYPID`<span class="ty">smallint?</span> | Fiyat endeksi türü numarası<span class="en">Price index type number</span> |
| 3 | `TYPNAME`<span class="ty">varchar(51)?</span> | Fiyat endeksi türü adı<span class="en">Price index type name</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| PRICEINDEXTYP_I1 | evet | `LOGICALREF` |
| PRICEINDEXTYP_I2 | evet | `TYPID`, `TYPNAME` |
