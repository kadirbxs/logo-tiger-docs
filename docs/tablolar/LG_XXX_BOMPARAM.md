---
hide:
  - navigation
---

# BOMPARAM

<p class="lede">Reçete parametreleri<span class="en">Bill of materials parameters</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_BOMPARAM</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PARAMREF`<span class="ty">int?</span> | Parametre referansı<span class="en">Parameter reference</span> |
| 3 | `BOMMASTERREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of material reference</span> |
| 4 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `PARAMDEFAULT`<span class="ty">float?</span> | Ürün reçetesi sabiti öndeğeri<span class="en">BOM constants default</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PARAMREF` | [FRMPRDPARAM](LG_XXX_FRMPRDPARAM.md) | `LOGICALREF` |  |
| `BOMMASTERREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_BOMPARAM_I1 | evet | `LOGICALREF` |
| I021_BOMPARAM_I2 | evet | `BOMMASTERREF`, `PARAMREF` |
