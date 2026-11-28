---
hide:
  - navigation
---

# RESPONSEHISTORY

<p class="lede">e-Belge yanıt geçmişi<span class="en">e-Document response history</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_RESPONSEHISTORY</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DOCTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 3 | `DOCREF`<span class="ty">int?</span> | Belge referansı<span class="en">Document reference</span> |
| 4 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 5 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 6 | `ESTATUS`<span class="ty">smallint?</span> | E-Belge durumu<span class="en">E-Document status</span> |
| 7 | `RESPONSECODE`<span class="ty">smallint?</span> | Yanıt kodu<span class="en">Response code</span> |
| 8 | `RESPONSESTATUS`<span class="ty">smallint?</span> | Yanıt durumu<span class="en">Response status</span> |
| 9 | `RESPONSEDESC`<span class="ty">varchar(256)?</span> | Yanıt açıklaması<span class="en">Response description</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_RESPONSEHISTORY_I1 | evet | `LOGICALREF` |
| I021_06_RESPONSEHISTORY_I2 |  | `DOCTYPE`, `DOCREF` |
