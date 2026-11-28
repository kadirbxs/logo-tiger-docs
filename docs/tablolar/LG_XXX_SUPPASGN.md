---
hide:
  - navigation
---

# SUPPASGN

<p class="lede">Malzeme - tedarikçi atamaları<span class="en">Item to supplier assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SUPPASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>25</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 3 | `SUPPLYTYPE`<span class="ty">smallint?</span> | Müşteri / tedarikçi tipi<span class="en">Customer / supplier type</span> |
| 4 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 5 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 6 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account receivable / payable reference</span> |
| 7 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 8 | `CLCARDTYPE`<span class="ty">smallint?</span> | Cari hesap türü<span class="en">Account receivable / payable type</span> |
| 9 | `KKKCHECK`<span class="ty">smallint?</span> | Kalite kontrol işlemi yapılmadığında<span class="en">In case of inspection not held</span> |
| 10 | `LEADTIME`<span class="ty">float?</span> | Teslim/Temin zamanı<span class="en">Delivery / lead time</span> |
| 11 | `MAXQUANTITY`<span class="ty">float?</span> | Azami miktar<span class="en">Maximum quantity</span> |
| 12 | `MINQUANTITY`<span class="ty">float?</span> | Asgari miktar<span class="en">Minimum quantity</span> |
| 13 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 14 | `SPECIALIZED`<span class="ty">smallint?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 15 | `ICUSTSUPCODE`<span class="ty">varchar(200)?</span> | Müşteri / tedarikçi kodu<span class="en">Customer / supplier code</span> |
| 16 | `ICUSTSUPNAME`<span class="ty">varchar(51)?</span> | Müşteri / tedarikçi açıklaması<span class="en">Customer / supplier description</span> |
| 17 | `QTYDEPLEADTIME`<span class="ty">float?</span> | Miktar bağımlı teslim/temin süresi<span class="en">Quantity dependent delivery / lead time</span> |
| 18 | `PACKETREF`<span class="ty">int?</span> | Paket malzeme referansı<span class="en">Package item reference</span> |
| 19 | `PACKAGINGAMNT`<span class="ty">float?</span> | Paketleme tutarı<span class="en">Packaging amount</span> |
| 20 | `PACKAGINGUOMREF`<span class="ty">int?</span> | Paketleme birimi referansı<span class="en">Packaging unit reference</span> |
| 21 | `PACKETUSETYPE`<span class="ty">smallint?</span> | Paket kullanım türü<span class="en">Packet usage type</span> |
| 22 | `ORDPERC`<span class="ty">float?</span> | Cari hesap sipariş oranı (%)<span class="en">AR/AP order rate (%)</span> |
| 23 | `ORDFREQ`<span class="ty">smallint?</span> | Cari hesap sipariş periyodu (gün)<span class="en">AR/AP order frequency (day)</span> |
| 24 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 25 | `ICUSTSUPBARCODE`<span class="ty">varchar(25)?</span> | Müşteri / tedarikçi barkodu<span class="en">Customer / supplier barcode</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SUPPASGN_I1 | evet | `LOGICALREF` |
| I021_SUPPASGN_I2 |  | `ITEMREF`, `LINENR` |
| I021_SUPPASGN_I3 |  | `ITEMREF`, `CLCARDTYPE`, `CLIENTREF` |
| I021_SUPPASGN_I4 |  | `CLIENTREF`, `SUPPLYTYPE`, `ITEMREF` |
| I021_SUPPASGN_I5 |  | `ICUSTSUPCODE`, `CLIENTREF` |
| I021_SUPPASGN_I6 |  | `ITEMREF`, `VARIANTREF` |
| I021_SUPPASGN_I7 |  | `ITEMREF`, `VARIANTREF`, `LINENR` |
