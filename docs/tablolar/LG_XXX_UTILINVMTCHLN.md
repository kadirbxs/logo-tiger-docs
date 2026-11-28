---
hide:
  - navigation
---

# UTILINVMTCHLN

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_UTILINVMTCHLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LINETYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 3 | `UIMTCHTBLREF`<span class="ty">int?</span> |  |
| 4 | `SERVICEREF`<span class="ty">int?</span> |  |
| 5 | `SERVICENO`<span class="ty">varchar(25)?</span> |  |
| 6 | `TAXRATE`<span class="ty">float?</span> | Vergi oranı<span class="en">Tax rate</span> |
| 7 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 8 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_UTILINVMTCHLN_I1 | evet | `LOGICALREF` |
