---
hide:
  - navigation
---

# ROFMSUB

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ROFMSUB</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ROFMMAINREF`<span class="ty">int?</span> |  |
| 3 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 5 | `FAREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 6 | `ROFMVAL`<span class="ty">float?</span> |  |
| 7 | `ANNVAL`<span class="ty">float?</span> |  |
| 8 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ROFMSUB_I1 | evet | `LOGICALREF` |
