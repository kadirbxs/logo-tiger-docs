---
hide:
  - navigation
---

# ITMUNITA

<p class="lede">Malzeme birim atamaları<span class="en">Item unit assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ITMUNITA</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>40</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `UNITLINEREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 5 | `BARCODE`<span class="ty">varchar(101)?</span> | Barkod<span class="en">Barcode</span> |
| 6 | `MTRLCLAS`<span class="ty">smallint?</span> | Malzeme yönetiminde kullanılır<span class="en">Used in material management</span> |
| 7 | `PURCHCLAS`<span class="ty">smallint?</span> | Satınalmada kullanılır<span class="en">Used in purchasing</span> |
| 8 | `SALESCLAS`<span class="ty">smallint?</span> | Satış ve dağıtımda kullanılır<span class="en">Used in sales and distribution</span> |
| 9 | `MTRLPRIORITY`<span class="ty">smallint?</span> | Malzeme yönetimi önceliği<span class="en">Material management priority</span> |
| 10 | `PURCHPRIORTY`<span class="ty">smallint?</span> | Satınalma önceliği<span class="en">Purchasing priority</span> |
| 11 | `SALESPRIORITY`<span class="ty">smallint?</span> | Satış dağıtım önceliği<span class="en">Sales / distribution priority</span> |
| 12 | `WIDTH`<span class="ty">float?</span> | Genişlik<span class="en">Width</span> |
| 13 | `LENGTH`<span class="ty">float?</span> | Uzunluk<span class="en">Length</span> |
| 14 | `HEIGHT`<span class="ty">float?</span> | Yükseklik<span class="en">Height</span> |
| 15 | `AREA`<span class="ty">float?</span> | Alan<span class="en">Area</span> |
| 16 | `VOLUME_`<span class="ty">float?</span> | Hacim<span class="en">Volume</span> |
| 17 | `WEIGHT`<span class="ty">float?</span> | Ağırlık<span class="en">Weight</span> |
| 18 | `WIDTHREF`<span class="ty">int?</span> | Genişlik birimi referansı<span class="en">Width unit reference</span> |
| 19 | `LENGTHREF`<span class="ty">int?</span> | Uzunluk birimi referansı<span class="en">Length unit reference</span> |
| 20 | `HEIGHTREF`<span class="ty">int?</span> | Yükseklik birimi referansı<span class="en">Height unit reference</span> |
| 21 | `AREAREF`<span class="ty">int?</span> | Alan birim referansı<span class="en">Area unit reference</span> |
| 22 | `VOLUMEREF`<span class="ty">int?</span> | Hacim birimi referansı<span class="en">Volume unit reference</span> |
| 23 | `WEIGHTREF`<span class="ty">int?</span> | Ağırlık birimi referansı<span class="en">Weight unit reference</span> |
| 24 | `GROSSVOLUME`<span class="ty">float?</span> | Bürüt hacim<span class="en">Gross volume</span> |
| 25 | `GROSSWEIGHT`<span class="ty">float?</span> | Bürüt ağırlık<span class="en">Gross weight</span> |
| 26 | `GROSSVOLREF`<span class="ty">int?</span> | Bürüt hacim birim referansı<span class="en">Gross volume unit reference</span> |
| 27 | `GROSSWGHTREF`<span class="ty">int?</span> | Bürüt ağırlık birim referansı<span class="en">Gross weight unit reference</span> |
| 28 | `CONVFACT1`<span class="ty">float?</span> | Çevrim katsayısı 1<span class="en">Conversion factor 1</span> |
| 29 | `CONVFACT2`<span class="ty">float?</span> | Çevrim katsayısı 2<span class="en">Conversion factor 2</span> |
| 30 | `EXTACCESSFLAGS`<span class="ty">int?</span> | Dış ortam erişim seçenekleri (e-iş, satış noktası)<span class="en">External access options (e-business, point of sale)</span> |
| 31 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 32 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 33 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 34 | `BARCODE2`<span class="ty">varchar(101)?</span> | Barkod 2<span class="en">Barcode 2</span> |
| 35 | `BARCODE3`<span class="ty">varchar(101)?</span> | Barkod 3<span class="en">Barcode 3</span> |
| 36 | `WBARCODE`<span class="ty">varchar(101)?</span> |  |
| 37 | `WBARCODESHIFT`<span class="ty">smallint?</span> |  |
| 38 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 39 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 40 | `FORMULA`<span class="ty">varchar(251)?</span> | Formül<span class="en">Formula</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UNITLINEREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `WIDTHREF` | [ITMUNITA](LG_XXX_ITMUNITA.md) | `LOGICALREF` |  |
| `LENGTHREF` | [ITMUNITA](LG_XXX_ITMUNITA.md) | `LOGICALREF` |  |
| `HEIGHTREF` | [ITMUNITA](LG_XXX_ITMUNITA.md) | `LOGICALREF` |  |
| `AREAREF` | [ITMUNITA](LG_XXX_ITMUNITA.md) | `LOGICALREF` |  |
| `WEIGHTREF` | [ITMUNITA](LG_XXX_ITMUNITA.md) | `LOGICALREF` |  |
| `GROSSWGHTREF` | [ITMUNITA](LG_XXX_ITMUNITA.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ITMUNITA_I1 | evet | `LOGICALREF` |
| I021_ITMUNITA_I2 |  | `ITEMREF`, `VARIANTREF`, `LINENR` |
| I021_ITMUNITA_I3 |  | `BARCODE` |
| I021_ITMUNITA_I4 | evet | `ITEMREF`, `VARIANTREF`, `UNITLINEREF` |
| I021_ITMUNITA_I5 |  | `UNITLINEREF` |
| I021_ITMUNITA_I6 |  | `GLOBALID` |
