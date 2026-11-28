---
hide:
  - navigation
---

# DISTORDLINE

<p class="lede">Dağıtım emri satırları<span class="en">Distribution order lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DISTORDLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>70</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DISTORDERREF`<span class="ty">int?</span> | Dağıtım emri referansı<span class="en">Distribution order reference</span> |
| 3 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 4 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 5 | `ORDFICHEREF`<span class="ty">int?</span> | Sipariş fişi referansı<span class="en">Order voucher reference</span> |
| 6 | `ORDLINEREF`<span class="ty">int?</span> | Sipariş fiş satırı referansı<span class="en">Order voucher line reference</span> |
| 7 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Customer account reference</span> |
| 8 | `SALESMAN`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 9 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 10 | `DUEDATE`<span class="ty">datetime?</span> | Sevkiyat tarihi<span class="en">Shipment date</span> |
| 11 | `ORDERAMOUNT`<span class="ty">float?</span> | Sipariş satırında kalan miktar<span class="en">Remaining amount on order line</span> |
| 12 | `SHIPAMOUNT`<span class="ty">float?</span> | Sevkiyat miktarı<span class="en">Shipment amount</span> |
| 13 | `REMAMOUNT`<span class="ty">float?</span> | Dağıtım kalan miktar<span class="en">Remaining amount of distribution</span> |
| 14 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 15 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 16 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 17 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 18 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 19 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 20 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 21 | `FACTORY`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 22 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 23 | `RISKSTATUS`<span class="ty">smallint?</span> | Risk durumu<span class="en">Risk status</span> |
| 24 | `CAMPAIGNREFS1`<span class="ty">int?</span> | Kampanya kartı referansı 1<span class="en">Campaign card reference 1</span> |
| 25 | `CAMPAIGNREFS2`<span class="ty">int?</span> | Kampanya kartı referansı 2<span class="en">Campaign card reference 2</span> |
| 26 | `CAMPAIGNREFS3`<span class="ty">int?</span> | Kampanya kartı referansı 3<span class="en">Campaign card reference 3</span> |
| 27 | `CAMPAIGNREFS4`<span class="ty">int?</span> | Kampanya kartı referansı 4<span class="en">Campaign card reference 4</span> |
| 28 | `CAMPAIGNREFS5`<span class="ty">int?</span> | Kampanya kartı referansı 5<span class="en">Campaign card reference 5</span> |
| 29 | `POINTCAMPREF`<span class="ty">int?</span> | Puan kampanyası referansı<span class="en">Point campaign reference</span> |
| 30 | `ITEMTRACKTYPE`<span class="ty">smallint?</span> | Malzeme izleme tipi<span class="en">Item tracking type</span> |
| 31 | `LOCTRACKING`<span class="ty">smallint?</span> | Stok yeri takibi<span class="en">Location tracking</span> |
| 32 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 33 | `REASONFORNOTSHP`<span class="ty">smallint?</span> | Sevk edilememe nedeni<span class="en">Reason for not shipping</span> |
| 34 | `CMPGLINEREF`<span class="ty">int?</span> | Kampanya satırı referansı<span class="en">Campaign line reference</span> |
| 35 | `DORDSTATUS`<span class="ty">smallint?</span> | Dağıtım emri durumu<span class="en">Distribution order status</span> |
| 36 | `DORDGODATE`<span class="ty">datetime?</span> | Dağıtım emri çıkış tarihi<span class="en">Distribution order departure date</span> |
| 37 | `DORDRETURNDATE`<span class="ty">datetime?</span> | Dağıtım emri dönüş tarihi<span class="en">Distribution order return date</span> |
| 38 | `UINFO1`<span class="ty">float?</span> | Birim çevrim katsayısı 1<span class="en">Unit conversion factor 1</span> |
| 39 | `UINFO2`<span class="ty">float?</span> | Birim çevrim katsayısı 2<span class="en">Unit conversion factor 2</span> |
| 40 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 41 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 42 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 43 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 44 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 45 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 46 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 47 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 48 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 49 | `GROSSUINFO1`<span class="ty">float?</span> | Brüt çevrim katsayısı 1<span class="en">Gross conversion factor 1</span> |
| 50 | `GROSSUINFO2`<span class="ty">float?</span> | Brüt çevrim katsayısı 2<span class="en">Gross conversion factor 2</span> |
| 51 | `ORDLNWITHPAY`<span class="ty">smallint?</span> | Ödemeli sipariş satırı<span class="en">Order line with payment</span> |
| 52 | `POINTCAMPREFS1`<span class="ty">int?</span> | Puan kampanyası referansı 1<span class="en">Point campaign reference 1</span> |
| 53 | `POINTCAMPREFS2`<span class="ty">int?</span> | Puan kampanyası referansı 2<span class="en">Point campaign reference 2</span> |
| 54 | `POINTCAMPREFS3`<span class="ty">int?</span> | Puan kampanyası referansı 3<span class="en">Point campaign reference 3</span> |
| 55 | `POINTCAMPREFS4`<span class="ty">int?</span> | Puan kampanyası referansı 4<span class="en">Point campaign reference 4</span> |
| 56 | `CMPGLINEREFS1`<span class="ty">int?</span> | Ek kampanya satırı referansı 1<span class="en">Additional campaign line reference 1</span> |
| 57 | `CMPGLINEREFS2`<span class="ty">int?</span> | Ek kampanya satırı referansı 2<span class="en">Additional campaign line reference 2</span> |
| 58 | `CMPGLINEREFS3`<span class="ty">int?</span> | Ek kampanya satırı referansı 3<span class="en">Additional campaign line reference 3</span> |
| 59 | `CMPGLINEREFS4`<span class="ty">int?</span> | Ek kampanya satırı referansı 4<span class="en">Additional campaign line reference 4</span> |
| 60 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 61 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 62 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 63 | `PLNSHIPDAY`<span class="ty">smallint?</span> | Planlanan sevk günü<span class="en">Planned shipment day</span> |
| 64 | `PLNSHIPTIME`<span class="ty">int?</span> | Planlanan sevk zamanı<span class="en">Planned shipment time</span> |
| 65 | `ACTSHIPDAY`<span class="ty">smallint?</span> | Gerçekleşen sevk günü<span class="en">Actual shipment day</span> |
| 66 | `ACTSHIPTIME`<span class="ty">int?</span> | Gerçekleşen sevk zamanı<span class="en">Actual shipment time</span> |
| 67 | `DISTANCE`<span class="ty">float?</span> | Mesafe<span class="en">Distance</span> |
| 68 | `PREPSTATUS`<span class="ty">smallint?</span> |  |
| 69 | `DISTROUTELNREF`<span class="ty">int?</span> | Dağıtım rotası satırı referansı<span class="en">Distribution route line reference</span> |
| 70 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `DISTORDERREF` | [DISTORD](LG_XXX_YY_DISTORD.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `ORDFICHEREF` | [ORFICHE](LG_XXX_YY_ORFICHE.md) | `LOGICALREF` |  |
| `ORDLINEREF` | [ORFLINE](LG_XXX_YY_ORFLINE.md) | `LOGICALREF` |  |
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `SALESMAN` | L_SLSMAN | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `CAMPAIGNREFS1` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `CAMPAIGNREFS2` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `CAMPAIGNREFS3` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `CAMPAIGNREFS4` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `CAMPAIGNREFS5` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `POINTCAMPREF` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `CMPGLINEREF` | [CMPGNLINE](LG_XXX_CMPGNLINE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DISTORDLINE_I1 | evet | `LOGICALREF` |
| I021_06_DISTORDLINE_I2 |  | `DISTORDERREF` |
| I021_06_DISTORDLINE_I3 |  | `ORDFICHEREF` |
| I021_06_DISTORDLINE_I4 |  | `ORDLINEREF`, `CLIENTREF` |
| I021_06_DISTORDLINE_I5 |  | `DUEDATE` |
| I021_06_DISTORDLINE_I6 |  | `DISTORDERREF`, `ITEMREF`, `VARIANTREF`, `LINETYPE` |
