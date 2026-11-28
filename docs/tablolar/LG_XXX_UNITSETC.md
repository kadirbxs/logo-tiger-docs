---
hide:
  - navigation
---

# UNITSETC

<p class="lede">Birim seti çevrim katsayıları<span class="en">Unit set conversion factors</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_UNITSETC</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PARENTUSREF`<span class="ty">int?</span> | Ana birim seti referansı<span class="en">Parent unit set reference</span> |
| 3 | `CHILDUSREF`<span class="ty">int?</span> | Alt birim seti referansı<span class="en">Child unit set reference</span> |
| 4 | `CONVFACT1`<span class="ty">float?</span> | Çevrim katsayısı 1<span class="en">Conversion factor 1</span> |
| 5 | `CONVFACT2`<span class="ty">float?</span> | Çevrim katsayısı 2<span class="en">Conversion factor 2</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PARENTUSREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |
| `CHILDUSREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_UNITSETC_I1 | evet | `LOGICALREF` |
| I021_UNITSETC_I2 | evet | `PARENTUSREF`, `CHILDUSREF` |
