---
hide:
  - navigation
---

# MSGTEMPLATE

<p class="lede">Mesaj şablonları<span class="en">Message templates</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MSGTEMPLATE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `MSGTYPE`<span class="ty">smallint?</span> | Mesaj türü<span class="en">Message type</span> |
| 3 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 4 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 5 | `MSGTEXT`<span class="ty">varchar(251)?</span> | Mesaj metni<span class="en">Message text</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MSGTEMPLATE_I1 | evet | `LOGICALREF` |
| I021_MSGTEMPLATE_I2 | evet | `MSGTYPE`, `CODE` |
