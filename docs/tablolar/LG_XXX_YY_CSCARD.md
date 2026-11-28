---
hide:
  - navigation
---

# CSCARD

<p class="lede">Çek/senet kartları<span class="en">Cheque/promissory note cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CSCARD</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>101</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | [`DOC`](#doc)<span class="ty">smallint?</span> | Çek / senet türü<span class="en">Check / P. note type</span> |
| 3 | `CURRSTAT`<span class="ty">smallint?</span> | Mevcut durum<span class="en">Current status</span> |
| 4 | `OURBANKREF`<span class="ty">int?</span> | Firma banka hesabı referansı<span class="en">Company bank account reference</span> |
| 5 | `PORTFOYNO`<span class="ty">varchar(17)?</span> | Portföy numarası<span class="en">Portfolio number</span> |
| 6 | `SERINO`<span class="ty">varchar(25)?</span> | Seri numarası<span class="en">Serial number</span> |
| 7 | `BANKNAME`<span class="ty">varchar(101)?</span> | Banka adı<span class="en">Bank name</span> |
| 8 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 9 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 10 | `CITY`<span class="ty">varchar(51)?</span> | Şehir (ödeme yeri)<span class="en">City (place of payment)</span> |
| 11 | `OWING`<span class="ty">varchar(201)?</span> | Borçlu<span class="en">Debtor</span> |
| 12 | `KEFIL`<span class="ty">varchar(31)?</span> | Kefil<span class="en">Guarantor</span> |
| 13 | `MUHABIR`<span class="ty">varchar(101)?</span> | Muhabir<span class="en">Correspondent branch</span> |
| 14 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 15 | `DUEDATE`<span class="ty">datetime?</span> | Vade tarihi<span class="en">Due date</span> |
| 16 | `SETDATE`<span class="ty">datetime?</span> | Tanzim tarihi<span class="en">Issue date</span> |
| 17 | `STAMP`<span class="ty">float?</span> | Pul<span class="en">Stamp</span> |
| 18 | `AMOUNT`<span class="ty">float?</span> | Tutar<span class="en">Amount</span> |
| 19 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 20 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 21 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 22 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 23 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 24 | `RISKUPDATE`<span class="ty">smallint?</span> | Riskten düşülecek<span class="en">Deducted from risk</span> |
| 25 | `DEVIR`<span class="ty">smallint?</span> | Devir kaydı<span class="en">Carried-over record</span> |
| 26 | `INUSE`<span class="ty">smallint?</span> | Kullanımda<span class="en">In use</span> |
| 27 | `EXTENREF`<span class="ty">int?</span> |  |
| 28 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 29 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 30 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 31 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 32 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 33 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 34 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 35 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 36 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 37 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 38 | `COLLREPRATE`<span class="ty">float?</span> | Tahsilattaki raporlama dövizi kuru<span class="en">Reporting currency rate at collection</span> |
| 39 | `COLLTRRATE`<span class="ty">float?</span> | Tahsilattaki işlem dövizi kuru<span class="en">Transaction currency rate at collection</span> |
| 40 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 41 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 42 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 43 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 44 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 45 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 46 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 47 | `BNBRANCHNO`<span class="ty">varchar(51)?</span> | Banka şubesi numarası<span class="en">Bank branch number</span> |
| 48 | `BNACCOUNTNO`<span class="ty">varchar(51)?</span> | Banka hesabı numarası<span class="en">Bank account number</span> |
| 49 | `DEPTADDR1`<span class="ty">varchar(51)?</span> | Borçlu adresi 1<span class="en">Debtor address 1</span> |
| 50 | `DEPTADDR2`<span class="ty">varchar(51)?</span> | Borçlu adresi 2<span class="en">Debtor address 2</span> |
| 51 | `DEPTCITY`<span class="ty">varchar(21)?</span> | Borçlu şehri<span class="en">Debtor city</span> |
| 52 | `DEPTCITYCODE`<span class="ty">varchar(13)?</span> | Borçlu şehir kodu<span class="en">Debtor city code</span> |
| 53 | `DEPTCOUNTRY`<span class="ty">varchar(41)?</span> | Borçlu ülkesi<span class="en">Debtor country</span> |
| 54 | `DEPTCOUNTRYCODE`<span class="ty">varchar(13)?</span> | Borçlu ülke kodu<span class="en">Debtor country code</span> |
| 55 | `DEPTPOSTCODE`<span class="ty">varchar(11)?</span> | Borçlu posta kodu<span class="en">Debtor postal code</span> |
| 56 | `DEPTTELNRS1`<span class="ty">varchar(16)?</span> | Borçlu telefon numarası 1<span class="en">Debtor phone number 1</span> |
| 57 | `DEPTTELNRS2`<span class="ty">varchar(16)?</span> | Borçlu telefon numarası 2<span class="en">Debtor phone number 2</span> |
| 58 | `DEPTFAXNR`<span class="ty">varchar(16)?</span> | Borçlu faks numarası<span class="en">Debtor fax number</span> |
| 59 | `DEPTTOWN`<span class="ty">varchar(51)?</span> | Borçlu ilçesi<span class="en">Debtor town</span> |
| 60 | `DEPTTOWNCODE`<span class="ty">varchar(13)?</span> | Borçlu ilçe kodu<span class="en">Debtor town code</span> |
| 61 | `DEPTDISTRICT`<span class="ty">varchar(51)?</span> | Borçlu semti<span class="en">Debtor district</span> |
| 62 | `DEPTDISTRICTCODE`<span class="ty">varchar(13)?</span> | Borçlu semt kodu<span class="en">Debtor district code</span> |
| 63 | `OPSTAT`<span class="ty">smallint?</span> | Hareket durumu<span class="en">Transaction status</span> |
| 64 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 65 | `NEWSERINO`<span class="ty">varchar(31)?</span> | Yeni seri numarası<span class="en">New serial number</span> |
| 66 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 67 | `TELCODES1`<span class="ty">varchar(9)?</span> | Telefon alan kodu 1<span class="en">Phone area code 1</span> |
| 68 | `TELCODES2`<span class="ty">varchar(9)?</span> | Telefon alan kodu 2<span class="en">Phone area code 2</span> |
| 69 | `FAXCODE`<span class="ty">varchar(9)?</span> | Faks alan kodu<span class="en">Fax area code</span> |
| 70 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 71 | `COLLATROLLREF`<span class="ty">int?</span> | Teminat bordrosu referansı<span class="en">Collateral slip reference</span> |
| 72 | `COLLATCARDREF`<span class="ty">int?</span> | Teminat kartı referansı<span class="en">Collateral card reference</span> |
| 73 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 74 | `GIROREPRATE`<span class="ty">float?</span> |  |
| 75 | `GIROTRRATE`<span class="ty">float?</span> |  |
| 76 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 77 | `GIROAMOUNT`<span class="ty">float?</span> |  |
| 78 | `GIROREPNET`<span class="ty">float?</span> |  |
| 79 | `USEGIRORATE`<span class="ty">smallint?</span> |  |
| 80 | `TAXNR`<span class="ty">varchar(51)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 81 | `IBAN`<span class="ty">varchar(51)?</span> | IBAN numarası<span class="en">IBAN</span> |
| 82 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 83 | `USERAISEDVAL`<span class="ty">smallint?</span> |  |
| 84 | `RAISEDVALAMOUNT`<span class="ty">float?</span> |  |
| 85 | `RAISEDVALREPNET`<span class="ty">float?</span> |  |
| 86 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 87 | `SUBDURATION`<span class="ty">int?</span> |  |
| 88 | `DEGACTIVE`<span class="ty">smallint?</span> |  |
| 89 | `DEGCURR`<span class="ty">smallint?</span> |  |
| 90 | `DEGCURRRATE`<span class="ty">float?</span> |  |
| 91 | `CIRO`<span class="ty">smallint?</span> |  |
| 92 | `KEFIL2`<span class="ty">varchar(31)?</span> | Kefil 2<span class="en">Guarantor 2</span> |
| 93 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 94 | `OFFERREF`<span class="ty">int?</span> | Teklif referansı<span class="en">Offer reference</span> |
| 95 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 96 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 97 | `BNCREREF`<span class="ty">int?</span> |  |
| 98 | `PARTIAL_`<span class="ty">smallint?</span> |  |
| 99 | `CLTRCURR`<span class="ty">smallint?</span> | Cari hesap işlem dövizi türü<span class="en">Account transaction currency</span> |
| 100 | `CLTRRATE`<span class="ty">float?</span> | Cari hesap işlem dövizi kuru<span class="en">Account transaction currency rate</span> |
| 101 | `CLTRNET`<span class="ty">float?</span> | Cari hesap işlem dövizi cinsinden net tutar<span class="en">Net amount in account transaction currency</span> |

## Kod değerleri

### DOC

*Çek/senet türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#cscard-doc).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Müşteri çeki<span class="en">Customer cheque</span> |
| 2 | Müşteri senedi<span class="en">Customer promissory note</span> |
| 3 | Kendi çekimiz<span class="en">Own cheque</span> |
| 4 | Borç senedimiz<span class="en">Own promissory note</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `OURBANKREF` | [BANKACC](LG_XXX_BANKACC.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CSCARD_I1 | evet | `LOGICALREF` |
| I021_06_CSCARD_I2 | evet | `DOC`, `PORTFOYNO` |
| I021_06_CSCARD_I3 |  | `DOC`, `DUEDATE` |
| I021_06_CSCARD_I4 |  | `DOC`, `SERINO` |
| I021_06_CSCARD_I5 |  | `DUEDATE`, `PORTFOYNO` |
| I021_06_CSCARD_I6 |  | `DOC`, `NEWSERINO` |
| I021_06_CSCARD_I7 |  | `GUID` |
