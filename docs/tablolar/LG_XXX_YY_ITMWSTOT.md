---
hide:
  - navigation
---

# ITMWSTOT

<p class="lede">Malzeme iş istasyonu toplamları<span class="en">Item workstation totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ITMWSTOT</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>21</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 3 | `WSREF`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 4 | `DATE_`<span class="ty">datetime?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 5 | `PLNPRODIN`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 6 | `PLNPRODOUT`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 7 | `PLNOTHERIN`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 8 | `PLNOTHEROUT`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 9 | `PLNWHOUSEIN`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 10 | `PLNWHOUSEOUT`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 11 | `ACTPRODIN`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 12 | `ACTPRODOUT`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 13 | `ACTOTHERIN`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 14 | `ACTOTHEROUT`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 15 | `ACTWHOUSEIN`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 16 | `ACTWHOUSEOUT`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 17 | `ONHAND`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 18 | `LASTTRDATE`<span class="ty">datetime?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 19 | `TRANSFERRED`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 20 | `AVGVALUE`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 21 | `AVGCURRVAL`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ITMWSTOT_I1 | evet | `LOGICALREF` |
| I021_06_ITMWSTOT_I2 |  | `ITEMREF`, `WSREF` |
