---
hide:
  - navigation
---

# STCOMPLN

<p class="lede">Karma koli satırları<span class="en">Mixed parcel lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_STCOMPLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>27</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STCREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 3 | `AMNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 4 | `PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 5 | `PERC`<span class="ty">float?</span> | Yüzde<span class="en">Percentage</span> |
| 6 | `MAINCREF`<span class="ty">int?</span> | Karma koli kartı<span class="en">Mixed case card reference</span> |
| 7 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 8 | `LOSTFACTOR`<span class="ty">float?</span> | Fire faktörü<span class="en">Scrap rate</span> |
| 9 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 10 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 11 | `CARDTYPE`<span class="ty">smallint?</span> | Kart türü<span class="en">Card type</span> |
| 12 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 13 | `QPROFCREF`<span class="ty">int?</span> |  |
| 14 | `VRNTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 15 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 16 | `COMPTYPE`<span class="ty">smallint?</span> |  |
| 17 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 18 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 19 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 20 | `GROSSUINFO2`<span class="ty">float?</span> | Brüt çevrim katsayısı 2<span class="en">Gross conversion factor 2</span> |
| 21 | `GROSSUINFO1`<span class="ty">float?</span> | Brüt çevrim katsayısı 1<span class="en">Gross conversion factor 1</span> |
| 22 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 23 | `UINFO1`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 24 | `ALTITEMUSE`<span class="ty">smallint?</span> | Alternatif malzeme kullanımı<span class="en">Alternative material usage</span> |
| 25 | `UINFO2`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 26 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 27 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `STCREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `MAINCREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_STCOMPLN_I1 | evet | `LOGICALREF` |
| I021_STCOMPLN_I2 |  | `MAINCREF`, `LINENO_` |
| I021_STCOMPLN_I3 |  | `STCREF` |
