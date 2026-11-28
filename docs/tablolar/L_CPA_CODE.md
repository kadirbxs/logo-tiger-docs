---
hide:
  - navigation
---

# L_CPA_CODE

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CPA_CODE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `LEVEL_`<span class="ty">smallint?</span> | Seviye<span class="en">Level</span> |
| 4 | `CODEEMPTY`<span class="ty">smallint?</span> |  |
| 5 | `SELECTABLE`<span class="ty">smallint?</span> | Seçilebilir<span class="en">Selectable</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CPA_CODE_I1 | evet | `LOGICALREF` |
| CPA_CODE_I2 | evet | `CODE` |
| CPA_CODE_I3 |  | `LEVEL_` |
