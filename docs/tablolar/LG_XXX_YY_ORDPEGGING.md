---
hide:
  - navigation
---

# ORDPEGGING

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ORDPEGGING</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>25</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PURORDLNREF`<span class="ty">int?</span> | Verilen sipariş satır referansı<span class="en">Purchase order line reference</span> |
| 3 | `PURORDFREF`<span class="ty">int?</span> | Verilen sipariş fiş referansı<span class="en">Purchase order slip reference</span> |
| 4 | `PARENTTYPE`<span class="ty">smallint?</span> | Talep/Kaynak türü<span class="en">Demand/Resource type</span> |
| 5 | `PARENTREF`<span class="ty">int?</span> | Alınan sipariş referansı<span class="en">Sales order reference</span> |
| 6 | `ITEMALTER`<span class="ty">smallint?</span> | Alternatif malzeme kullanımı<span class="en">Alternative material usage</span> |
| 7 | `ITEMREF`<span class="ty">int?</span> | Alternatif malzeme referansı<span class="en">Alternative material reference</span> |
| 8 | `UNITREF`<span class="ty">int?</span> | Alternatif birim referansı<span class="en">Alternative unit reference</span> |
| 9 | `MAINITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Material reference</span> |
| 10 | `MAINUNITREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 11 | `MEETAMNT`<span class="ty">float?</span> | Karşılanan miktar<span class="en">Fulfilled quantity</span> |
| 12 | `MAINMEETAMNT`<span class="ty">float?</span> | İlişkili miktar<span class="en">Related quantity</span> |
| 13 | `SUPPLIERREF`<span class="ty">int?</span> | Verilen sipariş cari hesap referansı<span class="en">Purchase order AR/AP reference</span> |
| 14 | `CUSTREF`<span class="ty">int?</span> | Alınan sipariş cari hesap referansı<span class="en">Sales order AR/AP reference</span> |
| 15 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 16 | `DETLINE`<span class="ty">smallint?</span> | Detay satırı<span class="en">Detail line</span> |
| 17 | `PREVLINEREF`<span class="ty">int?</span> |  |
| 18 | `PREVLINENO`<span class="ty">smallint?</span> | Üst malzeme sınıfı satır numarası<span class="en">Parent material class line number</span> |
| 19 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 20 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 21 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 22 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 23 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 24 | `MAINVARIANTREF`<span class="ty">int?</span> | Ana varyant referansı<span class="en">Main variant reference</span> |
| 25 | `SALEORDFREF`<span class="ty">int?</span> | Satış siparişi fişi referansı<span class="en">Sales order slip reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ORDPEGGING_I1 | evet | `LOGICALREF` |
| I021_06_ORDPEGGING_I2 |  | `PARENTTYPE`, `PARENTREF` |
| I021_06_ORDPEGGING_I3 |  | `PURORDLNREF` |
