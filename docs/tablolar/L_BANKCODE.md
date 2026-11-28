---
hide:
  - navigation
---

# L_BANKCODE

<p class="lede">Banka kodları<span class="en">Bank codes</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_BANKCODE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CNTRNR`<span class="ty">int?</span> | Ülke numarası<span class="en">Country number</span> |
| 3 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 4 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 5 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 6 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 7 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 8 | `EDICODE`<span class="ty">varchar(25)?</span> | EDI kodu<span class="en">EDI code</span> |
| 9 | `BICODE`<span class="ty">varchar(25)?</span> | BIC kodu<span class="en">BIC code</span> |
| 10 | `CORRPACC`<span class="ty">varchar(51)?</span> |  |
| 11 | `VOEN`<span class="ty">varchar(51)?</span> | VÖEN (azerbaycan vergi numarası)<span class="en">VOEN (azerbaijan tax ID)</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| BANKCODE_I1 | evet | `LOGICALREF` |
| BANKCODE_I2 | evet | `CNTRNR`, `CODE` |
| BANKCODE_I3 |  | `NAME` |
