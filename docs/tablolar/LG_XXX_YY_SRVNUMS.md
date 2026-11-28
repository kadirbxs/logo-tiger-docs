---
hide:
  - navigation
---

# SRVNUMS

<p class="lede">Hizmet sipariş/sevk toplamları<span class="en">Service order/shipment totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_SRVNUMS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Hizmet kartı referansı<span class="en">Service card reference</span> |
| 3 | `INVENNO`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 4 | `DURATION`<span class="ty">smallint?</span> | Süre<span class="en">Duration</span> |
| 5 | `ORDERED`<span class="ty">float?</span> | Verilen sipariş miktarı<span class="en">Purchase ordered quantity</span> |
| 6 | `SHIPPED`<span class="ty">float?</span> | Sevkedilen miktar<span class="en">Delivered quantity</span> |
| 7 | `LASTTRDATE`<span class="ty">datetime?</span> | Son hareket tarihi<span class="en">Last transaction date</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [SRVCARD](LG_XXX_SRVCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_SRVNUMS_I1 | evet | `LOGICALREF` |
| I021_06_SRVNUMS_I2 | evet | `CARDREF`, `INVENNO` |
