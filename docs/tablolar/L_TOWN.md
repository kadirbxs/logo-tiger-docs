---
hide:
  - navigation
---

# L_TOWN

<p class="lede">İlçeler<span class="en">Towns</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_TOWN</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CTYREF`<span class="ty">int?</span> | Şehir referansı<span class="en">City reference</span> |
| 3 | `CNTRNR`<span class="ty">int?</span> | Ülke numarası<span class="en">Country number</span> |
| 4 | `CODE`<span class="ty">varchar(13)?</span> | Kod<span class="en">Code</span> |
| 5 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 9 | `NAME2`<span class="ty">varchar(51)?</span> |  |
| 10 | `NETFLAG`<span class="ty">varchar(37)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| TOWN_I1 | evet | `LOGICALREF` |
| TOWN_I2 | evet | `CTYREF`, `CODE` |
| TOWN_I3 |  | `NAME` |
