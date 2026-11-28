---
hide:
  - navigation
---

# INVEXIMINFO

<p class="lede">Fatura dış ticaret bilgileri<span class="en">Invoice import/export information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_INVEXIMINFO</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>39</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `EXIMGRPTYPE`<span class="ty">smallint?</span> | Dış ticaret işlem grubu<span class="en">Foreign trade group</span> |
| 3 | `EXIMFCTYPE`<span class="ty">smallint?</span> | İthalat / ihracat fiş türü<span class="en">Foreign trade slip type</span> |
| 4 | `EXIMFILECODE`<span class="ty">varchar(25)?</span> | Dosya kodu<span class="en">File code</span> |
| 5 | `EXIMFILENAME`<span class="ty">varchar(51)?</span> | Dosya adı<span class="en">File name</span> |
| 6 | `INVOICEREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoices reference</span> |
| 7 | `NOTIFYCLREF`<span class="ty">int?</span> | Bildirim yapılacak taraf (notify) cari hesap referansı<span class="en">Notify party account reference</span> |
| 8 | `CONSULTCLREF`<span class="ty">int?</span> | Gümrük müşaviri cari hesap referansı<span class="en">Customs consultant account reference</span> |
| 9 | `FREIGHTCLREF`<span class="ty">int?</span> | Nakliyeci cari hesap referansı<span class="en">Freight forwarder account reference</span> |
| 10 | `COUNTRYTYPE`<span class="ty">smallint?</span> | Varış - çıkış ülke tipi<span class="en">Destination - origin country type</span> |
| 11 | `COUNTRYREF`<span class="ty">int?</span> | Ülke referansı<span class="en">Country reference</span> |
| 12 | `FREEZONEREF`<span class="ty">int?</span> | Serbest bölge referansı<span class="en">Free zone reference</span> |
| 13 | `PAYTYPEREF`<span class="ty">int?</span> | Ödeme şekli referansı<span class="en">Payment type reference</span> |
| 14 | `BRBANKREF`<span class="ty">int?</span> |  |
| 15 | `CUSTOMREF`<span class="ty">int?</span> | Gümrük idaresi referansı<span class="en">Customs office reference</span> |
| 16 | `CUSTDOCNO`<span class="ty">varchar(25)?</span> | GÇB / GGB no<span class="en">Number of customs declaration (Import-Export)</span> |
| 17 | `CUSTDOCDATE`<span class="ty">datetime?</span> | GGB/GÇB tarihi<span class="en">Date of customs declaration (Import-Export)</span> |
| 18 | `VEHICLENO`<span class="ty">varchar(25)?</span> | Araç numarası<span class="en">Vehicle number</span> |
| 19 | `RESULTDATE`<span class="ty">int?</span> | İntaç tarihi<span class="en">Custom clearance date</span> |
| 20 | `SHPTYPREF`<span class="ty">int?</span> | Teslimat şekli referansı<span class="en">Delivery type reference</span> |
| 21 | `SHPAGNREF`<span class="ty">int?</span> | Taşıyıcı referansı<span class="en">Shipping agent reference</span> |
| 22 | `CURRCREREF`<span class="ty">int?</span> | İhracat kredisi referansı<span class="en">Export credit reference</span> |
| 23 | `CURRCREPAR`<span class="ty">float?</span> | Döviz paritesi<span class="en">Parity of foreign currency credit</span> |
| 24 | `TOTFREIGHT`<span class="ty">float?</span> | Navlun<span class="en">Freight</span> |
| 25 | `TOTINSURANCE`<span class="ty">float?</span> | Sigorta<span class="en">Insurance</span> |
| 26 | `EXPRACCREF`<span class="ty">int?</span> | Genel muhasebe hesapları<span class="en">General ledger accounts</span> |
| 27 | `EXPRCNTRREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 28 | `REGTYPREF`<span class="ty">int?</span> |  |
| 29 | `BANKREFNR`<span class="ty">varchar(25)?</span> | Banka referans numarası<span class="en">Bank reference number</span> |
| 30 | `PCKCODESREF`<span class="ty">int?</span> | Kap cinsi referansı<span class="en">Package type reference</span> |
| 31 | `CAPEUNIT`<span class="ty">float?</span> |  |
| 32 | `FILELINENR`<span class="ty">smallint?</span> |  |
| 33 | `EXPRAACCREF`<span class="ty">int?</span> |  |
| 34 | `EXPRACNTRREF`<span class="ty">int?</span> |  |
| 35 | `RESULTDATE0`<span class="ty">datetime?</span> |  |
| 36 | `CLOSEDDATE`<span class="ty">datetime?</span> | Kapanış tarihi<span class="en">Closing date</span> |
| 37 | `FILEREFNR`<span class="ty">varchar(24)?</span> |  |
| 38 | `TRNSEXPDSTTYPE`<span class="ty">smallint?</span> |  |
| 39 | `GCBETGB`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_INVEXIMINFO_I1 | evet | `LOGICALREF` |
| I021_06_INVEXIMINFO_I2 |  | `EXIMFILECODE` |
| I021_06_INVEXIMINFO_I3 |  | `EXIMFILENAME` |
| I021_06_INVEXIMINFO_I4 | evet | `INVOICEREF` |
| I021_06_INVEXIMINFO_I5 |  | `EXIMFILECODE`, `EXIMFCTYPE`, `FILELINENR` |
