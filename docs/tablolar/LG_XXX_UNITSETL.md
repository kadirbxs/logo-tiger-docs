---
hide:
  - navigation
---

# UNITSETL

<p class="lede">Birimler<span class="en">Units</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_UNITSETL</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>23</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(11)?</span> | Birim kodu<span class="en">Unit code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Birim açıklaması<span class="en">Unit description</span> |
| 4 | `UNITSETREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 5 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 6 | `MAINUNIT`<span class="ty">smallint?</span> | Ana birim<span class="en">Main unit</span> |
| 7 | `CONVFACT1`<span class="ty">float?</span> | Çevrim katsayısı 1<span class="en">Conversion factor 1</span> |
| 8 | `CONVFACT2`<span class="ty">float?</span> | Çevrim katsayısı 2<span class="en">Conversion factor 2</span> |
| 9 | `WIDTH`<span class="ty">float?</span> | Genişlik<span class="en">Width</span> |
| 10 | `LENGTH`<span class="ty">float?</span> | Uzunluk<span class="en">Length</span> |
| 11 | `HEIGHT`<span class="ty">float?</span> | Yükseklik<span class="en">Height</span> |
| 12 | `AREA`<span class="ty">float?</span> | Alan<span class="en">Area</span> |
| 13 | `VOLUME_`<span class="ty">float?</span> | Hacim<span class="en">Volume</span> |
| 14 | `WEIGHT`<span class="ty">float?</span> | Ağırlık<span class="en">Weight</span> |
| 15 | `WIDTHREF`<span class="ty">int?</span> | Genişlik birimi referansı<span class="en">Width unit reference</span> |
| 16 | `LENGTHREF`<span class="ty">int?</span> | Uzunluk birimi referansı<span class="en">Length unit reference</span> |
| 17 | `HEIGHTREF`<span class="ty">int?</span> | Yükseklik birimi referansı<span class="en">Height unit reference</span> |
| 18 | `AREAREF`<span class="ty">int?</span> | Alan birim referansı<span class="en">Area unit reference</span> |
| 19 | `VOLUMEREF`<span class="ty">int?</span> | Hacim birimi referansı<span class="en">Volume unit reference</span> |
| 20 | `WEIGHTREF`<span class="ty">int?</span> | Ağırlık birimi referansı<span class="en">Weight unit reference</span> |
| 21 | `DIVUNIT`<span class="ty">smallint?</span> | Bölünebilir<span class="en">Divisible</span> |
| 22 | `MEASURECODE`<span class="ty">varchar(51)?</span> |  |
| 23 | `GLOBALCODE`<span class="ty">varchar(11)?</span> | Global kod<span class="en">Global code</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `UNITSETREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |
| `WIDTHREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `LENGTHREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `HEIGHTREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `AREAREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `VOLUMEREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `WEIGHTREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_UNITSETL_I1 | evet | `LOGICALREF` |
| I021_UNITSETL_I2 |  | `CODE` |
| I021_UNITSETL_I3 |  | `NAME` |
| I021_UNITSETL_I4 |  | `UNITSETREF`, `LINENR` |
