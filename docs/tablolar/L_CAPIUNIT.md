---
hide:
  - navigation
---

# L_CAPIUNIT

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIUNIT</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 4 | `NAME`<span class="ty">varchar(61)?</span> | Adı<span class="en">Name</span> |
| 5 | `USEREXT`<span class="ty">int?</span> |  |
| 6 | `MODDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 7 | `MODTIME`<span class="ty">int?</span> | Son değişiklik zamanı<span class="en">Last modification time</span> |
| 8 | `PASSIVE`<span class="ty">smallint?</span> | Pasif<span class="en">Passive (inactive)</span> |
| 9 | `NETFLAG`<span class="ty">varchar(37)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIUNIT_I1 | evet | `LOGICALREF` |
| CAPIUNIT_I2 | evet | `FIRMNR`, `NR` |
| CAPIUNIT_I3 |  | `FIRMNR`, `NAME` |
