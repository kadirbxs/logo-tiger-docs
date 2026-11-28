---
hide:
  - navigation
---

# CHANGELOG

<p class="lede">Kayıt değişiklik günlüğü<span class="en">Record change log</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_CHANGELOG</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `RECORDREF`<span class="ty">int?</span> | İlgili kayıt referansı<span class="en">Related record reference</span> |
| 3 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 4 | `OPERATION`<span class="ty">smallint?</span> |  |
| 5 | `FORMID`<span class="ty">smallint?</span> | Form numarası<span class="en">Form ID</span> |
| 6 | `DESCRIPTION`<span class="ty">varchar(101)?</span> | Açıklama<span class="en">Description</span> |
| 7 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 8 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 9 | `PERIOD`<span class="ty">smallint?</span> |  |
| 10 | `MODULETYPE`<span class="ty">smallint?</span> | Modül türü<span class="en">Module type</span> |
| 11 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_CHANGELOG_I1 | evet | `LOGICALREF` |
| I021_CHANGELOG_I2 |  | `DATE_` |
| I021_CHANGELOG_I3 |  | `RECORDREF`, `MODULETYPE` |
