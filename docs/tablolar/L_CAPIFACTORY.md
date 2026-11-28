---
hide:
  - navigation
---

# L_CAPIFACTORY

<p class="lede">Fabrika tanımları<span class="en">Factory definitions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIFACTORY</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `NR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 4 | `NAME`<span class="ty">varchar(51)?</span> | Fabrika adı<span class="en">Factory name</span> |
| 5 | `DIVISNR`<span class="ty">smallint?</span> | Bağlı olduğu işyeri numarası<span class="en">Number of the division it belongs to</span> |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `USEREXT`<span class="ty">int?</span> |  |
| 8 | `MODDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 9 | `MODTIME`<span class="ty">int?</span> | Son değişiklik zamanı<span class="en">Last modification time</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIFACTORY_I1 | evet | `LOGICALREF` |
| CAPIFACTORY_I2 | evet | `FIRMNR`, `NR` |
| CAPIFACTORY_I3 |  | `FIRMNR`, `NAME` |
