---
hide:
  - navigation
---

# ACCDISTTEMPLN

<p class="lede">Muhasebe dağıtım şablonu satırları<span class="en">Accounting distribution template lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ACCDISTTEMPLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DISTTEMPREF`<span class="ty">int?</span> | Dağıtım şablonu referansı<span class="en">Distribution template reference</span> |
| 3 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 4 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 5 | `DISTFACT`<span class="ty">float?</span> | Dağıtım katsayısı<span class="en">Distribution factor</span> |
| 6 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 7 | `LINEEXP`<span class="ty">varchar(101)?</span> | Satır açıklaması<span class="en">Line description</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ACCDISTTEMPLN_I1 | evet | `LOGICALREF` |
