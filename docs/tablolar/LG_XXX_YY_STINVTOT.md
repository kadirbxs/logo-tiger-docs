---
hide:
  - navigation
---

# STINVTOT

<p class="lede">Malzeme ambar günlük toplamları<span class="en">Daily item warehouse totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_STINVTOT</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>45</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 3 | `INVENNO`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 4 | `DATE_`<span class="ty">datetime?</span> | Tarih (kümülatif toplam)<span class="en">Date (cumulative total)</span> |
| 5 | `PLNPRODIN`<span class="ty">float?</span> | Planlanan üretimden girişler<span class="en">Planned inputs from production</span> |
| 6 | `PLNPRODOUT`<span class="ty">float?</span> | Planlanan sarf ve fireler<span class="en">Planned consumption and scrap</span> |
| 7 | `PLNOTHERIN`<span class="ty">float?</span> | Planlanan diğer girişler<span class="en">Planned other inputs</span> |
| 8 | `PLNOTHEROUT`<span class="ty">float?</span> | Planlanan diğer çıkışlar<span class="en">Planned other outputs</span> |
| 9 | `PLNWHOUSEIN`<span class="ty">float?</span> | Planlanan ambar girişleri<span class="en">Planned warehouse inputs</span> |
| 10 | `PLNWHOUSEOUT`<span class="ty">float?</span> | Planlanan ambar çıkışları<span class="en">Planned warehouse outputs</span> |
| 11 | `TEMPIN`<span class="ty">float?</span> | Konsinye girişler<span class="en">Consignments received</span> |
| 12 | `TEMPOUT`<span class="ty">float?</span> | Konsinye çıkışlar<span class="en">Consignments issued</span> |
| 13 | `RESERVED`<span class="ty">float?</span> | Rezerve miktarı<span class="en">Reserved quantity</span> |
| 14 | `ACTPORDER`<span class="ty">float?</span> | Verilen siparişler<span class="en">Purchase orders</span> |
| 15 | `RECEIVED`<span class="ty">float?</span> | Sevkedilen alış siparişleri<span class="en">Delivered purchase orders</span> |
| 16 | `ACTPRODIN`<span class="ty">float?</span> | Gerçekleşen üretimden girişler<span class="en">Actual inputs from production</span> |
| 17 | `ACTOTHERIN`<span class="ty">float?</span> | Gerçekleşen diğer girişler<span class="en">Actual other inputs</span> |
| 18 | `ACTSORDER`<span class="ty">float?</span> | Alınan siparişler<span class="en">Sales orders</span> |
| 19 | `SHIPPED`<span class="ty">float?</span> | Sevk edilen satış siparişleri<span class="en">Shipped sales orders</span> |
| 20 | `ACTWASTE`<span class="ty">float?</span> | Gerçekleşen sarf ve fireler<span class="en">Actual consumption and scrap</span> |
| 21 | `ACTOTHEROUT`<span class="ty">float?</span> | Gerçekleşen diğer çıkışlar<span class="en">Actual other outputs</span> |
| 22 | `TRANSFERRED`<span class="ty">float?</span> | Devir (açılış) miktarı<span class="en">Carried-over (opening) quantity</span> |
| 23 | `AVGVALUE`<span class="ty">float?</span> | Ortalama değer<span class="en">Average value</span> |
| 24 | `AVGCURRVAL`<span class="ty">float?</span> | Ortalama değer (raporlama dövizi)<span class="en">Average value (reporting currency)</span> |
| 25 | `PURAMNT`<span class="ty">float?</span> | Alımlar miktarı<span class="en">Purchase quantity</span> |
| 26 | `PURCASH`<span class="ty">float?</span> | Alımlar tutarı<span class="en">Purchase amount</span> |
| 27 | `PURCURR`<span class="ty">float?</span> | Alımlar tutarı (raporlama dövizi)<span class="en">Purchase amount (reporting currency)</span> |
| 28 | `SALAMNT`<span class="ty">float?</span> | Satış miktarı<span class="en">Sales quantity</span> |
| 29 | `SALCASH`<span class="ty">float?</span> | Satış tutarı<span class="en">Sales amount</span> |
| 30 | `SALCURR`<span class="ty">float?</span> | Satış tutarı (raporlama dövizi)<span class="en">Sales amount (reporting currency)</span> |
| 31 | `LASTTRDATE`<span class="ty">datetime?</span> | Son hareket tarihi<span class="en">Last transaction date</span> |
| 32 | `ONHAND`<span class="ty">float?</span> | Eldekiler<span class="en">On hand</span> |
| 33 | `ACTWHOUSEIN`<span class="ty">float?</span> | Gerçekleşen ambar girişleri<span class="en">Actual warehouse inputs</span> |
| 34 | `ACTWHOUSEOUT`<span class="ty">float?</span> | Gerçekleşen ambar çıkışları<span class="en">Actual warehouse outputs</span> |
| 35 | `COUNTADD`<span class="ty">float?</span> | Sayım fazlası<span class="en">Cycle count (+)</span> |
| 36 | `COUNTDEC`<span class="ty">float?</span> | Sayım eksiği<span class="en">Cycle count (-)</span> |
| 37 | `DISTRESERVED`<span class="ty">float?</span> | Dağıtım rezerve miktarı<span class="en">Reserved distribution amount</span> |
| 38 | `ONVEHICLE`<span class="ty">float?</span> | Dağıtımda<span class="en">In distribution</span> |
| 39 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 40 | `INVENCOSTGRP`<span class="ty">smallint?</span> | Ambar maliyet grubu<span class="en">Warehouse cost group</span> |
| 41 | `MEETPLANIN`<span class="ty">float?</span> |  |
| 42 | `PLNRSRVPRODIN`<span class="ty">float?</span> |  |
| 43 | `PLNRSRVPRODOUT`<span class="ty">float?</span> |  |
| 44 | `PLNRSRVWHOUSEIN`<span class="ty">float?</span> |  |
| 45 | `PLNRSRVWHOUSEOUT`<span class="ty">float?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_STINVTOT_I1 | evet | `LOGICALREF` |
