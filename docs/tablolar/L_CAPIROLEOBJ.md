---
hide:
  - navigation
---

# L_CAPIROLEOBJ

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIROLEOBJ</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ROLENR`<span class="ty">smallint?</span> | Rol numarası<span class="en">Role number</span> |
| 3 | `OBJTYP`<span class="ty">smallint?</span> | Nesne türü<span class="en">Object type</span> |
| 4 | `APPID`<span class="ty">smallint?</span> |  |
| 5 | `MDLID`<span class="ty">smallint?</span> |  |
| 6 | `OBJID`<span class="ty">int?</span> | Nesne numarası<span class="en">Object ID</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIROLEOBJ_I1 | evet | `LOGICALREF` |
| CAPIROLEOBJ_I2 |  | `ROLENR`, `OBJID` |
