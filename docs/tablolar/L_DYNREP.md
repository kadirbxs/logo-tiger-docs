---
hide:
  - navigation
---

# L_DYNREP

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_DYNREP</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>21</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `REPID`<span class="ty">int?</span> |  |
| 3 | `MODULEID`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 4 | `REPORTGRPID`<span class="ty">smallint?</span> |  |
| 5 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 6 | `REPORTOWNER`<span class="ty">smallint?</span> |  |
| 7 | `REPORTTYPE`<span class="ty">smallint?</span> |  |
| 8 | `GETTFROMFILTER`<span class="ty">smallint?</span> |  |
| 9 | `PRNTTALLPAGES`<span class="ty">smallint?</span> |  |
| 10 | `GETSHWDETFILTER`<span class="ty">smallint?</span> |  |
| 11 | `ENGINEVER`<span class="ty">int?</span> | Rapor motoru sürümü<span class="en">Report engine version</span> |
| 12 | `REPORTVER`<span class="ty">varchar(17)?</span> |  |
| 13 | `DONTPRNTMSTRDETNOTEX`<span class="ty">smallint?</span> | Detay kaydı yoksa ana kaydı yazdırma<span class="en">Do not print master record when no detail exists</span> |
| 14 | `NAME`<span class="ty">varchar(129)?</span> | Adı<span class="en">Name</span> |
| 15 | `NAME_LNGLISTID`<span class="ty">int?</span> |  |
| 16 | `TITLE`<span class="ty">varchar(129)?</span> | Başlık<span class="en">Title</span> |
| 17 | `TITLE_LNGLISTID`<span class="ty">int?</span> |  |
| 18 | `DBTYPE`<span class="ty">smallint?</span> |  |
| 19 | `USERCANSORTGRP`<span class="ty">smallint?</span> |  |
| 20 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |
| 21 | `FLNAMEFORNAV`<span class="ty">varchar(101)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| DYNREP_I1 | evet | `LOGICALREF` |
| DYNREP_I2 | evet | `REPID` |
