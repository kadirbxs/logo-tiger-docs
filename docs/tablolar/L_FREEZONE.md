---
hide:
  - navigation
---

# L_FREEZONE

<p class="lede">Serbest bölgeler<span class="en">Free zones</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_FREEZONE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CNTRNR`<span class="ty">int?</span> | Ülke numarası<span class="en">Country number</span> |
| 3 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 4 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 5 | `EDICODE`<span class="ty">varchar(25)?</span> | EDI kodu<span class="en">EDI code</span> |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| FREEZONE_I1 | evet | `LOGICALREF` |
| FREEZONE_I2 | evet | `CNTRNR`, `CODE` |
| FREEZONE_I3 |  | `NAME` |
