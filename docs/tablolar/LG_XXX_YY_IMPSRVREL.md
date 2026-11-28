---
hide:
  - navigation
---

# IMPSRVREL

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_IMPSRVREL</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SRVCRDREF`<span class="ty">int?</span> | Hizmet kartları referansı<span class="en">Service cards reference</span> |
| 3 | `INVOICEREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoices reference</span> |
| 4 | `DISTTYPE`<span class="ty">smallint?</span> | Dağıtım türü<span class="en">Distribution type</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_IMPSRVREL_I1 | evet | `LOGICALREF` |
