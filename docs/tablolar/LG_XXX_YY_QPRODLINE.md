---
hide:
  - navigation
---

# QPRODLINE

<p class="lede">Hızlı üretim fişi satırları<span class="en">Quick production slip lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_QPRODLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>27</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STCREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 3 | `AMNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 4 | `PRICE`<span class="ty">float?</span> |  |
| 5 | `PERC`<span class="ty">float?</span> | Yüzde<span class="en">Percentage</span> |
| 6 | `MAINCREF`<span class="ty">int?</span> |  |
| 7 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 8 | `LOSTFACTOR`<span class="ty">float?</span> | Fire faktörü<span class="en">Scrap factor</span> |
| 9 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 10 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 11 | `CARDTYPE`<span class="ty">smallint?</span> |  |
| 12 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 13 | `QPROFCREF`<span class="ty">int?</span> |  |
| 14 | `VRNTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 15 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 16 | `COMPTYPE`<span class="ty">smallint?</span> |  |
| 17 | `ALTITEMUSE`<span class="ty">smallint?</span> | Alternatif malzeme kullanımı<span class="en">Alternative material usage</span> |
| 18 | `UINFO1`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 19 | `UINFO2`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 20 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 21 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 22 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 23 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 24 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 25 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 26 | `GROSSUINFO1`<span class="ty">float?</span> | Brüt çevrim katsayısı 1<span class="en">Gross conversion factor 1</span> |
| 27 | `GROSSUINFO2`<span class="ty">float?</span> | Brüt çevrim katsayısı 2<span class="en">Gross conversion factor 2</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_QPRODLINE_I1 | evet | `LOGICALREF` |
| I021_06_QPRODLINE_I2 |  | `MAINCREF`, `LINENO_` |
| I021_06_QPRODLINE_I3 |  | `STCREF` |
| I021_06_QPRODLINE_I4 |  | `QPROFCREF`, `LINENO_` |
