---
hide:
  - navigation
---

# L_CURRENCYLIST

<p class="lede">Döviz türleri<span class="en">Currency types</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CURRENCYLIST</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>17</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `CURTYPE`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 4 | `CURCODE`<span class="ty">varchar(6)?</span> | Döviz kodu<span class="en">Currency code</span> |
| 5 | `CURNAME`<span class="ty">varchar(31)?</span> | Döviz adı<span class="en">Currency name</span> |
| 6 | `COEF`<span class="ty">smallint?</span> |  |
| 7 | `SUBDIGITS`<span class="ty">smallint?</span> | Alt birim ondalık basamak sayısı<span class="en">Number of sub-unit decimal digits</span> |
| 8 | `SUBNAME`<span class="ty">varchar(11)?</span> | Alt birim adı<span class="en">Sub-unit name</span> |
| 9 | `DIVFLAG`<span class="ty">smallint?</span> |  |
| 10 | `EMUCURR`<span class="ty">smallint?</span> | EMU para birimi<span class="en">EMU currency</span> |
| 11 | `EURORATE`<span class="ty">float?</span> | Euro dönüşüm oranı<span class="en">Euro conversion rate</span> |
| 12 | `SUBLIMIT`<span class="ty">smallint?</span> |  |
| 13 | `CURSYMBOL`<span class="ty">varchar(6)?</span> | Döviz sembolü<span class="en">Currency symbol</span> |
| 14 | `ROUNDMTD`<span class="ty">smallint?</span> | Yuvarlama yöntemi<span class="en">Rounding method</span> |
| 15 | `TRIEXCH`<span class="ty">smallint?</span> | Üçgen kur çevrimi<span class="en">Triangular exchange conversion</span> |
| 16 | `CURINUSE`<span class="ty">smallint?</span> | Kullanımda<span class="en">In use</span> |
| 17 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CURRENCYLIST_I1 | evet | `LOGICALREF` |
| CURRENCYLIST_I2 | evet | `FIRMNR`, `CURTYPE` |
| CURRENCYLIST_I3 | evet | `FIRMNR`, `CURCODE` |
| CURRENCYLIST_I4 |  | `GLOBALID` |
