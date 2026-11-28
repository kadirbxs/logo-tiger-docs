---
hide:
  - navigation
---

# SUPPCRSETLN

<p class="lede">Tedarikçi değerlendirme kriter seti satırları<span class="en">Supplier evaluation criteria set lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SUPPCRSETLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SPEVALCRSETREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriter seti referansı<span class="en">Supplier evaluation criteria set reference</span> |
| 3 | `SPEVALCRREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriteri referansı<span class="en">Supplier evaluation criterion reference</span> |
| 4 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `WEIGHT`<span class="ty">float?</span> | Ağırlık<span class="en">Weight</span> |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 9 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SUPPCRSETLN_I1 | evet | `LOGICALREF` |
| I021_SUPPCRSETLN_I2 | evet | `SPEVALCRSETREF`, `SPEVALCRREF` |
| I021_SUPPCRSETLN_I3 |  | `SPEVALCRSETREF`, `LINENO_` |
