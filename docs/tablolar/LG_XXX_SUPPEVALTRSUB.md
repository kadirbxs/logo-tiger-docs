---
hide:
  - navigation
---

# SUPPEVALTRSUB

<p class="lede">Tedarikçi değerlendirme hareketi alt satırları<span class="en">Supplier evaluation transaction sub-lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SUPPEVALTRSUB</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>14</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SPEVALFICHEREF`<span class="ty">int?</span> | Tedarikçi değerlendirme fişi referansı<span class="en">Supplier evaluation slip reference</span> |
| 3 | `SPEVALTRANSREF`<span class="ty">int?</span> | Tedarikçi değerlendirme hareketi referansı<span class="en">Supplier evaluation transaction reference</span> |
| 4 | `SPEVALTRSETREF`<span class="ty">int?</span> |  |
| 5 | `SPEVALCRSETREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriter seti referansı<span class="en">Supplier evaluation criteria set reference</span> |
| 6 | `SPEVALCRSETLNREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriter seti satırı referansı<span class="en">Supplier evaluation criteria set line reference</span> |
| 7 | `SPEVALCRREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriteri referansı<span class="en">Supplier evaluation criterion reference</span> |
| 8 | `SPEVALCRLNREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriter satırı referansı<span class="en">Supplier evaluation criterion line reference</span> |
| 9 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 10 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 11 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 12 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 13 | `WEIGHT`<span class="ty">float?</span> | Ağırlık<span class="en">Weight</span> |
| 14 | `SCORE`<span class="ty">float?</span> | Puan<span class="en">Score</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SUPPEVALTRSUB_I1 | evet | `LOGICALREF` |
