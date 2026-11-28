---
hide:
  - navigation
---

# EBOOKDETAILDOC

<p class="lede">e-Defter belge detayları<span class="en">e-Ledger document details</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EBOOKDETAILDOC</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `EMFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 3 | `DOCUMENTTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 4 | `EXPLAIN`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Explanation</span> |
| 5 | `DOCUMENTNR`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 6 | `DOCUMENTDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 7 | `PAYTYPE`<span class="ty">varchar(51)?</span> |  |
| 8 | `UNDOCUMENTED`<span class="ty">smallint?</span> |  |
| 9 | `NOPAYMENT`<span class="ty">smallint?</span> |  |
| 10 | `EMFLINEREF`<span class="ty">int?</span> | Muhasebe fişi satırı referansı<span class="en">Accounting voucher line reference</span> |
| 11 | `MODULENR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 12 | `SOURCEFREF`<span class="ty">int?</span> | Kaynak fiş referansı<span class="en">Source slip reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EBOOKDETAILDOC_I1 | evet | `LOGICALREF` |
| I021_06_EBOOKDETAILDOC_I2 |  | `EMFICHEREF` |
| I021_06_EBOOKDETAILDOC_I3 |  | `EMFLINEREF` |
| I021_06_EBOOKDETAILDOC_I4 |  | `MODULENR`, `SOURCEFREF` |
| I021_06_EBOOKDETAILDOC_I5 | evet | `EMFICHEREF`, `EMFLINEREF`, `MODULENR`, `SOURCEFREF` |
| I021_06_EBOOKDETAILDOC_I99 |  | `EMFLINEREF` · INCLUDE `LOGICALREF`, `MODULENR`, `EXPLAIN`, `NOPAYMENT`, `PAYTYPE`, `SOURCEFREF`, `UNDOCUMENTED`, `DOCUMENTDATE`, `DOCUMENTNR`, `DOCUMENTTYPE`, `EMFICHEREF` |
