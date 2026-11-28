---
hide:
  - navigation
---

# CLBRANCHPAYPLANS

<p class="lede">Cari hesap işyeri bazında ödeme planları<span class="en">Account payment plans by branch</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CLBRANCHPAYPLANS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>18</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CLCARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 3 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 4 | `PAYPREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 5 | `PROJREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 6 | `FCTYPE10`<span class="ty">smallint?</span> |  |
| 7 | `FCTYPE9`<span class="ty">smallint?</span> |  |
| 8 | `FCTYPE8`<span class="ty">smallint?</span> |  |
| 9 | `FCTYPE13`<span class="ty">smallint?</span> |  |
| 10 | `FCTYPE12`<span class="ty">smallint?</span> |  |
| 11 | `FCTYPE11`<span class="ty">smallint?</span> |  |
| 12 | `FCTYPE7`<span class="ty">smallint?</span> |  |
| 13 | `FCTYPE3`<span class="ty">smallint?</span> |  |
| 14 | `FCTYPE2`<span class="ty">smallint?</span> |  |
| 15 | `FCTYPE1`<span class="ty">smallint?</span> |  |
| 16 | `FCTYPE6`<span class="ty">smallint?</span> |  |
| 17 | `FCTYPE5`<span class="ty">smallint?</span> |  |
| 18 | `FCTYPE4`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CLBRANCHPAYPLANS_I1 | evet | `LOGICALREF` |
