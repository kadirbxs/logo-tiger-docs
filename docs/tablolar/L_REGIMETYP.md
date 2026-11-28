---
hide:
  - navigation
---

# L_REGIMETYP

<p class="lede">Gümrük rejim türleri<span class="en">Customs regime types</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_REGIMETYP</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(13)?</span> | Kod<span class="en">Code</span> |
| 3 | `DEF`<span class="ty">varchar(251)?</span> | Açıklama<span class="en">Description</span> |
| 4 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 5 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 6 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| REGIMETYP_I1 | evet | `LOGICALREF` |
| REGIMETYP_I2 | evet | `CODE` |
