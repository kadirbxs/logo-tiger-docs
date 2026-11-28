---
hide:
  - navigation
---

# L_SHPTYPES

<p class="lede">Teslim şekilleri<span class="en">Shipment types</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_SHPTYPES</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SCODE`<span class="ty">varchar(13)?</span> | Sevkiyat türü kodu<span class="en">Shipment type code</span> |
| 3 | `SDEF`<span class="ty">varchar(51)?</span> | Sevkiyat türü açıklaması<span class="en">Shipment type description</span> |
| 4 | `SDEF2`<span class="ty">varchar(51)?</span> | Sevkiyat türü açıklaması 2<span class="en">Shipment type description 2</span> |
| 5 | `PRICELEVEL`<span class="ty">smallint?</span> |  |
| 6 | `EDICODE`<span class="ty">varchar(13)?</span> | EDI kodu<span class="en">EDI code</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| SHPTYPES_I1 | evet | `LOGICALREF` |
| SHPTYPES_I2 | evet | `SCODE` |
