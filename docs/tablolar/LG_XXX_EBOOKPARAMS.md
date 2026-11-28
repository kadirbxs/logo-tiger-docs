---
hide:
  - navigation
---

# EBOOKPARAMS

<p class="lede">e-Defter parametreleri<span class="en">e-Ledger parameters</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_EBOOKPARAMS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>51</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 3 | `MODULENR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 4 | `TRANSTYPE1`<span class="ty">smallint?</span> |  |
| 5 | `TRANSTYPE2`<span class="ty">smallint?</span> |  |
| 6 | `TRANSTYPE3`<span class="ty">smallint?</span> |  |
| 7 | `TRANSTYPE4`<span class="ty">smallint?</span> |  |
| 8 | `TRANSTYPE5`<span class="ty">smallint?</span> |  |
| 9 | `TRANSTYPE6`<span class="ty">smallint?</span> |  |
| 10 | `TRANSTYPE7`<span class="ty">smallint?</span> |  |
| 11 | `TRANSTYPE8`<span class="ty">smallint?</span> |  |
| 12 | `TRANSTYPE9`<span class="ty">smallint?</span> |  |
| 13 | `TRANSTYPE10`<span class="ty">smallint?</span> |  |
| 14 | `TRANSTYPE11`<span class="ty">smallint?</span> |  |
| 15 | `TRANSTYPE12`<span class="ty">smallint?</span> |  |
| 16 | `TRANSTYPE13`<span class="ty">smallint?</span> |  |
| 17 | `TRANSTYPE14`<span class="ty">smallint?</span> |  |
| 18 | `TRANSTYPE15`<span class="ty">smallint?</span> |  |
| 19 | `TRANSTYPE16`<span class="ty">smallint?</span> |  |
| 20 | `TRANSTYPE17`<span class="ty">smallint?</span> |  |
| 21 | `TRANSTYPE18`<span class="ty">smallint?</span> |  |
| 22 | `TRANSTYPE19`<span class="ty">smallint?</span> |  |
| 23 | `TRANSTYPE20`<span class="ty">smallint?</span> |  |
| 24 | `TRANSTYPE21`<span class="ty">smallint?</span> |  |
| 25 | `TRANSTYPE22`<span class="ty">smallint?</span> |  |
| 26 | `TRANSTYPE23`<span class="ty">smallint?</span> |  |
| 27 | `TRANSTYPE24`<span class="ty">smallint?</span> |  |
| 28 | `TRANSTYPE25`<span class="ty">smallint?</span> |  |
| 29 | `TRANSTYPE26`<span class="ty">smallint?</span> |  |
| 30 | `TRANSTYPE27`<span class="ty">smallint?</span> |  |
| 31 | `TRANSTYPE28`<span class="ty">smallint?</span> |  |
| 32 | `TRANSTYPE29`<span class="ty">smallint?</span> |  |
| 33 | `TRANSTYPE30`<span class="ty">smallint?</span> |  |
| 34 | `TRANSTYPE31`<span class="ty">smallint?</span> |  |
| 35 | `TRANSTYPE32`<span class="ty">smallint?</span> |  |
| 36 | `TRANSTYPE33`<span class="ty">smallint?</span> |  |
| 37 | `TRANSTYPE34`<span class="ty">smallint?</span> |  |
| 38 | `TRANSTYPE35`<span class="ty">smallint?</span> |  |
| 39 | `TRANSTYPE36`<span class="ty">smallint?</span> |  |
| 40 | `TRANSTYPE37`<span class="ty">smallint?</span> |  |
| 41 | `TRANSTYPE38`<span class="ty">smallint?</span> |  |
| 42 | `TRANSTYPE39`<span class="ty">smallint?</span> |  |
| 43 | `TRANSTYPE40`<span class="ty">smallint?</span> |  |
| 44 | `EINVTYPE1`<span class="ty">smallint?</span> |  |
| 45 | `EINVTYPE2`<span class="ty">smallint?</span> |  |
| 46 | `EINVTYPE3`<span class="ty">smallint?</span> |  |
| 47 | `EINVTYPE4`<span class="ty">smallint?</span> |  |
| 48 | `DOCNOFOREBOOK`<span class="ty">smallint?</span> |  |
| 49 | `DOCDATEFOREBOOK`<span class="ty">smallint?</span> |  |
| 50 | `DOCEXP`<span class="ty">varchar(51)?</span> |  |
| 51 | `PAYMTHD`<span class="ty">varchar(51)?</span> | Ödeme yöntemi<span class="en">Payment method</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_EBOOKPARAMS_I1 | evet | `LOGICALREF` |
