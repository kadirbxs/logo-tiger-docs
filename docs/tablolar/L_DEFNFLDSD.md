---
hide:
  - navigation
---

# L_DEFNFLDSD

<p class="lede">Tanımlı alan tanımları<span class="en">User-defined field definitions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_DEFNFLDSD</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>13</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `MODULENR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 3 | `LEVEL_`<span class="ty">smallint?</span> | Seviye<span class="en">Level</span> |
| 4 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 5 | `TYP`<span class="ty">smallint?</span> |  |
| 6 | `CAPTION`<span class="ty">varchar(41)?</span> | Başlık<span class="en">Caption</span> |
| 7 | `FIRMSTRG1`<span class="ty">varchar(255)?</span> |  |
| 8 | `FIRMSTRG2`<span class="ty">varchar(255)?</span> |  |
| 9 | `FIRMSTRG3`<span class="ty">varchar(255)?</span> |  |
| 10 | `FIRMSTRG4`<span class="ty">varchar(255)?</span> |  |
| 11 | `FIRMSTRG5`<span class="ty">varchar(255)?</span> |  |
| 12 | `FIRMSTRCAP`<span class="ty">varchar(126)?</span> |  |
| 13 | `LINEINFO`<span class="ty">varchar(255)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| DEFNFLDSD_I1 | evet | `LOGICALREF` |
| DEFNFLDSD_I2 | evet | `MODULENR`, `LEVEL_`, `NR` |
