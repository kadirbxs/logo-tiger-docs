---
hide:
  - navigation
---

# SUPPEVALTRSET

<p class="lede">Tedarikçi değerlendirme hareketi kriter seti satırları<span class="en">Supplier evaluation transaction criteria set lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SUPPEVALTRSET</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SPEVALFICHEREF`<span class="ty">int?</span> | Tedarikçi değerlendirme fişi referansı<span class="en">Supplier evaluation slip reference</span> |
| 3 | `SPEVALTRANSREF`<span class="ty">int?</span> | Tedarikçi değerlendirme hareketi referansı<span class="en">Supplier evaluation transaction reference</span> |
| 4 | `SPEVALCRSETREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriter seti referansı<span class="en">Supplier evaluation criteria set reference</span> |
| 5 | `SPEVALCRREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriteri referansı<span class="en">Supplier evaluation criterion reference</span> |
| 6 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 7 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 8 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 9 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 10 | `WEIGHT`<span class="ty">float?</span> | Ağırlık<span class="en">Weight</span> |
| 11 | `SCORE`<span class="ty">float?</span> | Puan<span class="en">Score</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SUPPEVALTRSET_I1 | evet | `LOGICALREF` |
