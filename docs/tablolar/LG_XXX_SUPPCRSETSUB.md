---
hide:
  - navigation
---

# SUPPCRSETSUB

<p class="lede">Tedarikçi değerlendirme kriter seti alt satırları<span class="en">Supplier evaluation criteria set sub-lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SUPPCRSETSUB</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SPEVALCRSETREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriter seti referansı<span class="en">Supplier evaluation criteria set reference</span> |
| 3 | `SPEVALCRSETLNREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriter seti satırı referansı<span class="en">Supplier evaluation criteria set line reference</span> |
| 4 | `SPEVALCRREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriteri referansı<span class="en">Supplier evaluation criterion reference</span> |
| 5 | `SPEVALCRLNREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriter satırı referansı<span class="en">Supplier evaluation criterion line reference</span> |
| 6 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 7 | `WEIGHT`<span class="ty">float?</span> | Ağırlık<span class="en">Weight</span> |
| 8 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 9 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 10 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 11 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SUPPCRSETSUB_I1 | evet | `LOGICALREF` |
| I021_SUPPCRSETSUB_I2 | evet | `SPEVALCRSETLNREF`, `SPEVALCRLNREF` |
| I021_SUPPCRSETSUB_I3 |  | `SPEVALCRSETLNREF`, `LINENO_` |
