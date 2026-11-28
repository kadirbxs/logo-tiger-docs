---
hide:
  - navigation
---

# SRVTOT

<p class="lede">Hizmet aylık toplamları<span class="en">Monthly service totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_SRVTOT</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Hizmet kartı referansı<span class="en">Service card reference</span> |
| 3 | `INVENNO`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 4 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 5 | `TOTALS_AMOUNT`<span class="ty">float?</span> | Alınan / verilen hizmet miktarı<span class="en">Purchased / sold service quantity</span> |
| 6 | `TOTALS_CASHAMNT`<span class="ty">float?</span> | Toplam (TRL)<span class="en">Total (TRL)</span> |
| 7 | `TOTALS_CURRAMNT`<span class="ty">float?</span> | Toplam (RD)<span class="en">Total (rd)</span> |
| 8 | `TOTALS_VATAMNT`<span class="ty">float?</span> | KDV tutarı<span class="en">VAT amount</span> |
| 9 | `TOTALS_DISCAMNT`<span class="ty">float?</span> | İndirim tutarı<span class="en">Discount amount</span> |
| 10 | `TOTALS_RETAMNT`<span class="ty">float?</span> | İade tutarı<span class="en">Return amount</span> |
| 11 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [SRVCARD](LG_XXX_SRVCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_SRVTOT_I1 | evet | `LOGICALREF` |
| I021_06_SRVTOT_I2 | evet | `CARDREF`, `INVENNO`, `MONTH_`, `TOTALS_VATAMNT` |
