---
hide:
  - navigation
---

# L_CURRENCYPARS

<p class="lede">Döviz parametreleri<span class="en">Currency parameters</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CURRENCYPARS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>27</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `EXCTYPHEADS1`<span class="ty">varchar(21)?</span> | Kur türü başlığı 1<span class="en">Exchange rate type caption 1</span> |
| 4 | `EXCTYPHEADS2`<span class="ty">varchar(21)?</span> | Kur türü başlığı 2<span class="en">Exchange rate type caption 2</span> |
| 5 | `EXCTYPHEADS3`<span class="ty">varchar(21)?</span> | Kur türü başlığı 3<span class="en">Exchange rate type caption 3</span> |
| 6 | `EXCTYPHEADS4`<span class="ty">varchar(21)?</span> | Kur türü başlığı 4<span class="en">Exchange rate type caption 4</span> |
| 7 | `USEEXCTYPE`<span class="ty">smallint?</span> |  |
| 8 | `PTOLERPERC`<span class="ty">smallint?</span> |  |
| 9 | `NTOLERPERC`<span class="ty">smallint?</span> |  |
| 10 | `CHKTOLER`<span class="ty">smallint?</span> |  |
| 11 | `CHKTOLEREXC`<span class="ty">smallint?</span> |  |
| 12 | `CHKTOLERTRN`<span class="ty">smallint?</span> |  |
| 13 | `MONFRAC`<span class="ty">smallint?</span> |  |
| 14 | `USEEXCTYPEITM`<span class="ty">smallint?</span> |  |
| 15 | `USEEXCTYPEPRCH`<span class="ty">smallint?</span> |  |
| 16 | `USEEXCTYPESALE`<span class="ty">smallint?</span> |  |
| 17 | `USEEXCTYPECL`<span class="ty">smallint?</span> |  |
| 18 | `USEEXCTYPECS`<span class="ty">smallint?</span> |  |
| 19 | `USEEXCTYPEBN`<span class="ty">smallint?</span> |  |
| 20 | `USEEXCTYPECASH`<span class="ty">smallint?</span> |  |
| 21 | `USEEXCTYPEEXPORT`<span class="ty">smallint?</span> |  |
| 22 | `USEEXCTYPEIMPORT`<span class="ty">smallint?</span> |  |
| 23 | `CHSEXCCOL4`<span class="ty">smallint?</span> |  |
| 24 | `CHKCURRTRNS`<span class="ty">smallint?</span> |  |
| 25 | `CHSEXCCOL3`<span class="ty">smallint?</span> |  |
| 26 | `CHSEXCCOL1`<span class="ty">smallint?</span> |  |
| 27 | `CHSEXCCOL2`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CURRENCYPARS_I1 | evet | `LOGICALREF` |
| CURRENCYPARS_I2 | evet | `FIRMNR` |
