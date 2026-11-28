---
hide:
  - navigation
---

# L_EBUSINESS

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_EBUSINESS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">int?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `PROGID`<span class="ty">int?</span> |  |
| 4 | `PROGSERIALNR`<span class="ty">int?</span> |  |
| 5 | `PROFILESENDED`<span class="ty">smallint?</span> |  |
| 6 | `PROFILEACTIVE`<span class="ty">smallint?</span> |  |
| 7 | `COMPANYDEPLOYED`<span class="ty">smallint?</span> |  |
| 8 | `COMPANYACTIVE`<span class="ty">smallint?</span> |  |
| 9 | `TRYCOUNT`<span class="ty">smallint?</span> | Deneme sayısı<span class="en">Retry count</span> |
| 10 | `REMINDDATE`<span class="ty">datetime?</span> |  |
| 11 | `BLASTDATE`<span class="ty">int?</span> |  |
| 12 | `BWEEKCOUNT`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| EBUSINESS_I1 | evet | `LOGICALREF` |
