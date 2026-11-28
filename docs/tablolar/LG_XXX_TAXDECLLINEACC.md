---
hide:
  - navigation
---

# TAXDECLLINEACC

<p class="lede">Vergi beyannamesi satırı hesap bağlantıları<span class="en">Tax declaration line account links</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_TAXDECLLINEACC</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TAXDECLHDREF`<span class="ty">int?</span> | Beyanname referansı<span class="en">Tax declaration reference</span> |
| 3 | `TAXDECLLNREF`<span class="ty">int?</span> | Beyanname satırı referansı<span class="en">Tax declaration line reference</span> |
| 4 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 5 | `FIELDNR`<span class="ty">smallint?</span> | Alan numarası<span class="en">Field number</span> |
| 6 | `ISSUBACC`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_TAXDECLLINEACC_I1 | evet | `LOGICALREF` |
