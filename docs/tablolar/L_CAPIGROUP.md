---
hide:
  - navigation
---

# L_CAPIGROUP

<p class="lede">Kullanıcı grupları<span class="en">User groups</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIGROUP</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 3 | `NAME`<span class="ty">varchar(21)?</span> | Adı<span class="en">Name</span> |
| 4 | `SUPERFLG`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIGROUP_I1 | evet | `LOGICALREF` |
| CAPIGROUP_I2 | evet | `NR` |
| CAPIGROUP_I3 | evet | `NAME` |
