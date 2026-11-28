---
hide:
  - navigation
---

# L_DISTRICT

<p class="lede">Semtler<span class="en">Districts</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_DISTRICT</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TOWNNR`<span class="ty">int?</span> | İlçe numarası<span class="en">Town number</span> |
| 3 | `CODE`<span class="ty">varchar(13)?</span> | Kod<span class="en">Code</span> |
| 4 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 5 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 6 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 7 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 8 | `NAME2`<span class="ty">varchar(51)?</span> |  |
| 9 | `NETFLAG`<span class="ty">varchar(37)?</span> |  |
| 10 | `POSTCODE`<span class="ty">varchar(21)?</span> | Posta kodu<span class="en">Postal code</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| DISTRICT_I1 | evet | `LOGICALREF` |
| DISTRICT_I2 | evet | `TOWNNR`, `CODE` |
| DISTRICT_I3 |  | `NAME` |
