---
hide:
  - navigation
---

# L_SMSUSER

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_SMSUSER</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NAME`<span class="ty">varchar(25)?</span> | Adı<span class="en">Name</span> |
| 3 | `SURNAME`<span class="ty">varchar(25)?</span> | Soyadı<span class="en">Surname</span> |
| 4 | `TELONE`<span class="ty">varchar(11)?</span> |  |
| 5 | `ACTIVESTATUS`<span class="ty">smallint?</span> |  |
| 6 | `SUPPLIERCONFIRMED`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| SMSUSER_I1 | evet | `LOGICALREF` |
