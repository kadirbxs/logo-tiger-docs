---
hide:
  - navigation
---

# SUPPEVALCRLN

<p class="lede">Tedarikçi değerlendirme kriter satırları<span class="en">Supplier evaluation criterion lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SUPPEVALCRLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SPEVALCRREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriteri referansı<span class="en">Supplier evaluation criterion reference</span> |
| 3 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 5 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 9 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 10 | `CRTYPE`<span class="ty">smallint?</span> |  |
| 11 | `FORMULA`<span class="ty">varchar(251)?</span> | Formül<span class="en">Formula</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SUPPEVALCRLN_I1 | evet | `LOGICALREF` |
| I021_SUPPEVALCRLN_I2 | evet | `SPEVALCRREF`, `CODE` |
| I021_SUPPEVALCRLN_I3 |  | `SPEVALCRREF`, `LINENO_` |
