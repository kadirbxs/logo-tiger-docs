---
hide:
  - navigation
---

# VEHICLEWHOUSE

<p class="lede">Araç - ambar sevkiyat günleri<span class="en">Vehicle to warehouse delivery days</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_VEHICLEWHOUSE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `VEHICLEREF`<span class="ty">int?</span> | Araç referansı<span class="en">Vehicle reference</span> |
| 3 | `WHOUSENR`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 4 | `DAYNR`<span class="ty">smallint?</span> |  |
| 5 | `SHIPBEGTIME`<span class="ty">int?</span> | Sevkiyat başlangıç saati<span class="en">Shipment start time</span> |
| 6 | `SHIPENDTIME`<span class="ty">int?</span> | Sevkiyat bitiş saati<span class="en">Shipment end time</span> |
| 7 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_VEHICLEWHOUSE_I1 | evet | `LOGICALREF` |
