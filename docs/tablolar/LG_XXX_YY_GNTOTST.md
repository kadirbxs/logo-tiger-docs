---
hide:
  - navigation
---

# GNTOTST

<p class="lede">Malzeme ambar genel toplamları<span class="en">Item warehouse grand totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_GNTOTST</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>42</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 3 | `INVENNO`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 4 | `PLNPRODIN`<span class="ty">float?</span> | Planlanan üretimden girişler<span class="en">Planned inputs from production</span> |
| 5 | `PLNPRODOUT`<span class="ty">float?</span> | Planlanan sarf ve fireler<span class="en">Planned consumption and scrap</span> |
| 6 | `PLNOTHERIN`<span class="ty">float?</span> | Planlanan diğer girişler<span class="en">Planned other inputs</span> |
| 7 | `PLNOTHEROUT`<span class="ty">float?</span> | Planlanan diğer çıkışlar<span class="en">Planned other outputs</span> |
| 8 | `PLNWHOUSEIN`<span class="ty">float?</span> | Planlanan ambar girişleri<span class="en">Planned warehouse inputs</span> |
| 9 | `PLNWHOUSEOUT`<span class="ty">float?</span> | Planlanan ambar çıkışları<span class="en">Planned warehouse outputs</span> |
| 10 | `TEMPIN`<span class="ty">float?</span> | Konsinye girişler<span class="en">Consignments received</span> |
| 11 | `TEMPOUT`<span class="ty">float?</span> | Konsinye çıkışlar<span class="en">Consignments issued</span> |
| 12 | `RESERVED`<span class="ty">float?</span> | Rezerve miktarı<span class="en">Reserved quantity</span> |
| 13 | `ACTPORDER`<span class="ty">float?</span> | Verilen siparişler<span class="en">Purchase orders</span> |
| 14 | `RECEIVED`<span class="ty">float?</span> | Sevkedilen alış siparişleri<span class="en">Delivered purchase orders</span> |
| 15 | `ACTPRODIN`<span class="ty">float?</span> | Gerçekleşen üretimden girişler<span class="en">Actual inputs from production</span> |
| 16 | `ACTOTHERIN`<span class="ty">float?</span> | Gerçekleşen diğer girişler<span class="en">Actual other inputs</span> |
| 17 | `ACTSORDER`<span class="ty">float?</span> | Alınan siparişler<span class="en">Sales orders</span> |
| 18 | `SHIPPED`<span class="ty">float?</span> | Sevk edilen satış siparişleri<span class="en">Shipped sales orders</span> |
| 19 | `ACTWASTE`<span class="ty">float?</span> | Gerçekleşen sarf ve fireler<span class="en">Actual consumption and scrap</span> |
| 20 | `ACTOTHEROUT`<span class="ty">float?</span> | Gerçekleşen diğer çıkışlar<span class="en">Actual other outputs</span> |
| 21 | `TRANSFERRED`<span class="ty">float?</span> | Devir (açılış) miktarı<span class="en">Carried-over (opening) quantity</span> |
| 22 | `AVGVALUE`<span class="ty">float?</span> | Ortalama değer<span class="en">Average value</span> |
| 23 | `AVGCURRVAL`<span class="ty">float?</span> | Ortalama değer (raporlama dövizi)<span class="en">Average value (reporting currency)</span> |
| 24 | `PURAMNT`<span class="ty">float?</span> | Alımlar miktarı<span class="en">Purchase quantity</span> |
| 25 | `PURCASH`<span class="ty">float?</span> | Alımlar tutarı<span class="en">Purchase amount</span> |
| 26 | `PURCURR`<span class="ty">float?</span> | Alımlar tutarı (raporlama dövizi)<span class="en">Purchase amount (reporting currency)</span> |
| 27 | `SALAMNT`<span class="ty">float?</span> | Satış miktarı<span class="en">Sales quantity</span> |
| 28 | `SALCASH`<span class="ty">float?</span> | Satış tutarı<span class="en">Sales amount</span> |
| 29 | `SALCURR`<span class="ty">float?</span> | Satış tutarı (raporlama dövizi)<span class="en">Sales amount (reporting currency)</span> |
| 30 | `LASTTRDATE`<span class="ty">datetime?</span> | Son hareket tarihi<span class="en">Last transaction date</span> |
| 31 | `ONHAND`<span class="ty">float?</span> | Eldekiler<span class="en">On hand</span> |
| 32 | `ACTWHOUSEIN`<span class="ty">float?</span> | Gerçekleşen ambar girişleri<span class="en">Actual warehouse inputs</span> |
| 33 | `ACTWHOUSEOUT`<span class="ty">float?</span> | Gerçekleşen ambar çıkışları<span class="en">Actual warehouse outputs</span> |
| 34 | `COUNTADD`<span class="ty">float?</span> | Sayım fazlası<span class="en">Cycle count (+)</span> |
| 35 | `COUNTDEC`<span class="ty">float?</span> | Sayım eksiği<span class="en">Cycle count (-)</span> |
| 36 | `DISTRESERVED`<span class="ty">float?</span> | Dağıtım rezerve miktarı<span class="en">Reserved distribution amount</span> |
| 37 | `ONVEHICLE`<span class="ty">float?</span> | Dağıtımda<span class="en">In distribution</span> |
| 38 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 39 | `PLNRSRVPRODIN`<span class="ty">float?</span> |  |
| 40 | `PLNRSRVPRODOUT`<span class="ty">float?</span> |  |
| 41 | `PLNRSRVWHOUSEIN`<span class="ty">float?</span> |  |
| 42 | `PLNRSRVWHOUSEOUT`<span class="ty">float?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_GNTOTST_I1 | evet | `LOGICALREF` |
| I021_06_GNTOTST_I2 | evet | `STOCKREF`, `INVENNO` |
| I021_06_GNTOTST_I3 | evet | `INVENNO`, `STOCKREF` |
