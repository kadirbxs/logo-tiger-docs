---
hide:
  - navigation
---

# PARAMASGN

<p class="lede">Üretim emri reçete parametre değerleri<span class="en">Production order BOM parameter values</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PARAMASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BOMPARAMREF`<span class="ty">int?</span> | Ürün reçetesi parametresi referansı<span class="en">Bill of material parameter reference</span> |
| 3 | `PRODORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 4 | `PARAMVAL`<span class="ty">float?</span> | Parametre değeri<span class="en">Parameter value</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `BOMPARAMREF` | [BOMPARAM](LG_XXX_BOMPARAM.md) | `LOGICALREF` |  |
| `PRODORDREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PARAMASGN_I1 | evet | `LOGICALREF` |
| I021_PARAMASGN_I2 | evet | `PRODORDREF`, `BOMPARAMREF` |
