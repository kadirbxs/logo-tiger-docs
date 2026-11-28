---
hide:
  - navigation
---

# L_FACULTY

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_FACULTY</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TYP`<span class="ty">smallint?</span> |  |
| 3 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 4 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 5 | `CNTRNR`<span class="ty">int?</span> | Ülke numarası<span class="en">Country number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| FACULTY_I1 | evet | `LOGICALREF` |
| FACULTY_I2 | evet | `TYP`, `CODE` |
