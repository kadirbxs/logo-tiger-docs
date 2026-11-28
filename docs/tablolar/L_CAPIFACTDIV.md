---
hide:
  - navigation
---

# L_CAPIFACTDIV

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIFACTDIV</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `RECNR`<span class="ty">smallint?</span> |  |
| 4 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 5 | `FACTNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 6 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 7 | `USEREXT`<span class="ty">int?</span> |  |
| 8 | `WORKDAYS`<span class="ty">int?</span> |  |
| 9 | `MODDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 10 | `MODTIME`<span class="ty">int?</span> | Son değişiklik zamanı<span class="en">Last modification time</span> |
| 11 | `RECORDNR`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIFACTDIV_I1 | evet | `LOGICALREF` |
| CAPIFACTDIV_I2 | evet | `FIRMNR`, `RECORDNR` |
