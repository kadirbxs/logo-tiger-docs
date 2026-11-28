---
hide:
  - navigation
---

# SPECODES

<p class="lede">Özel kodlar<span class="en">Special codes</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SPECODES</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>18</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODETYPE`<span class="ty">smallint?</span> | Kod türü<span class="en">Code type</span> |
| 3 | `SPECODETYPE`<span class="ty">smallint?</span> | Özel kodun kullanıldığı kayıt türü<span class="en">Record type the code applies to</span> |
| 4 | `SPECODE`<span class="ty">varchar(41)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `DEFINITION_`<span class="ty">varchar(41)?</span> | Açıklama<span class="en">Description</span> |
| 6 | `COLOR`<span class="ty">smallint?</span> | Renk<span class="en">Color</span> |
| 7 | `WINCOLOR`<span class="ty">int?</span> | Pencere rengi<span class="en">Window color</span> |
| 8 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 9 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 10 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 11 | `SPETYP1`<span class="ty">smallint?</span> |  |
| 12 | `SPETYP2`<span class="ty">smallint?</span> |  |
| 13 | `SPETYP3`<span class="ty">smallint?</span> |  |
| 14 | `SPETYP4`<span class="ty">smallint?</span> |  |
| 15 | `SPETYP5`<span class="ty">smallint?</span> |  |
| 16 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 17 | `DEFINITION2`<span class="ty">varchar(41)?</span> | Açıklama 2<span class="en">Description 2</span> |
| 18 | `DEFINITION3`<span class="ty">varchar(41)?</span> | Açıklama 3<span class="en">Description 3</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SPECODES_I1 | evet | `LOGICALREF` |
| I021_SPECODES_I2 |  | `CODETYPE`, `SPECODETYPE`, `SPECODE` |
| I021_SPECODES_I3 |  | `SPECODE` |
| I021_SPECODES_I4 |  | `GLOBALID` |
