---
hide:
  - navigation
---

# ITMFACTP

<p class="lede">Malzeme fabrika planlama bilgileri<span class="en">Item plant planning information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ITMFACTP</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>38</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 3 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 4 | `SPECIALIZED`<span class="ty">smallint?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 5 | `PROCURECLASS`<span class="ty">smallint?</span> | Temin türü<span class="en">Procurement type</span> |
| 6 | `LOWLEVELCODE`<span class="ty">int?</span> | Düşük seviye kodu<span class="en">Low level code</span> |
| 7 | `DIVLOTSIZE`<span class="ty">smallint?</span> | Bölünebilir lot büyüklüğü<span class="en">Divisible lot size</span> |
| 8 | `MRPCNTRL`<span class="ty">smallint?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 9 | `PLANPOLICY`<span class="ty">smallint?</span> | Planlama metodu<span class="en">Planning method</span> |
| 10 | `LOTSIZINGMTD`<span class="ty">smallint?</span> | Lot belirleme yöntemi<span class="en">Lot determination method</span> |
| 11 | `FIXEDLOTSIZE`<span class="ty">float?</span> | Sabit lot büyüklüğü<span class="en">Fixed lot size</span> |
| 12 | `YIELD`<span class="ty">float?</span> | Verimlilik<span class="en">Efficiency</span> |
| 13 | `MINORDERQTY`<span class="ty">float?</span> | Asgari sipariş miktarı<span class="en">Minimum order quantity</span> |
| 14 | `MAXORDERQTY`<span class="ty">float?</span> | Azami sipariş miktarı<span class="en">Maximum order quantity</span> |
| 15 | `MULTORDERQTY`<span class="ty">float?</span> | Tam katları<span class="en">Exact multiples</span> |
| 16 | `MINORDERDAY`<span class="ty">float?</span> | Asgari sipariş (gün)<span class="en">Minimum order day</span> |
| 17 | `MAXORDERDAY`<span class="ty">float?</span> | Azami sipariş (gün bazında)<span class="en">Maximum order day</span> |
| 18 | `REORDERPOINT`<span class="ty">float?</span> | Yeniden sipariş noktası<span class="en">Reorder point</span> |
| 19 | `AUTOMTRISSUE`<span class="ty">smallint?</span> | Otomatik malzeme çekişi<span class="en">Automatic material withdrawal</span> |
| 20 | `PLANNERREF`<span class="ty">varchar(25)?</span> | Planlayan referansı<span class="en">Planner reference</span> |
| 21 | `BUYERREF`<span class="ty">varchar(25)?</span> | Müşteri referansı<span class="en">Customer reference</span> |
| 22 | `SELADMINREF`<span class="ty">varchar(25)?</span> | Satış sorumlusu kodu<span class="en">Sales manager code</span> |
| 23 | `CSTANALYSTREF`<span class="ty">varchar(25)?</span> | Maliyet analizi referansı<span class="en">Cost specialist reference</span> |
| 24 | `DEFSERILOTNO`<span class="ty">varchar(101)?</span> | Lot / seri numarası ilk değeri<span class="en">Lot / serial number first value</span> |
| 25 | `AUTOLOTOUTMTD`<span class="ty">smallint?</span> | Sarf ve firelerde lot belirleme yöntemi<span class="en">For Usages/Scarps lot determination method</span> |
| 26 | `LOTPARTY`<span class="ty">smallint?</span> | Üretimden giriş lot büyüklüğü<span class="en">Lot size of inputs from production</span> |
| 27 | `OUTLOTSIZE`<span class="ty">float?</span> | Çıkışlar lot büyüklüğü<span class="en">Lot size of outputs</span> |
| 28 | `COUNTFORMPS`<span class="ty">smallint?</span> | MPS ye giriş<span class="en">Enter to MPS</span> |
| 29 | `LOTSIZINGMTD2`<span class="ty">smallint?</span> | Lot belirleme yöntemi 2<span class="en">Lot determination method 2</span> |
| 30 | `FIXEDLOTSIZE2`<span class="ty">float?</span> | Sabit lot büyüklüğü 2<span class="en">Fixed lot size 2</span> |
| 31 | `YIELD2`<span class="ty">float?</span> | Verimlilik 2<span class="en">Efficiency 2</span> |
| 32 | `MINORDERQTY2`<span class="ty">float?</span> | Asgari sipariş miktarı 2<span class="en">Minimum order quantity 2</span> |
| 33 | `MAXORDERQTY2`<span class="ty">float?</span> | Azami sipariş miktarı 2<span class="en">Maximum order quantity 2</span> |
| 34 | `MULTORDERQTY2`<span class="ty">float?</span> | Tam katları 2<span class="en">Exact multiples 2</span> |
| 35 | `CHECKALLINVENS`<span class="ty">smallint?</span> | Tüm ambarlara bakılacak<span class="en">Check all warehouses</span> |
| 36 | `PRODUCTIONFACT`<span class="ty">smallint?</span> | Üretim fabrikası<span class="en">Production factory</span> |
| 37 | `PROCUREINVEN`<span class="ty">smallint?</span> | Temin ambarı<span class="en">Procurement warehouse</span> |
| 38 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ITMFACTP_I1 | evet | `LOGICALREF` |
| I021_ITMFACTP_I2 | evet | `ITEMREF`, `VARIANTREF`, `FACTORYNR` |
