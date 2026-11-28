---
hide:
  - navigation
---

# L_COUNTRY

<p class="lede">Ülkeler<span class="en">Countries</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_COUNTRY</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(13)?</span> | Kod<span class="en">Code</span> |
| 3 | `NAME`<span class="ty">varchar(41)?</span> | Adı<span class="en">Name</span> |
| 4 | `COUNTRYNR`<span class="ty">int?</span> | Ülke numarası<span class="en">Country number</span> |
| 5 | `STATESTR`<span class="ty">varchar(13)?</span> |  |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 9 | `NAME2`<span class="ty">varchar(41)?</span> |  |
| 10 | `EDICODE`<span class="ty">varchar(25)?</span> | EDI kodu<span class="en">EDI code</span> |
| 11 | `NETFLAG`<span class="ty">varchar(37)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| COUNTRY_I1 | evet | `LOGICALREF` |
| COUNTRY_I2 | evet | `CODE`, `STATESTR` |
| COUNTRY_I3 | evet | `NAME` |
| COUNTRY_I4 | evet | `COUNTRYNR` |
