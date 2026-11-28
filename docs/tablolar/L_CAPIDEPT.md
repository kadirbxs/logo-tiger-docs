---
hide:
  - navigation
---

# L_CAPIDEPT

<p class="lede">Bölüm tanımları<span class="en">Department definitions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIDEPT</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `NR`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 4 | `NAME`<span class="ty">varchar(61)?</span> | Bölüm adı<span class="en">Department name</span> |
| 5 | `USEREXT`<span class="ty">int?</span> |  |
| 6 | `MODDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 7 | `MODTIME`<span class="ty">int?</span> | Son değişiklik zamanı<span class="en">Last modification time</span> |
| 8 | `PASSIVE`<span class="ty">smallint?</span> | Pasif<span class="en">Passive (inactive)</span> |
| 9 | `NETFLAG`<span class="ty">varchar(37)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIDEPT_I1 | evet | `LOGICALREF` |
| CAPIDEPT_I2 | evet | `FIRMNR`, `NR` |
| CAPIDEPT_I3 |  | `FIRMNR`, `NAME` |
