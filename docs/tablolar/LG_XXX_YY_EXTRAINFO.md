---
hide:
  - navigation
---

# EXTRAINFO

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EXTRAINFO</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>34</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `WSNR`<span class="ty">smallint?</span> |  |
| 3 | `TYP`<span class="ty">smallint?</span> |  |
| 4 | `CODE`<span class="ty">varchar(51)?</span> | Kod<span class="en">Code</span> |
| 5 | `DESCRIPTION`<span class="ty">varchar(201)?</span> | Açıklama<span class="en">Description</span> |
| 6 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 7 | `USERNAME`<span class="ty">varchar(21)?</span> | Kullanıcı adı<span class="en">User name</span> |
| 8 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 9 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 10 | `VAR_INT1`<span class="ty">int?</span> |  |
| 11 | `VAR_INT2`<span class="ty">int?</span> |  |
| 12 | `VAR_INT3`<span class="ty">int?</span> |  |
| 13 | `VAR_INT4`<span class="ty">int?</span> |  |
| 14 | `VAR_INT5`<span class="ty">int?</span> |  |
| 15 | `VAR_INT6`<span class="ty">int?</span> |  |
| 16 | `VAR_INT7`<span class="ty">int?</span> |  |
| 17 | `VAR_INT8`<span class="ty">int?</span> |  |
| 18 | `VAR_INT9`<span class="ty">int?</span> |  |
| 19 | `VAR_INT10`<span class="ty">int?</span> |  |
| 20 | `VAR_STR1`<span class="ty">varchar(51)?</span> |  |
| 21 | `VAR_STR2`<span class="ty">varchar(51)?</span> |  |
| 22 | `VAR_STR3`<span class="ty">varchar(51)?</span> |  |
| 23 | `VAR_STR4`<span class="ty">varchar(51)?</span> |  |
| 24 | `VAR_STR5`<span class="ty">varchar(51)?</span> |  |
| 25 | `VAR_STR6`<span class="ty">varchar(51)?</span> |  |
| 26 | `VAR_STR7`<span class="ty">varchar(51)?</span> |  |
| 27 | `VAR_STR8`<span class="ty">varchar(51)?</span> |  |
| 28 | `VAR_STR9`<span class="ty">varchar(51)?</span> |  |
| 29 | `VAR_STR10`<span class="ty">varchar(51)?</span> |  |
| 30 | `DAT_STR1`<span class="ty">varchar(201)?</span> |  |
| 31 | `DAT_STR2`<span class="ty">varchar(201)?</span> |  |
| 32 | `DAT_STR3`<span class="ty">varchar(201)?</span> |  |
| 33 | `DAT_STR4`<span class="ty">varchar(201)?</span> |  |
| 34 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EXTRAINFO_I1 | evet | `LOGICALREF` |
