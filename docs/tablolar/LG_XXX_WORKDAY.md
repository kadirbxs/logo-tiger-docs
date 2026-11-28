---
hide:
  - navigation
---

# WORKDAY

<p class="lede">Çalışma günleri<span class="en">Working days</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WORKDAY</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>15</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `USERNO`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 3 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 4 | `FACTORYDIVNR`<span class="ty">smallint?</span> | Fabrika işyeri numarası<span class="en">Plant division number</span> |
| 5 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Beginning date</span> |
| 6 | `BEGTIME`<span class="ty">int?</span> | Başlangıç zamanı<span class="en">Beginning time</span> |
| 7 | `ENDTIME`<span class="ty">int?</span> | Bitiş saati<span class="en">End time</span> |
| 8 | `WORKINGDAY`<span class="ty">smallint?</span> | Çalışma günü<span class="en">Working day</span> |
| 9 | `EXPLAIN`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Explanation</span> |
| 10 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 11 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 12 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 13 | `CAUSEREF`<span class="ty">int?</span> | Neden referansı<span class="en">Reason reference</span> |
| 14 | `RESTYPE`<span class="ty">smallint?</span> | Kaynak türü<span class="en">Resource type</span> |
| 15 | `ISFIRMNOTPAY`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WORKDAY_I1 | evet | `LOGICALREF` |
| I021_WORKDAY_I2 |  | `FACTORYNR`, `FACTORYDIVNR` |
| I021_WORKDAY_I3 |  | `SITEID`, `ORGLOGICREF` |
