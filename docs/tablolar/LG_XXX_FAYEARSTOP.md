---
hide:
  - navigation
---

# FAYEARSTOP

<p class="lede">Sabit kıymet amortisman durdurma dönemleri<span class="en">Fixed asset depreciation suspension periods</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FAYEARSTOP</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FAREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 3 | `STARTDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 4 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 5 | `EXPLANATION`<span class="ty">varchar(201)?</span> | Açıklama<span class="en">Explanation</span> |
| 6 | `STOPFORACC`<span class="ty">smallint?</span> |  |
| 7 | `STOPFORTAX`<span class="ty">smallint?</span> |  |
| 8 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FAYEARSTOP_I1 | evet | `LOGICALREF` |
