---
hide:
  - navigation
---

# L_CAPIROLETASK

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIROLETASK</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ROLENR`<span class="ty">smallint?</span> | Rol numarası<span class="en">Role number</span> |
| 3 | `TASKID`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIROLETASK_I1 | evet | `LOGICALREF` |
| CAPIROLETASK_I2 |  | `ROLENR`, `TASKID` |
