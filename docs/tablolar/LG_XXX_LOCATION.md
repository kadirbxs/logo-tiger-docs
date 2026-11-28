---
hide:
  - navigation
---

# LOCATION

<p class="lede">Stok yerleri<span class="en">Stock locations</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_LOCATION</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>22</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INVENNR`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 3 | `CODE`<span class="ty">varchar(101)?</span> | Stok yeri kodu<span class="en">Location code</span> |
| 4 | `NAME`<span class="ty">varchar(101)?</span> | Stok yeri açıklaması<span class="en">Location description</span> |
| 5 | `WIDTH`<span class="ty">float?</span> | Raf genişliği<span class="en">Shelf width</span> |
| 6 | `LENGTH`<span class="ty">float?</span> | Raf uzunluğu<span class="en">Shelf length</span> |
| 7 | `HEIGHT`<span class="ty">float?</span> | Raf yüksekliği<span class="en">Shelf height</span> |
| 8 | `WIDTHREF`<span class="ty">int?</span> | Genişlik birimi referansı<span class="en">Width unit reference</span> |
| 9 | `LENGTHREF`<span class="ty">int?</span> | Uzunluk birimi referansı<span class="en">Length unit reference</span> |
| 10 | `HEIGHTREF`<span class="ty">int?</span> | Yükseklik birimi referansı<span class="en">Height unit reference</span> |
| 11 | `MINLEVEL`<span class="ty">float?</span> | Raf asgari seviyesi<span class="en">Minimum level of shelf</span> |
| 12 | `MAXLEVEL`<span class="ty">float?</span> | Azami seviye (raf)<span class="en">Maximum level of shelf</span> |
| 13 | `SHELFTYPE`<span class="ty">smallint?</span> | Raf türü sınıfları<span class="en">Classes of shelf types</span> |
| 14 | `CONTENTTYPE`<span class="ty">smallint?</span> | Raf içerik (satır) türü<span class="en">Type of shelf contents</span> |
| 15 | `PRIORITY`<span class="ty">smallint?</span> | Aynı türden malzemeler için öncelik<span class="en">Priority for the same type of items</span> |
| 16 | `USETREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 17 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 18 | `ISEUROPALETTE`<span class="ty">smallint?</span> | Raf içeriği EUROPALETTE<span class="en">Is shelf content EUROPALETTE</span> |
| 19 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 20 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 21 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 22 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WIDTHREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `LENGTHREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `HEIGHTREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `USETREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_LOCATION_I1 | evet | `LOGICALREF` |
| I021_LOCATION_I2 | evet | `INVENNR`, `CODE` |
| I021_LOCATION_I3 |  | `INVENNR`, `NAME` |
| I021_LOCATION_I4 |  | `INVENNR`, `CODE`, `NAME` |
