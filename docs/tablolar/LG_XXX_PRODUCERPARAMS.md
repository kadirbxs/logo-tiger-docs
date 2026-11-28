---
hide:
  - navigation
---

# PRODUCERPARAMS

<p class="lede">Müstahsil kesinti parametreleri<span class="en">Producer receipt deduction parameters</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PRODUCERPARAMS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>18</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 3 | `DIVNR`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 4 | `WHNR`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 5 | `STOPAJPER1`<span class="ty">float?</span> | Stopaj oranı 1 (%)<span class="en">Withholding tax rate 1 (%)</span> |
| 6 | `STOPAJPER2`<span class="ty">float?</span> | Stopaj oranı 2 (%)<span class="en">Withholding tax rate 2 (%)</span> |
| 7 | `STOPAJPER3`<span class="ty">float?</span> | Stopaj oranı 3 (%)<span class="en">Withholding tax rate 3 (%)</span> |
| 8 | `BORSAPER`<span class="ty">float?</span> | Borsa tescil ücreti oranı (%)<span class="en">Commodity exchange fee rate (%)</span> |
| 9 | `BAGKURPER`<span class="ty">float?</span> | Bağ-Kur oranı (%)<span class="en">Bag-Kur rate (%)</span> |
| 10 | `KOMISYONPER`<span class="ty">float?</span> | Komisyon oranı (%)<span class="en">Commission rate (%)</span> |
| 11 | `KOMKDVPER`<span class="ty">float?</span> | Komisyon KDV oranı (%)<span class="en">Commission VAT rate (%)</span> |
| 12 | `SSDFPER`<span class="ty">float?</span> | SSDF oranı (%)<span class="en">SSDF rate (%)</span> |
| 13 | `EK1PER`<span class="ty">float?</span> | Ek 1 oranı (%)<span class="en">Additional 1 rate (%)</span> |
| 14 | `EK2PER`<span class="ty">float?</span> | Ek 2 oranı (%)<span class="en">Additional 2 rate (%)</span> |
| 15 | `EK3PER`<span class="ty">float?</span> | Ek 3 oranı (%)<span class="en">Additional 3 rate (%)</span> |
| 16 | `EK4PER`<span class="ty">float?</span> | Ek 4 oranı (%)<span class="en">Additional 4 rate (%)</span> |
| 17 | `EK5PER`<span class="ty">float?</span> | Ek 5 oranı (%)<span class="en">Additional 5 rate (%)</span> |
| 18 | `BORSAMAXVALUE`<span class="ty">float?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PRODUCERPARAMS_I1 | evet | `LOGICALREF` |
