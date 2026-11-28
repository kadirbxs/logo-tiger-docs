---
hide:
  - navigation
---

# L_PCKCODES

<p class="lede">Ambalaj kodları<span class="en">Packaging codes</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_PCKCODES</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PCODE`<span class="ty">varchar(13)?</span> | Kap cinsi kodu<span class="en">Package type code</span> |
| 3 | `PDEF`<span class="ty">varchar(51)?</span> | Kap cinsi açıklaması<span class="en">Package type description</span> |
| 4 | `PDEF2`<span class="ty">varchar(51)?</span> | Kap cinsi açıklaması 2<span class="en">Package type description 2</span> |
| 5 | `EDICODE`<span class="ty">varchar(13)?</span> | EDI kodu<span class="en">EDI code</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| PCKCODES_I1 | evet | `LOGICALREF` |
| PCKCODES_I2 | evet | `PCODE` |
