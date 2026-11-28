---
hide:
  - navigation
---

# QCTRANSFERPARAM

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_QCTRANSFERPARAM</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DIVNR`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 3 | `FACTNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 4 | `WHNR`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 5 | `DESTWHNR`<span class="ty">smallint?</span> | Hedef ambar numarası<span class="en">Target warehouse number</span> |
| 6 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 7 | `QCRESULTTYPE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_QCTRANSFERPARAM_I1 | evet | `LOGICALREF` |
