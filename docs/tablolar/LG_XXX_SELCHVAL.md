---
hide:
  - navigation
---

# SELCHVAL

<p class="lede">Malzeme özellik atamasında seçilen değerler<span class="en">Selected values of item characteristic assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SELCHVAL</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CHARASGNREF`<span class="ty">int?</span> | Özellik ataması referansı<span class="en">Characteristic assignment reference</span> |
| 3 | `CHARVALREF`<span class="ty">int?</span> | Özellik değeri referansı<span class="en">Characteristic value reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CHARASGNREF` | [CHARASGN](LG_XXX_CHARASGN.md) | `LOGICALREF` |  |
| `CHARVALREF` | [CHARVAL](LG_XXX_CHARVAL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SELCHVAL_I1 | evet | `LOGICALREF` |
| I021_SELCHVAL_I2 | evet | `CHARASGNREF`, `CHARVALREF` |
