---
hide:
  - navigation
---

# L_SCHOOL

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_SCHOOL</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TYP`<span class="ty">smallint?</span> |  |
| 3 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 4 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 5 | `ADDR1`<span class="ty">varchar(41)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 6 | `ADDR2`<span class="ty">varchar(41)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 7 | `CNTRNR`<span class="ty">int?</span> | Ülke numarası<span class="en">Country number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| SCHOOL_I1 | evet | `LOGICALREF` |
| SCHOOL_I2 | evet | `TYP`, `CODE` |
