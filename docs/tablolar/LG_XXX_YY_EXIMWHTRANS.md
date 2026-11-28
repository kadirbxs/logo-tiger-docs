---
hide:
  - navigation
---

# EXIMWHTRANS

<p class="lede">Antrepo fişi satırları<span class="en">Bonded warehouse slip lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EXIMWHTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>64</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `EXIMWHFCREF`<span class="ty">int?</span> | İthalat / ihracat ambar fişi referansı<span class="en">Import / export warehouse slip reference</span> |
| 3 | `TRCODE`<span class="ty">smallint?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 4 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartları referansı<span class="en">Item cards reference</span> |
| 5 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 6 | `FTIME`<span class="ty">int?</span> | Saat<span class="en">Hour</span> |
| 7 | `FACTORY`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 8 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 9 | `DESTINDEX`<span class="ty">smallint?</span> | Hedef ambar numarası<span class="en">Target warehouse number</span> |
| 10 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 11 | `USREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 12 | `AMOUNT`<span class="ty">float?</span> | Hareket miktarı<span class="en">Transaction quantity</span> |
| 13 | `PRICE`<span class="ty">float?</span> | Birim fiyat<span class="en">Unit price with cost</span> |
| 14 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 15 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 16 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 17 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 18 | `SPECODE`<span class="ty">varchar(17)?</span> | Özel kod<span class="en">Special code</span> |
| 19 | `LINEEXP`<span class="ty">varchar(51)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 20 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 21 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 22 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 23 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 24 | `AVAMOUNT`<span class="ty">float?</span> | Kullanılabilir miktar<span class="en">Available quantity</span> |
| 25 | `UINFO1`<span class="ty">float?</span> | Çevrim katsayısı 1<span class="en">Conversion factor 1</span> |
| 26 | `UINFO2`<span class="ty">float?</span> | Çevrim katsayısı 2<span class="en">Conversion factor 2</span> |
| 27 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı 3<span class="en">Dimension factor 3</span> |
| 28 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı 4<span class="en">Dimension factor 4</span> |
| 29 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı 5<span class="en">Dimension factor 5</span> |
| 30 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı 6<span class="en">Dimension factor 6</span> |
| 31 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı 7<span class="en">Dimension factor 7</span> |
| 32 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı 8<span class="en">Dimension factor 8</span> |
| 33 | `GROSSUINFO1`<span class="ty">float?</span> | Bürüt çevrim katsayısı 1<span class="en">Gross conversion factor 1</span> |
| 34 | `GROSSUINFO2`<span class="ty">float?</span> | Bürüt çevrim katsayısı 2<span class="en">Gross conversion factor 2</span> |
| 35 | `LINETYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 36 | `PREVLINEREF`<span class="ty">int?</span> | İthalat / ihracat ambar hareketi referansı<span class="en">EXIMWHTRANS reference</span> |
| 37 | `PREVLINENO`<span class="ty">smallint?</span> | Üst malzeme sınıfı satır numarası<span class="en">Parent material class line number</span> |
| 38 | `DETLINE`<span class="ty">smallint?</span> | Malzeme sınıfı satır ayrıntısı<span class="en">Material class detail line</span> |
| 39 | `PRCURR`<span class="ty">smallint?</span> | Fiyatlandırma dövizi türü<span class="en">Pricing currency</span> |
| 40 | `PRRATE`<span class="ty">float?</span> | Fiyatlandırma dövizi kuru<span class="en">Pricing currency exchange rate</span> |
| 41 | `PRPRICE`<span class="ty">float?</span> | Fiyat (fiyatlandırma dövizi)<span class="en">Price of pricing currency</span> |
| 42 | `SRCACCREF`<span class="ty">int?</span> | İthalat / ihracat ambar hareketi referansı<span class="en">EXIMWHTRANS reference</span> |
| 43 | `SRCCENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 44 | `DSTACCREF`<span class="ty">int?</span> | Genel muhasebe hesapları referansı<span class="en">General ledger accounts reference</span> |
| 45 | `DSTCENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 46 | `IMPPRICE`<span class="ty">float?</span> |  |
| 47 | `UNITEXPENSE`<span class="ty">float?</span> | Birim masraf<span class="en">Unit expense</span> |
| 48 | `IMPCURR`<span class="ty">smallint?</span> |  |
| 49 | `IMPRATE`<span class="ty">float?</span> |  |
| 50 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 51 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 52 | `FAREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 53 | `ADJPRICEUFRS`<span class="ty">float?</span> |  |
| 54 | `ADJREPPRICEUFRS`<span class="ty">float?</span> |  |
| 55 | `SPECODE2`<span class="ty">varchar(41)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 56 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 57 | `EXIMFILEREF`<span class="ty">int?</span> | İthalat/ihracat dosyası referansı<span class="en">Import/export file reference</span> |
| 58 | `EXIMPROCNR`<span class="ty">smallint?</span> |  |
| 59 | `ORIGINCNTRREF`<span class="ty">int?</span> | Menşe ülke referansı<span class="en">Country of origin reference</span> |
| 60 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 61 | `SRCEXPACCREF`<span class="ty">int?</span> |  |
| 62 | `SRCEXPCENREF`<span class="ty">int?</span> |  |
| 63 | `DSTEXPACCREF`<span class="ty">int?</span> |  |
| 64 | `DSTEXPCENREF`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EXIMWHTRANS_I1 | evet | `LOGICALREF` |
| I021_06_EXIMWHTRANS_I2 | evet | `LOGICALREF`, `LINENO_` |
