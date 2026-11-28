---
hide:
  - navigation
---

# L_CAPISITE

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPISITE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 4 | `CURFLG`<span class="ty">smallint?</span> |  |
| 5 | `PROGID`<span class="ty">smallint?</span> |  |
| 6 | `SERIAL`<span class="ty">int?</span> |  |
| 7 | `LICENCESTR`<span class="ty">varchar(21)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPISITE_I1 | evet | `LOGICALREF` |
| CAPISITE_I2 | evet | `SITEID` |
| CAPISITE_I3 | evet | `NAME` |
