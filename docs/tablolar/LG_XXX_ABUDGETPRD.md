---
hide:
  - navigation
---

# ABUDGETPRD

<p class="lede">Analitik bütçe dönemleri<span class="en">Analytic budget periods</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ABUDGETPRD</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 4 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 5 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 6 | `APPROVED`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 7 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 8 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 9 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 10 | `SUBPRDNUM`<span class="ty">int?</span> | Alt dönem numarası<span class="en">Sub-period number</span> |
| 11 | `SUBPRDTYPE`<span class="ty">smallint?</span> | Alt dönem türü<span class="en">Sub-period type</span> |
| 12 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ABUDGETPRD_I1 | evet | `LOGICALREF` |
| I021_ABUDGETPRD_I2 | evet | `CODE` |
| I021_ABUDGETPRD_I3 |  | `NAME` |
| I021_ABUDGETPRD_I4 | evet | `BEGDATE` |
| I021_ABUDGETPRD_I5 | evet | `ENDDATE` |
