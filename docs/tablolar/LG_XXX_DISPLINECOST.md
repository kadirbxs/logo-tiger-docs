---
hide:
  - navigation
---

# DISPLINECOST

<p class="lede">İş emri maliyetleri<span class="en">Work order costs</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_DISPLINECOST</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>37</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRODORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 3 | `DISPLINEREF`<span class="ty">int?</span> | İş emri referansı<span class="en">Work order reference</span> |
| 4 | `PRDREF`<span class="ty">int?</span> |  |
| 5 | `COSTTYPE`<span class="ty">smallint?</span> |  |
| 6 | `MATERIALCOST`<span class="ty">float?</span> | Malzeme maliyeti<span class="en">Material cost</span> |
| 7 | `EQUIPTCOST`<span class="ty">float?</span> | Ekipman maliyeti<span class="en">Equipment cost</span> |
| 8 | `WSCOST`<span class="ty">float?</span> | İş istasyonu maliyeti<span class="en">Workstation cost</span> |
| 9 | `LABORCOST`<span class="ty">float?</span> | İşçilik maliyeti<span class="en">Labor cost</span> |
| 10 | `OVERHCOST`<span class="ty">float?</span> | Genel gider maliyeti<span class="en">Overhead cost</span> |
| 11 | `TOTALCOST`<span class="ty">float?</span> | Toplam maliyet<span class="en">Total cost</span> |
| 12 | `MATERIALRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden malzeme maliyeti<span class="en">Material cost in reporting currency</span> |
| 13 | `EQUIPTRPCOST`<span class="ty">float?</span> | Ekipman maliyeti (raporlama dövizi)<span class="en">Equipment cost (reporting currency)</span> |
| 14 | `WSRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden iş istasyonu maliyeti<span class="en">Workstation cost in reporting currency</span> |
| 15 | `LABORRPCOST`<span class="ty">float?</span> | İşçilik maliyeti (raporlama dövizi)<span class="en">Labor cost (reporting currency)</span> |
| 16 | `OVERHRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti<span class="en">Overhead cost in reporting currency</span> |
| 17 | `TOTALRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden toplam maliyet<span class="en">Total cost in reporting currency</span> |
| 18 | `OVERHCOSTG1`<span class="ty">float?</span> | Genel gider maliyeti 1<span class="en">Overhead cost 1</span> |
| 19 | `OVERHCOSTG2`<span class="ty">float?</span> | Genel gider maliyeti 2<span class="en">Overhead cost 2</span> |
| 20 | `OVERHCOSTG3`<span class="ty">float?</span> | Genel gider maliyeti 3<span class="en">Overhead cost 3</span> |
| 21 | `OVERHCOSTG4`<span class="ty">float?</span> | Genel gider maliyeti 4<span class="en">Overhead cost 4</span> |
| 22 | `OVERHCOSTG5`<span class="ty">float?</span> | Genel gider maliyeti 5<span class="en">Overhead cost 5</span> |
| 23 | `OVERHCOSTG6`<span class="ty">float?</span> | Genel gider maliyeti 6<span class="en">Overhead cost 6</span> |
| 24 | `OVERHCOSTG7`<span class="ty">float?</span> | Genel gider maliyeti 7<span class="en">Overhead cost 7</span> |
| 25 | `OVERHCOSTG8`<span class="ty">float?</span> | Genel gider maliyeti 8<span class="en">Overhead cost 8</span> |
| 26 | `OVERHCOSTG9`<span class="ty">float?</span> | Genel gider maliyeti 9<span class="en">Overhead cost 9</span> |
| 27 | `OVERHCOSTG10`<span class="ty">float?</span> | Genel gider maliyeti 10<span class="en">Overhead cost 10</span> |
| 28 | `OVERHRPCOSTG1`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti 1<span class="en">Overhead cost 1 in reporting currency</span> |
| 29 | `OVERHRPCOSTG2`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti 2<span class="en">Overhead cost 2 in reporting currency</span> |
| 30 | `OVERHRPCOSTG3`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti 3<span class="en">Overhead cost 3 in reporting currency</span> |
| 31 | `OVERHRPCOSTG4`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti 4<span class="en">Overhead cost 4 in reporting currency</span> |
| 32 | `OVERHRPCOSTG5`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti 5<span class="en">Overhead cost 5 in reporting currency</span> |
| 33 | `OVERHRPCOSTG6`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti 6<span class="en">Overhead cost 6 in reporting currency</span> |
| 34 | `OVERHRPCOSTG7`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti 7<span class="en">Overhead cost 7 in reporting currency</span> |
| 35 | `OVERHRPCOSTG8`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti 8<span class="en">Overhead cost 8 in reporting currency</span> |
| 36 | `OVERHRPCOSTG9`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti 9<span class="en">Overhead cost 9 in reporting currency</span> |
| 37 | `OVERHRPCOSTG10`<span class="ty">float?</span> | Raporlama dövizi cinsinden genel gider maliyeti 10<span class="en">Overhead cost 10 in reporting currency</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_DISPLINECOST_I1 | evet | `LOGICALREF` |
| I021_DISPLINECOST_I2 |  | `DISPLINEREF`, `PRDREF` |
| I021_DISPLINECOST_I3 |  | `DISPLINEREF`, `PRDREF`, `COSTTYPE` |
| I021_DISPLINECOST_I4 |  | `DISPLINEREF`, `COSTTYPE` |
| I021_DISPLINECOST_I5 |  | `PRODORDREF`, `DISPLINEREF`, `PRDREF`, `COSTTYPE` |
