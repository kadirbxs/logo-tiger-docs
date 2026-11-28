---
hide:
  - navigation
---

# MBLINFOGROUP

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MBLINFOGROUP</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `GROUPID`<span class="ty">varchar(51)?</span> |  |
| 7 | `MBLTYPE`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MBLINFOGROUP_I1 | evet | `LOGICALREF` |
| I021_MBLINFOGROUP_I2 | evet | `CODE`, `MBLTYPE` |
