---
hide:
  - navigation
---

# L_DYNREPUSRR

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_DYNREPUSRR</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 3 | `REPID`<span class="ty">int?</span> |  |
| 4 | `ALLOWCUSTDSGN`<span class="ty">smallint?</span> |  |
| 5 | `ALLOWCUSTDSGNSEL`<span class="ty">smallint?</span> |  |
| 6 | `ALLOWUSEREPORT`<span class="ty">smallint?</span> |  |
| 7 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| DYNREPUSRR_I1 | evet | `LOGICALREF` |
| DYNREPUSRR_I2 |  | `USERNR`, `FIRMNR` |
