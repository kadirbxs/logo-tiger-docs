---
hide:
  - navigation
---

# MOLDREQ

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MOLDREQ</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 3 | `MOLDREF`<span class="ty">int?</span> | Kalıp referansı<span class="en">Mold reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MOLDREQ_I1 | evet | `LOGICALREF` |
| I021_MOLDREQ_I2 | evet | `WSREF`, `MOLDREF` |
