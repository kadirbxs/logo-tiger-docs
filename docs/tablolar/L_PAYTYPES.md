---
hide:
  - navigation
---

# L_PAYTYPES

<p class="lede">Dış ticaret ödeme şekilleri<span class="en">Foreign trade payment types</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_PAYTYPES</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(13)?</span> | Kod<span class="en">Code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 4 | `NAME2`<span class="ty">varchar(51)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| PAYTYPES_I1 | evet | `LOGICALREF` |
| PAYTYPES_I2 | evet | `CODE` |
