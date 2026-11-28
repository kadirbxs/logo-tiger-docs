---
hide:
  - navigation
---

# DEMANDLINE

<p class="lede">Malzeme talep satırları<span class="en">Material demand lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DEMANDLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>74</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DEMANDFICHEREF`<span class="ty">int?</span> | Talep fişi referansı<span class="en">Demand slip reference</span> |
| 3 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 4 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 5 | `AMOUNT`<span class="ty">float?</span> | Talep miktarı<span class="en">Requested quantity</span> |
| 6 | `MEETAMNT`<span class="ty">float?</span> | Karşılanan miktar<span class="en">Fulfilled quantity</span> |
| 7 | `CANCAMOUNT`<span class="ty">float?</span> | İptal edilen miktar<span class="en">Cancelled quantity</span> |
| 8 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 9 | `USREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 10 | `UINFO1`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 11 | `UINFO2`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 12 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 13 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 14 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 15 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 16 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 17 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 18 | `MEETTYPE`<span class="ty">smallint?</span> | Teslimat şekli<span class="en">Delivery type</span> |
| 19 | `PROCUREDATE`<span class="ty">datetime?</span> | Temin tarihi<span class="en">Procurement date</span> |
| 20 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 21 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 22 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 23 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 24 | `BOMMASTERREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of materials reference</span> |
| 25 | `BOMREVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |
| 26 | `SPECODE`<span class="ty">varchar(17)?</span> | Özel kod<span class="en">Special code</span> |
| 27 | `LINEEXP`<span class="ty">varchar(251)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 28 | `STATUS`<span class="ty">smallint?</span> | Durumu<span class="en">Status</span> |
| 29 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 30 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 31 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 32 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 33 | `PAYDEFREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 34 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 35 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 36 | `CPSTFLAG`<span class="ty">smallint?</span> | Karma koli satırı<span class="en">Mixed case line</span> |
| 37 | `DETLINE`<span class="ty">smallint?</span> | Detay satırı<span class="en">Detail line</span> |
| 38 | `PREVLINEREF`<span class="ty">int?</span> |  |
| 39 | `PREVLINENO`<span class="ty">smallint?</span> | Üst malzeme sınıfı satır numarası<span class="en">Parent material class line number</span> |
| 40 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 41 | `USERNAME`<span class="ty">varchar(25)?</span> | Kullanıcı adı<span class="en">User name</span> |
| 42 | `FICHEDATE`<span class="ty">datetime?</span> | Fiş tarihi<span class="en">Fiche date</span> |
| 43 | `MRPLINEREF`<span class="ty">int?</span> | MRP satırı referansı<span class="en">MRP line reference</span> |
| 44 | `MRPHEADREF`<span class="ty">int?</span> | MRP başlığı referansı<span class="en">MRP header reference</span> |
| 45 | `ALTITEMUSE`<span class="ty">smallint?</span> | Alternatif malzeme kullanımı<span class="en">Using substitues material</span> |
| 46 | `MRPHEADTYPE`<span class="ty">smallint?</span> | MRP başlık türü<span class="en">MRP header type</span> |
| 47 | `ORDPEGUSE`<span class="ty">smallint?</span> | Verilen sipariş bağlantıları<span class="en">Purchase orders conection</span> |
| 48 | `ORDPEGAMOUNT`<span class="ty">float?</span> | Verilen sipariş bağlantıları miktarı<span class="en">Purchase orders connection amount</span> |
| 49 | `PRICE`<span class="ty">float?</span> | Birim fiyat<span class="en">Unit price</span> |
| 50 | `PROCURETIME`<span class="ty">int?</span> | Temin saati<span class="en">Procurement time</span> |
| 51 | `INVUSEPARAM`<span class="ty">smallint?</span> | Kontrol edilecek ambarlar<span class="en">Warehouses to be checked</span> |
| 52 | `PRODORDREF`<span class="ty">int?</span> | Üretim emirleri referansı<span class="en">Production orders reference</span> |
| 53 | `POLINEREF`<span class="ty">int?</span> | Üretim emri satırları referansı<span class="en">Production order lines reference</span> |
| 54 | `DISPLINEREF`<span class="ty">int?</span> | İş emirleri referansı<span class="en">Work orders reference</span> |
| 55 | `PLNSTFCREF`<span class="ty">int?</span> | Malzeme fişleri referansı<span class="en">Item vouchers reference</span> |
| 56 | `PLNSTLREF`<span class="ty">int?</span> | Malzeme hareketleri referansı<span class="en">Item transactions reference</span> |
| 57 | `PLNFICHEPER`<span class="ty">smallint?</span> | Planlanan fiş periyodu<span class="en">Planned slip period</span> |
| 58 | `REALSRCINDEX`<span class="ty">smallint?</span> | Talep satırı kaynak ambarı<span class="en">Demand line real warehouse</span> |
| 59 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 60 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 61 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 62 | `CRSACCOUNTREF`<span class="ty">int?</span> |  |
| 63 | `CRSCENTERREF`<span class="ty">int?</span> |  |
| 64 | `CRSPROJECTREF`<span class="ty">int?</span> |  |
| 65 | `PRCURR`<span class="ty">smallint?</span> | Fiyatlandırma dövizi türü<span class="en">Pricing currency</span> |
| 66 | `PRPRICE`<span class="ty">float?</span> | Fiyat (fiyatlandırma dövizi)<span class="en">Price in pricing currency</span> |
| 67 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 68 | `MEETWITHSTOCK`<span class="ty">smallint?</span> | Stoktan karşılansın<span class="en">Fulfill from stock</span> |
| 69 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 70 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 71 | `PRODORDTYP`<span class="ty">smallint?</span> |  |
| 72 | `BOMTYPE`<span class="ty">smallint?</span> | Ürün reçetesi türü<span class="en">Bill of materials type</span> |
| 73 | `PRCLISTREF`<span class="ty">int?</span> | Fiyat kartı referansı<span class="en">Price card reference</span> |
| 74 | `FRCLINEREF`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DEMANDLINE_I1 | evet | `LOGICALREF` |
| I021_06_DEMANDLINE_I2 |  | `DEMANDFICHEREF`, `LINENO_` |
| I021_06_DEMANDLINE_I3 |  | `PROCUREDATE` |
| I021_06_DEMANDLINE_I4 |  | `DEMANDFICHEREF`, `PREVLINEREF`, `PREVLINENO` |
| I021_06_DEMANDLINE_I5 |  | `FICHEDATE` |
| I021_06_DEMANDLINE_I6 |  | `BOMREVREF` |
