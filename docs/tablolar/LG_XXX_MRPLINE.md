---
hide:
  - navigation
---

# MRPLINE

<p class="lede">MRP satırları<span class="en">MRP lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MRPLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>28</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `USERNO`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 3 | `FACTNO`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Plant number</span> |
| 4 | `RUNDATE`<span class="ty">datetime?</span> | Planlama tarihi<span class="en">Planning date</span> |
| 5 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 6 | `DUEDATE`<span class="ty">datetime?</span> | Vade<span class="en">Due date</span> |
| 7 | `PARITEMREF`<span class="ty">int?</span> | Malzeme sınıfı referansı (malzeme sınıfı detayı içeren satırlar için)<span class="en">Material class reference (only for lines having material class details)</span> |
| 8 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Material reference</span> |
| 9 | `UNITREF`<span class="ty">int?</span> | Ana birim referansı<span class="en">Main unit reference</span> |
| 10 | `REQAMOUNT`<span class="ty">float?</span> | Toplam gereksinim miktarı<span class="en">Total requirement amount</span> |
| 11 | `PRODAMOUNT`<span class="ty">float?</span> | Toplam üretim miktarı<span class="en">Total production amount</span> |
| 12 | `FROZEN`<span class="ty">smallint?</span> | Sabitlendi<span class="en">Frozen</span> |
| 13 | `CUSTORDERS`<span class="ty">float?</span> | Müşteri siparişleri tutarı<span class="en">Customer orders amount</span> |
| 14 | `USERDEMAND`<span class="ty">float?</span> | Kullanıcı talepleri miktarı<span class="en">User demands amount</span> |
| 15 | `UNSIZEDAMOUNT`<span class="ty">float?</span> | Başlangıç kullanıcı tutarı<span class="en">Initial user amount</span> |
| 16 | `PARENTLINEREF`<span class="ty">int?</span> | Üst MRP satırı referansı<span class="en">Parent MRP line reference</span> |
| 17 | `HEADERREF`<span class="ty">int?</span> | MRP başlığı referansı<span class="en">MRP header reference</span> |
| 18 | `USERINVEN`<span class="ty">float?</span> | Hedef stok<span class="en">Target inventory</span> |
| 19 | `DEMANDTOTAL`<span class="ty">float?</span> | Talep fişleri toplamı<span class="en">Demand fiches amount</span> |
| 20 | `PLNINVENCHG`<span class="ty">float?</span> | Planlanan stok seviyesi değişimi<span class="en">Planned inventory level change</span> |
| 21 | `BOMREVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |
| 22 | `SUPPLIERREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Accounts receivable / payable reference</span> |
| 23 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 24 | `ORDLINEREF`<span class="ty">int?</span> | Sipariş hareketleri referansı<span class="en">Order transactions reference</span> |
| 25 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 26 | `OPERATIONREF`<span class="ty">int?</span> | İşlem referansı<span class="en">Operation reference</span> |
| 27 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 28 | `BOMTYPE`<span class="ty">smallint?</span> | Ürün reçetesi türü<span class="en">Bill of materials type</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PARITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UNITREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PARENTLINEREF` | [MRPLINE](LG_XXX_MRPLINE.md) | `LOGICALREF` |  |
| `HEADERREF` | [MRPHEAD](LG_XXX_MRPHEAD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MRPLINE_I1 | evet | `LOGICALREF` |
| I021_MRPLINE_I2 |  | `LINETYPE`, `HEADERREF`, `ITEMREF`, `VARIANTREF`, `DUEDATE`, `PARENTLINEREF`, `ORDLINEREF` |
| I021_MRPLINE_I3 |  | `BOMREVREF` |
