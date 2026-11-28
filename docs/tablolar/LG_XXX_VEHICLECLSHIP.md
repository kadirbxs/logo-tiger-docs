---
hide:
  - navigation
---

# VEHICLECLSHIP

<p class="lede">Araç - cari hesap sevkiyat günleri<span class="en">Vehicle to account delivery days</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_VEHICLECLSHIP</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `VEHICLEREF`<span class="ty">int?</span> | Araç referansı<span class="en">Vehicle reference</span> |
| 3 | `CLCARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 4 | `SHIPINFOREF`<span class="ty">int?</span> | Sevkiyat adresi referansı<span class="en">Shipping address reference</span> |
| 5 | `DAYNR`<span class="ty">smallint?</span> |  |
| 6 | `SHIPBEGTIME`<span class="ty">int?</span> | Sevkiyat başlangıç saati<span class="en">Shipment start time</span> |
| 7 | `SHIPENDTIME`<span class="ty">int?</span> | Sevkiyat bitiş saati<span class="en">Shipment end time</span> |
| 8 | `CANGO`<span class="ty">smallint?</span> |  |
| 9 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_VEHICLECLSHIP_I1 | evet | `LOGICALREF` |
