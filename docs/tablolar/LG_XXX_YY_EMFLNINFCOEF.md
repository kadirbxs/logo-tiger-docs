---
hide:
  - navigation
---

# EMFLNINFCOEF

<p class="lede">Muhasebe hareketleri enflasyon katsayıları<span class="en">GL transaction inflation coefficients</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EMFLNINFCOEF</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>19</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 3 | `INVREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoice reference</span> |
| 4 | `LINEREF`<span class="ty">int?</span> | Muhasebe fişi satırı referansı<span class="en">GL voucher line reference</span> |
| 5 | `FICHEDATE`<span class="ty">datetime?</span> | Fiş tarihi<span class="en">Voucher date</span> |
| 6 | `COEFARR0`<span class="ty">float?</span> | Enflasyon katsayısı 0<span class="en">Inflation coefficient 0</span> |
| 7 | `COEFARR1`<span class="ty">float?</span> | Enflasyon katsayısı 1<span class="en">Inflation coefficient 1</span> |
| 8 | `COEFARR2`<span class="ty">float?</span> | Enflasyon katsayısı 2<span class="en">Inflation coefficient 2</span> |
| 9 | `COEFARR3`<span class="ty">float?</span> | Enflasyon katsayısı 3<span class="en">Inflation coefficient 3</span> |
| 10 | `COEFARR4`<span class="ty">float?</span> | Enflasyon katsayısı 4<span class="en">Inflation coefficient 4</span> |
| 11 | `COEFARR5`<span class="ty">float?</span> | Enflasyon katsayısı 5<span class="en">Inflation coefficient 5</span> |
| 12 | `COEFARR6`<span class="ty">float?</span> | Enflasyon katsayısı 6<span class="en">Inflation coefficient 6</span> |
| 13 | `COEFARR7`<span class="ty">float?</span> | Enflasyon katsayısı 7<span class="en">Inflation coefficient 7</span> |
| 14 | `COEFARR8`<span class="ty">float?</span> | Enflasyon katsayısı 8<span class="en">Inflation coefficient 8</span> |
| 15 | `COEFARR9`<span class="ty">float?</span> | Enflasyon katsayısı 9<span class="en">Inflation coefficient 9</span> |
| 16 | `COEFARR10`<span class="ty">float?</span> | Enflasyon katsayısı 10<span class="en">Inflation coefficient 10</span> |
| 17 | `COEFARR11`<span class="ty">float?</span> | Enflasyon katsayısı 11<span class="en">Inflation coefficient 11</span> |
| 18 | `COEFARR12`<span class="ty">float?</span> | Enflasyon katsayısı 12<span class="en">Inflation coefficient 12</span> |
| 19 | `COEFARR13`<span class="ty">float?</span> | Enflasyon katsayısı 13<span class="en">Inflation coefficient 13</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EMFLNINFCOEF_I1 | evet | `LOGICALREF` |
| I021_06_EMFLNINFCOEF_I2 |  | `FICHEREF`, `LINEREF` |
