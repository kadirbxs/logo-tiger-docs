---
hide:
  - navigation
---

# L_TAXOFFICE

<p class="lede">Vergi daireleri<span class="en">Tax offices</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_TAXOFFICE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 4 | `ADDR1`<span class="ty">varchar(41)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 5 | `ADDR2`<span class="ty">varchar(41)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 6 | `CNTRNR`<span class="ty">int?</span> | Ülke numarası<span class="en">Country number</span> |
| 7 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 8 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 9 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| TAXOFFICE_I1 | evet | `LOGICALREF` |
| TAXOFFICE_I2 | evet | `CNTRNR`, `CODE` |
| TAXOFFICE_I3 |  | `NAME` |
