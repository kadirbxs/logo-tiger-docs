---
hide:
  - navigation
---

# L_DRIVERS

<p class="lede">Şoförler<span class="en">Drivers</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_DRIVERS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TCNO`<span class="ty">varchar(16)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |
| 3 | `NAME`<span class="ty">varchar(31)?</span> | Adı<span class="en">Name</span> |
| 4 | `SURNAME`<span class="ty">varchar(31)?</span> | Soyadı<span class="en">Surname</span> |
| 5 | `PLATENUM`<span class="ty">varchar(31)?</span> | Plaka<span class="en">Plate number</span> |
| 6 | `CHASSISNUM`<span class="ty">varchar(51)?</span> | Şasi numarası<span class="en">Chassis number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| DRIVERS_I1 | evet | `LOGICALREF` |
| DRIVERS_I2 |  | `NAME` |
