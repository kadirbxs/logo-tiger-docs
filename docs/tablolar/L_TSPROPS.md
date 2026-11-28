---
hide:
  - navigation
---

# L_TSPROPS

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_TSPROPS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TSID`<span class="ty">varchar(25)?</span> |  |
| 3 | `USECUSTOMDIR`<span class="ty">smallint?</span> |  |
| 4 | `USEREPORTNAME`<span class="ty">smallint?</span> |  |
| 5 | `CUSTOMDIR`<span class="ty">varchar(235)?</span> |  |
| 6 | `REPORTNAME`<span class="ty">varchar(20)?</span> |  |
| 7 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 8 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| TSPROPS_I1 | evet | `LOGICALREF` |
