---
hide:
  - navigation
---

# RULES

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_RULES</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>13</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(9)?</span> | Kod<span class="en">Code</span> |
| 3 | `DEF`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 4 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 5 | `DOCTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 6 | `EVENTKIND`<span class="ty">smallint?</span> | Olay türü<span class="en">Event kind</span> |
| 7 | `RULETYPE`<span class="ty">smallint?</span> | Kural türü<span class="en">Rule type</span> |
| 8 | `DISABLED`<span class="ty">smallint?</span> | Devre dışı<span class="en">Disabled</span> |
| 9 | `DATASOURCETYP`<span class="ty">smallint?</span> |  |
| 10 | `VERSION`<span class="ty">smallint?</span> | Sürüm<span class="en">Version</span> |
| 11 | `PWD`<span class="ty">varchar(25)?</span> | Şifre<span class="en">Password</span> |
| 12 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |
| 13 | `WTHEVKNDSEND`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_RULES_I1 | evet | `LOGICALREF` |
| I021_06_RULES_I2 | evet | `CODE`, `RULETYPE` |
| I021_06_RULES_I3 |  | `PRIORITY`, `DOCTYPE` |
