---
hide:
  - navigation
---

# PRDCOST

<p class="lede">Maliyet dönem kapama kayıtları<span class="en">Cost period closing records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PRDCOST</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>36</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRDENDDATE`<span class="ty">datetime?</span> | Periyot kapanış tarihi<span class="en">Period closing date</span> |
| 3 | `PRDENDTIME`<span class="ty">int?</span> | Periyot kapanış saati<span class="en">Period closing time</span> |
| 4 | `PRDCOSTTYPE`<span class="ty">smallint?</span> | Maliyet türü<span class="en">Cost type</span> |
| 5 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 6 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 7 | `INVENCOSTTYPE`<span class="ty">smallint?</span> | Kaynak tipi<span class="en">Resource type</span> |
| 8 | `INVENCOSTGRPNR`<span class="ty">smallint?</span> | Ambar maliyet grubu<span class="en">Warehouse cost group</span> |
| 9 | `INVENCOSTWSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 10 | `STTRANSREF`<span class="ty">int?</span> | Malzeme hareketi referansı<span class="en">Item transaction reference</span> |
| 11 | `TOTAMNT`<span class="ty">float?</span> | Toplam miktar<span class="en">Total quantity</span> |
| 12 | `TOTVAL`<span class="ty">float?</span> | Toplam değer<span class="en">Total value</span> |
| 13 | `TOTCURR`<span class="ty">float?</span> | RD değeri<span class="en">Reporting currency value</span> |
| 14 | `TOTDIFFVAL`<span class="ty">float?</span> | Fiyat farkı miktarı<span class="en">Price difference amount</span> |
| 15 | `TOTDIFFCURR`<span class="ty">float?</span> | RD fiyat farkı tutarı<span class="en">Reporting currency price difference amount</span> |
| 16 | `MAINUNITREF`<span class="ty">int?</span> | Ana birim referansı<span class="en">Main unit reference</span> |
| 17 | `TOTATAXVAL`<span class="ty">float?</span> | Ek vergi toplamı<span class="en">Additional tax total</span> |
| 18 | `TOTATAXCURR`<span class="ty">float?</span> | Ek vergi toplamı (raporlama dövizi)<span class="en">Additional tax total (reporting currency)</span> |
| 19 | `TOTINF`<span class="ty">float?</span> | Toplam enflasyon değeri<span class="en">Total inflation value</span> |
| 20 | `TOTDIFFINF`<span class="ty">float?</span> | Toplam fiyat farkı endeks değeri<span class="en">Total price difference index value</span> |
| 21 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 22 | `TOTDIFFPRICE`<span class="ty">float?</span> |  |
| 23 | `TOTDIFFREPPRICE`<span class="ty">float?</span> |  |
| 24 | `TOTVALUFRS`<span class="ty">float?</span> |  |
| 25 | `TOTCURRUFRS`<span class="ty">float?</span> |  |
| 26 | `TOTINFUFRS`<span class="ty">float?</span> |  |
| 27 | `TOTDIFFVALUFRS`<span class="ty">float?</span> |  |
| 28 | `TOTDIFFCURRUFRS`<span class="ty">float?</span> |  |
| 29 | `TOTDIFFINFUFRS`<span class="ty">float?</span> |  |
| 30 | `TOTADJVALUFRS`<span class="ty">float?</span> |  |
| 31 | `TOTADJCURRUFRS`<span class="ty">float?</span> |  |
| 32 | `TOTADJINFUFRS`<span class="ty">float?</span> |  |
| 33 | `TOTDIFFPRICEUFRS`<span class="ty">float?</span> |  |
| 34 | `TOTDIFFREPPRICEUFRS`<span class="ty">float?</span> |  |
| 35 | `ORGTOTCURR`<span class="ty">float?</span> |  |
| 36 | `ORGTOTVAL`<span class="ty">float?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `INVENCOSTWSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `STTRANSREF` | [STLINE](LG_XXX_YY_STLINE.md) | `LOGICALREF` |  |
| `MAINUNITREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PRDCOST_I1 | evet | `LOGICALREF` |
| I021_06_PRDCOST_I2 |  | `PRDENDDATE`, `PRDCOSTTYPE`, `ITEMREF`, `VARIANTREF`, `INVENCOSTTYPE`, `INVENCOSTGRPNR`, `INVENCOSTWSREF` |
| I021_06_PRDCOST_I3 |  | `PRDENDDATE`, `PRDCOSTTYPE`, `ITEMREF`, `VARIANTREF`, `INVENCOSTTYPE`, `INVENCOSTGRPNR`, `INVENCOSTWSREF`, `STTRANSREF` |
