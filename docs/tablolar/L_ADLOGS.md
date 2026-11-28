---
hide:
  - navigation
---

# L_ADLOGS

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_ADLOGS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ADUSER`<span class="ty">varchar(21)?</span> | Kullanıcı<span class="en">User</span> |
| 3 | `ADDATE`<span class="ty">varchar(21)?</span> | Tarih<span class="en">Date</span> |
| 4 | `ADTIME`<span class="ty">varchar(21)?</span> | Saat<span class="en">Time</span> |
| 5 | `ADMSG`<span class="ty">varchar(251)?</span> | Mesaj<span class="en">Message</span> |
| 6 | `ADINFO`<span class="ty">varchar(251)?</span> | Bilgi<span class="en">Information</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| ADLOGS_I1 | evet | `LOGICALREF` |
