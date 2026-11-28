---
hide:
  - navigation
---

# RELATEDDOCS

<p class="lede">Akreditif ilgili belgeleri<span class="en">Letter of credit related documents</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_RELATEDDOCS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DOCCODE`<span class="ty">varchar(11)?</span> | Belge kodu<span class="en">Document code</span> |
| 3 | `DOCDEF`<span class="ty">varchar(51)?</span> | Belge açıklaması<span class="en">Document description</span> |
| 4 | `CRELETTERREF`<span class="ty">int?</span> | Akreditif referansı<span class="en">Letter of credit reference</span> |
| 5 | `ORIGINALCNT`<span class="ty">smallint?</span> |  |
| 6 | `COPYCNT`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_RELATEDDOCS_I1 | evet | `LOGICALREF` |
