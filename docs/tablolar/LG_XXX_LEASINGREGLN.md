---
hide:
  - navigation
---

# LEASINGREGLN

<p class="lede">Kiralama kayıt satırları<span class="en">Leasing record lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_LEASINGREGLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LEASINGREGREF`<span class="ty">int?</span> | Leasing kaydı referansı<span class="en">Leasing record reference</span> |
| 3 | `FIXASSETREF`<span class="ty">int?</span> | Sabit kıymet referansı<span class="en">Fixed asset reference</span> |
| 4 | `AMOUNT`<span class="ty">float?</span> |  |
| 5 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 6 | `DESCRIPTION`<span class="ty">varchar(121)?</span> | Açıklama<span class="en">Description</span> |
| 7 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_LEASINGREGLN_I1 | evet | `LOGICALREF` |
| I021_LEASINGREGLN_I2 |  | `LEASINGREGREF` |
| I021_LEASINGREGLN_I3 |  | `FIXASSETREF` |
