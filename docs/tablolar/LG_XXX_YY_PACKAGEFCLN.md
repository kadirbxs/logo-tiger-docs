---
hide:
  - navigation
---

# PACKAGEFCLN

<p class="lede">Paketleme fişi satırları<span class="en">Packaging slip lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PACKAGEFCLN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>23</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PACKFICHEREF`<span class="ty">int?</span> | Paket fişi referansı<span class="en">Package slip reference</span> |
| 3 | `DATE_`<span class="ty">int?</span> | Tarih<span class="en">Date</span> |
| 4 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 5 | `PARENTPACKLNREF`<span class="ty">int?</span> | Üst paket satırı referansı<span class="en">Parent package line reference</span> |
| 6 | `INGREDIENTTYPE`<span class="ty">smallint?</span> | Paket fişi içerik türü<span class="en">Package voucher content type</span> |
| 7 | `INGREDIENTREF`<span class="ty">int?</span> | Paket içeriği referansı<span class="en">Package content reference</span> |
| 8 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 9 | `LINEBARCODE`<span class="ty">varchar(17)?</span> | Paket barkodu<span class="en">Packet barcode</span> |
| 10 | `PACKAGENUMBER`<span class="ty">varchar(51)?</span> | Paket numarası<span class="en">Packet number</span> |
| 11 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 12 | `LINEINDEX`<span class="ty">smallint?</span> | Paket seviyesi<span class="en">Packet level</span> |
| 13 | `PACKUINFO1`<span class="ty">float?</span> | Net ağırlık (paket)<span class="en">Net weight (packet)</span> |
| 14 | `PACKUINFO2`<span class="ty">float?</span> | Bürüt ağırlık (paket)<span class="en">Gross weight (packet)</span> |
| 15 | `PACKUINFO3`<span class="ty">float?</span> | Net hacim (paket)<span class="en">Net volume (packet)</span> |
| 16 | `PACKUINFO4`<span class="ty">float?</span> | Bürüt hacim (paket)<span class="en">Gross volume (packet)</span> |
| 17 | `PACKUINFO5`<span class="ty">float?</span> |  |
| 18 | `PACKUINFO6`<span class="ty">float?</span> |  |
| 19 | `PACKUINFO7`<span class="ty">float?</span> |  |
| 20 | `PACKUINFO8`<span class="ty">float?</span> |  |
| 21 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 22 | `FILLEDRATE`<span class="ty">float?</span> | Paket doluluk oranı<span class="en">Filled rate (packet)</span> |
| 23 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PACKAGEFCLN_I1 | evet | `LOGICALREF` |
