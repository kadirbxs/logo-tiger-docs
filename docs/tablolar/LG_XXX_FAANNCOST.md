---
hide:
  - navigation
---

# FAANNCOST

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FAANNCOST</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 3 | `DT`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 4 | `ANNVAL`<span class="ty">float?</span> | Yıllık maliyet<span class="en">Annual cost</span> |
| 5 | `ROFMVAL`<span class="ty">float?</span> | ROFM |
| 6 | `TABLETY`<span class="ty">smallint?</span> | Tablo türü<span class="en">Table type</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FAANNCOST_I1 | evet | `LOGICALREF` |
| I021_FAANNCOST_I2 |  | `FREGREF`, `DT` |
