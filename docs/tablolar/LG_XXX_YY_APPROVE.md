---
hide:
  - navigation
---

# APPROVE

<p class="lede">Modül ve işyeri bazında onay tarihleri<span class="en">Approval dates by module and branch</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_APPROVE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BRANCHNR`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 3 | `MODNR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 4 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 5 | `USERTYPE`<span class="ty">smallint?</span> |  |
| 6 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_APPROVE_I1 | evet | `LOGICALREF` |
| I021_06_APPROVE_I2 |  | `BRANCHNR`, `MODNR` |
| I021_06_APPROVE_I3 |  | `MODNR`, `APPROVEDATE` |
