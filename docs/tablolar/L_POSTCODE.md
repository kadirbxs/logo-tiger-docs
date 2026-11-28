---
hide:
  - navigation
---

# L_POSTCODE

<p class="lede">Posta kodları<span class="en">Postal codes</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_POSTCODE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `COUNTRY`<span class="ty">int?</span> | Ülke referansı<span class="en">Country reference</span> |
| 3 | `CITY`<span class="ty">int?</span> | Şehir referansı<span class="en">City reference</span> |
| 4 | `POSTCODE`<span class="ty">varchar(21)?</span> | Posta kodu<span class="en">Postal code</span> |
| 5 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 6 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 7 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| POSTCODE_I1 | evet | `LOGICALREF` |
| POSTCODE_I2 | evet | `COUNTRY`, `CITY`, `POSTCODE` |
| POSTCODE_I3 |  | `COUNTRY`, `POSTCODE` |
| POSTCODE_I4 |  | `POSTCODE` |
