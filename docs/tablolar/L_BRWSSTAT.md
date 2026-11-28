---
hide:
  - navigation
---

# L_BRWSSTAT

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_BRWSSTAT</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `OWNER`<span class="ty">smallint?</span> |  |
| 3 | `BRWNR`<span class="ty">smallint?</span> |  |
| 4 | `DOCTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 5 | `ACTIVATED`<span class="ty">smallint?</span> |  |
| 6 | `CURREF`<span class="ty">int?</span> |  |
| 7 | `IDXNR`<span class="ty">smallint?</span> |  |
| 8 | `STATTYPE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| BRWSSTAT_I1 | evet | `LOGICALREF` |
| BRWSSTAT_I2 | evet | `OWNER`, `BRWNR` |
