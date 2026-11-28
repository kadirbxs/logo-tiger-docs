---
hide:
  - navigation
---

# L_CTYCODES

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CTYCODES</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CPHCODE`<span class="ty">varchar(9)?</span> |  |
| 3 | `CNAME`<span class="ty">varchar(51)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CTYCODES_I1 | evet | `LOGICALREF` |
| CTYCODES_I2 | evet | `CPHCODE` |
