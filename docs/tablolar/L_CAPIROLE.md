---
hide:
  - navigation
---

# L_CAPIROLE

<p class="lede">Kullanıcı rolleri<span class="en">User roles</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIROLE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 4 | `CUSTTABLE`<span class="ty">varchar(31)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIROLE_I1 | evet | `LOGICALREF` |
| CAPIROLE_I2 | evet | `NR` |
| CAPIROLE_I3 | evet | `NAME` |
