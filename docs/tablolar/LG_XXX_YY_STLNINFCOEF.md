---
hide:
  - navigation
---

# STLNINFCOEF

<p class="lede">Malzeme hareketleri enflasyon katsayıları<span class="en">Item transaction inflation coefficients</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_STLNINFCOEF</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>19</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 3 | `INVREF`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 4 | `LINEREF`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 5 | `FICHEDATE`<span class="ty">datetime?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 6 | `COEFARR0`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 7 | `COEFARR1`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 8 | `COEFARR2`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 9 | `COEFARR3`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 10 | `COEFARR4`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 11 | `COEFARR5`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 12 | `COEFARR6`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 13 | `COEFARR7`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 14 | `COEFARR8`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 15 | `COEFARR9`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 16 | `COEFARR10`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 17 | `COEFARR11`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 18 | `COEFARR12`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 19 | `COEFARR13`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_STLNINFCOEF_I1 | evet | `LOGICALREF` |
| I021_06_STLNINFCOEF_I2 |  | `FICHEREF`, `LINEREF` |
