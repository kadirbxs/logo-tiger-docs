---
hide:
  - navigation
---

# STDBOMCOST

<p class="lede">Standart reçete maliyetleri<span class="en">Standard BOM costs</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_STDBOMCOST</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>78</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 3 | `PERIODREF`<span class="ty">int?</span> | Periyot referansı<span class="en">Period reference</span> |
| 4 | `STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 5 | `BOMREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">BOM reference</span> |
| 6 | `BOMREVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |
| 7 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 8 | `CRTYPE`<span class="ty">smallint?</span> | Kullanımda değil<span class="en">NOT IN USE</span> |
| 9 | `TRCURRDATE`<span class="ty">float?</span> | Kullanımda değil<span class="en">NOT IN USE</span> |
| 10 | `STDMTRCOSTLOCAL`<span class="ty">float?</span> | Standart malzeme maliyeti (yerel para birimi)<span class="en">Standard material cost (local currency)</span> |
| 11 | `STDMTRCOSTTRCURR`<span class="ty">float?</span> | Standart malzeme maliyeti (işlem dövizi)<span class="en">Standard material cost (transaction currency)</span> |
| 12 | `STDMTRCOSTREPCURR`<span class="ty">float?</span> | Standart malzeme maliyeti (raporlama dövizi)<span class="en">Standard material cost (reporting currency)</span> |
| 13 | `STDLBRCOSTLOCAL`<span class="ty">float?</span> | Standart işçilik maliyeti (yerel para birimi)<span class="en">Standard labor cost (local currency)</span> |
| 14 | `STDLBRCOSTTRCURR`<span class="ty">float?</span> | Standart işçilik maliyeti (işlem dövizi)<span class="en">Standard labor cost (transaction currency)</span> |
| 15 | `STDLBRCOSTREPCURR`<span class="ty">float?</span> | Standart işçilik maliyeti (raporlama dövizi)<span class="en">Standard labor cost (reporting currency)</span> |
| 16 | `STDWSCOSTLOCAL`<span class="ty">float?</span> | Standart iş istasyonu maliyeti (yerel para birimi)<span class="en">Standard workstation cost (local currency)</span> |
| 17 | `STDWSCOSTTRCURR`<span class="ty">float?</span> | Standart iş istasyonu maliyeti (işlem dövizi)<span class="en">Standard workstation cost (transaction currency)</span> |
| 18 | `STDWSCOSTREPCURR`<span class="ty">float?</span> | Standart iş istasyonu maliyeti (raporlama dövizi)<span class="en">Standard workstation cost (reporting currency)</span> |
| 19 | `STDOVHDCOSTLOCAL`<span class="ty">float?</span> | Standart genel gider maliyeti (yerel para birimi)<span class="en">Standard overhead cost (local currency)</span> |
| 20 | `STDOVHDCOSTTRCURR`<span class="ty">float?</span> | Standart genel gider maliyeti (işlem dövizi)<span class="en">Standard overhead cost (transaction currency)</span> |
| 21 | `STDOVHDCOSTREPCURR`<span class="ty">float?</span> | Standart genel gider maliyeti (raporlama dövizi)<span class="en">Standard overhead cost (reporting currency)</span> |
| 22 | `OVHDCOSTFORMULA`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü<span class="en">Overhead cost formula</span> |
| 23 | `OVHDCOSTREPFORMULA`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü (RD)<span class="en">Overhead cost formula (reporting currency)</span> |
| 24 | `STDUNITCOSTLOCAL`<span class="ty">float?</span> | Standart birim maliyet (yerel para birimi)<span class="en">Standard unit cost (local currency)</span> |
| 25 | `STDUNITCOSTTRCURR`<span class="ty">float?</span> | Standart birim maliyet (işlem dövizi)<span class="en">Standard unit cost (transaction currency)</span> |
| 26 | `STDUNITCOSTREPCURR`<span class="ty">float?</span> | Standart birim maliyet (raporlama dövizi)<span class="en">Standard unit cost (reporting currency)</span> |
| 27 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 28 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 29 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 30 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 31 | `STDOVHDCOSTLOCAL2`<span class="ty">float?</span> | Standart genel gider maliyeti 2 (yerel para birimi)<span class="en">Standard overhead cost 2 (local currency)</span> |
| 32 | `STDOVHDCOSTLOCAL3`<span class="ty">float?</span> | Standart genel gider maliyeti 3 (yerel para birimi)<span class="en">Standard overhead cost 3 (local currency)</span> |
| 33 | `STDOVHDCOSTLOCAL4`<span class="ty">float?</span> | Standart genel gider maliyeti 4 (yerel para birimi)<span class="en">Standard overhead cost 4 (local currency)</span> |
| 34 | `STDOVHDCOSTLOCAL5`<span class="ty">float?</span> | Standart genel gider maliyeti 5 (yerel para birimi)<span class="en">Standard overhead cost 5 (local currency)</span> |
| 35 | `STDOVHDCOSTTRCURR2`<span class="ty">float?</span> | Standart genel gider maliyeti 2 (işlem dövizi)<span class="en">Standard overhead cost 2 (transaction currency)</span> |
| 36 | `STDOVHDCOSTTRCURR3`<span class="ty">float?</span> | Standart genel gider maliyeti 3 (işlem dövizi)<span class="en">Standard overhead cost 3 (transaction currency)</span> |
| 37 | `STDOVHDCOSTTRCURR4`<span class="ty">float?</span> | Standart genel gider maliyeti 4 (işlem dövizi)<span class="en">Standard overhead cost 4 (transaction currency)</span> |
| 38 | `STDOVHDCOSTTRCURR5`<span class="ty">float?</span> | Standart genel gider maliyeti 5 (işlem dövizi)<span class="en">Standard overhead cost 5 (transaction currency)</span> |
| 39 | `STDOVHDCOSTREPCURR2`<span class="ty">float?</span> | Standart genel gider maliyeti 2 (raporlama dövizi)<span class="en">Standard overhead cost 2 (reporting currency)</span> |
| 40 | `STDOVHDCOSTREPCURR3`<span class="ty">float?</span> | Standart genel gider maliyeti 3 (raporlama dövizi)<span class="en">Standard overhead cost 3 (reporting currency)</span> |
| 41 | `STDOVHDCOSTREPCURR4`<span class="ty">float?</span> | Standart genel gider maliyeti 4 (raporlama dövizi)<span class="en">Standard overhead cost 4 (reporting currency)</span> |
| 42 | `STDOVHDCOSTREPCURR5`<span class="ty">float?</span> | Standart genel gider maliyeti 5 (raporlama dövizi)<span class="en">Standard overhead cost 5 (reporting currency)</span> |
| 43 | `OVHDCOSTFORMULA2`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 2<span class="en">Overhead cost formula 2</span> |
| 44 | `OVHDCOSTFORMULA3`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 3<span class="en">Overhead cost formula 3</span> |
| 45 | `OVHDCOSTFORMULA4`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 4<span class="en">Overhead cost formula 4</span> |
| 46 | `OVHDCOSTFORMULA5`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 5<span class="en">Overhead cost formula 5</span> |
| 47 | `OVHDCOSTREPFORMULA2`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 2 (RD)<span class="en">Overhead cost formula 2 (reporting currency)</span> |
| 48 | `OVHDCOSTREPFORMULA3`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 3 (RD)<span class="en">Overhead cost formula 3 (reporting currency)</span> |
| 49 | `OVHDCOSTREPFORMULA4`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 4 (RD)<span class="en">Overhead cost formula 4 (reporting currency)</span> |
| 50 | `OVHDCOSTREPFORMULA5`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 5 (RD)<span class="en">Overhead cost formula 5 (reporting currency)</span> |
| 51 | `BOMTYPE`<span class="ty">smallint?</span> | Ürün reçetesi türü<span class="en">Bill of materials type</span> |
| 52 | `STDOVHDCOSTLOCAL6`<span class="ty">float?</span> | Standart genel gider maliyeti 6 (yerel para birimi)<span class="en">Standard overhead cost 6 (local currency)</span> |
| 53 | `STDOVHDCOSTLOCAL7`<span class="ty">float?</span> | Standart genel gider maliyeti 7 (yerel para birimi)<span class="en">Standard overhead cost 7 (local currency)</span> |
| 54 | `STDOVHDCOSTLOCAL8`<span class="ty">float?</span> | Standart genel gider maliyeti 8 (yerel para birimi)<span class="en">Standard overhead cost 8 (local currency)</span> |
| 55 | `STDOVHDCOSTLOCAL9`<span class="ty">float?</span> | Standart genel gider maliyeti 9 (yerel para birimi)<span class="en">Standard overhead cost 9 (local currency)</span> |
| 56 | `STDOVHDCOSTLOCAL10`<span class="ty">float?</span> | Standart genel gider maliyeti 10 (yerel para birimi)<span class="en">Standard overhead cost 10 (local currency)</span> |
| 57 | `STDOVHDCOSTTRCURR6`<span class="ty">float?</span> | Standart genel gider maliyeti 6 (işlem dövizi)<span class="en">Standard overhead cost 6 (transaction currency)</span> |
| 58 | `STDOVHDCOSTTRCURR7`<span class="ty">float?</span> | Standart genel gider maliyeti 7 (işlem dövizi)<span class="en">Standard overhead cost 7 (transaction currency)</span> |
| 59 | `STDOVHDCOSTTRCURR8`<span class="ty">float?</span> | Standart genel gider maliyeti 8 (işlem dövizi)<span class="en">Standard overhead cost 8 (transaction currency)</span> |
| 60 | `STDOVHDCOSTTRCURR9`<span class="ty">float?</span> | Standart genel gider maliyeti 9 (işlem dövizi)<span class="en">Standard overhead cost 9 (transaction currency)</span> |
| 61 | `STDOVHDCOSTTRCURR10`<span class="ty">float?</span> | Standart genel gider maliyeti 10 (işlem dövizi)<span class="en">Standard overhead cost 10 (transaction currency)</span> |
| 62 | `STDOVHDCOSTREPCURR6`<span class="ty">float?</span> | Standart genel gider maliyeti 6 (raporlama dövizi)<span class="en">Standard overhead cost 6 (reporting currency)</span> |
| 63 | `STDOVHDCOSTREPCURR7`<span class="ty">float?</span> | Standart genel gider maliyeti 7 (raporlama dövizi)<span class="en">Standard overhead cost 7 (reporting currency)</span> |
| 64 | `STDOVHDCOSTREPCURR8`<span class="ty">float?</span> | Standart genel gider maliyeti 8 (raporlama dövizi)<span class="en">Standard overhead cost 8 (reporting currency)</span> |
| 65 | `STDOVHDCOSTREPCURR9`<span class="ty">float?</span> | Standart genel gider maliyeti 9 (raporlama dövizi)<span class="en">Standard overhead cost 9 (reporting currency)</span> |
| 66 | `STDOVHDCOSTREPCURR10`<span class="ty">float?</span> | Standart genel gider maliyeti 10 (raporlama dövizi)<span class="en">Standard overhead cost 10 (reporting currency)</span> |
| 67 | `OVHDCOSTFORMULA6`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 6<span class="en">Overhead cost formula 6</span> |
| 68 | `OVHDCOSTFORMULA7`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 7<span class="en">Overhead cost formula 7</span> |
| 69 | `OVHDCOSTFORMULA8`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 8<span class="en">Overhead cost formula 8</span> |
| 70 | `OVHDCOSTFORMULA9`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 9<span class="en">Overhead cost formula 9</span> |
| 71 | `OVHDCOSTFORMULA10`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 10<span class="en">Overhead cost formula 10</span> |
| 72 | `OVHDCOSTREPFORMULA6`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 6 (RD)<span class="en">Overhead cost formula 6 (reporting currency)</span> |
| 73 | `OVHDCOSTREPFORMULA7`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 7 (RD)<span class="en">Overhead cost formula 7 (reporting currency)</span> |
| 74 | `OVHDCOSTREPFORMULA8`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 8 (RD)<span class="en">Overhead cost formula 8 (reporting currency)</span> |
| 75 | `OVHDCOSTREPFORMULA9`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 9 (RD)<span class="en">Overhead cost formula 9 (reporting currency)</span> |
| 76 | `OVHDCOSTREPFORMULA10`<span class="ty">varchar(121)?</span> | Genel gider maliyet formülü 10 (RD)<span class="en">Overhead cost formula 10 (reporting currency)</span> |
| 77 | `AMOUNT`<span class="ty">float?</span> |  |
| 78 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PERIODREF` | [STDCOSTPERIOD](LG_XXX_STDCOSTPERIOD.md) | `LOGICALREF` |  |
| `STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `BOMREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `BOMREVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_STDBOMCOST_I1 | evet | `LOGICALREF` |
| I021_STDBOMCOST_I2 |  | `PERIODREF` |
| I021_STDBOMCOST_I3 |  | `FACTORYNR` |
| I021_STDBOMCOST_I4 |  | `BOMREF` |
| I021_STDBOMCOST_I5 |  | `BOMREVREF` |
| I021_STDBOMCOST_I6 |  | `PERIODREF`, `STOCKREF`, `VARIANTREF` |
| I021_STDBOMCOST_I7 | evet | `STOCKREF`, `VARIANTREF`, `PERIODREF`, `FACTORYNR`, `BOMREF`, `BOMREVREF`, `BOMTYPE` |
