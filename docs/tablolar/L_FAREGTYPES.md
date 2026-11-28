---
hide:
  - navigation
---

# L_FAREGTYPES

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_FAREGTYPES</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `RCODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `RDEF`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| FAREGTYPES_I1 | evet | `LOGICALREF` |
| FAREGTYPES_I2 | evet | `RCODE` |
