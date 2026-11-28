---
hide:
  - navigation
---

# DEMANDPEGGING

<p class="lede">Talep karşılama bağlantıları<span class="en">Demand fulfilment links</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DEMANDPEGGING</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>33</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DEMANDLINEREF`<span class="ty">int?</span> | Talep satırı referansı<span class="en">Demand line reference</span> |
| 3 | `DEMANDFICHEREF`<span class="ty">int?</span> | Talep fişi referansı<span class="en">Demand slip reference</span> |
| 4 | `PARENTTYPE`<span class="ty">smallint?</span> | Talep/Kaynak türü<span class="en">Demand/Resource type</span> |
| 5 | `PARENTREF`<span class="ty">int?</span> | Üst kayıt referansı<span class="en">Parent record reference</span> |
| 6 | `CHILDTYPE`<span class="ty">smallint?</span> | Talep karşılama türü<span class="en">Demand delivery type</span> |
| 7 | `CHILDREF`<span class="ty">int?</span> | Alt kayıt referansı<span class="en">Child record reference</span> |
| 8 | `ITEMALTER`<span class="ty">smallint?</span> | Alternatif malzeme temini<span class="en">Alternative material procurement</span> |
| 9 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 10 | `UNITREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 11 | `MAINITEMREF`<span class="ty">int?</span> | Ana malzeme referansı<span class="en">Main item reference</span> |
| 12 | `MAINUNITREF`<span class="ty">int?</span> | Ana birim referansı<span class="en">Main unit reference</span> |
| 13 | `MEETAMNT`<span class="ty">float?</span> | Karşılanan miktar<span class="en">Fulfilled quantity</span> |
| 14 | `MAINMEETAMNT`<span class="ty">float?</span> | Sevkedilen ana malzeme miktarı<span class="en">Delivered main material quantity</span> |
| 15 | `ORDPERIOD`<span class="ty">int?</span> | Periyot numarası<span class="en">Period number</span> |
| 16 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 17 | `BOMMASTERREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of materials reference</span> |
| 18 | `BOMREVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |
| 19 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 20 | `DETLINE`<span class="ty">smallint?</span> | Detay satırı<span class="en">Detail line</span> |
| 21 | `PREVLINEREF`<span class="ty">int?</span> |  |
| 22 | `PREVLINENO`<span class="ty">smallint?</span> | Üst malzeme sınıfı satır numarası<span class="en">Parent material class line number</span> |
| 23 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 24 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 25 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 26 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 27 | `PAYPLANREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 28 | `PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 29 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 30 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 31 | `MAINVARIANTREF`<span class="ty">int?</span> | Ana varyant referansı<span class="en">Main variant reference</span> |
| 32 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 33 | `BOMTYPE`<span class="ty">smallint?</span> | Ürün reçetesi türü<span class="en">Bill of materials type</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `DEMANDLINEREF` | [DEMANDLINE](LG_XXX_YY_DEMANDLINE.md) | `LOGICALREF` |  |
| `DEMANDFICHEREF` | [DEMANDFICHE](LG_XXX_YY_DEMANDFICHE.md) | `LOGICALREF` |  |
| `PARENTREF` | [MRPHEAD](LG_XXX_MRPHEAD.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DEMANDPEGGING_I1 | evet | `LOGICALREF` |
| I021_06_DEMANDPEGGING_I2 |  | `PARENTTYPE`, `PARENTREF` |
| I021_06_DEMANDPEGGING_I3 |  | `CHILDTYPE`, `CHILDREF` |
| I021_06_DEMANDPEGGING_I4 |  | `DEMANDLINEREF`, `CHILDTYPE` |
| I021_06_DEMANDPEGGING_I5 |  | `LINETYPE`, `DEMANDFICHEREF` |
| I021_06_DEMANDPEGGING_I6 |  | `BOMREVREF` |
