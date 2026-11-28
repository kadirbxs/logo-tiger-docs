---
hide:
  - navigation
---

# L_CPA_DEF

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CPA_DEF</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CPAREF`<span class="ty">int?</span> |  |
| 3 | `INDEX_`<span class="ty">int?</span> |  |
| 4 | `DESCRIPTION`<span class="ty">varchar(255)?</span> | Açıklama<span class="en">Description</span> |
| 5 | `SCOPE`<span class="ty">varchar(255)?</span> |  |
| 6 | `OUTOFSCOPE`<span class="ty">varchar(255)?</span> |  |
| 7 | `ALSOSCOPE`<span class="ty">varchar(255)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CPA_DEF_I1 | evet | `LOGICALREF` |
| CPA_DEF_I2 |  | `CPAREF` |
| CPA_DEF_I3 | evet | `CPAREF`, `INDEX_` |
