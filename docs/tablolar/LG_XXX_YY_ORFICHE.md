---
hide:
  - navigation
---

# ORFICHE

<p class="lede">Sipariş fişleri<span class="en">Order slips</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ORFICHE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>156</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 3 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 4 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 5 | `TIME_`<span class="ty">int?</span> | Fiş saati<span class="en">Voucher time</span> |
| 6 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 7 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 8 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 9 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account receivable / payable reference</span> |
| 10 | `RECVREF`<span class="ty">int?</span> | Sevkiyat (teslimat) cari hesabı referansı<span class="en">Shipment (delivery) account reference</span> |
| 11 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 12 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 13 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 14 | `SOURCECOSTGRP`<span class="ty">smallint?</span> | Ambar maliyet grubu<span class="en">Warehouse cost group</span> |
| 15 | `UPDCURR`<span class="ty">smallint?</span> | İrsaliyeye ya da faturaya aktarımda fiyatlandırma dövizi güncellenir<span class="en">Pricing currency is updated on transfer to dispatch note or invoice</span> |
| 16 | `ADDDISCOUNTS`<span class="ty">float?</span> | Ek indirimler<span class="en">Additional discounts</span> |
| 17 | `TOTALDISCOUNTS`<span class="ty">float?</span> | Toplam indirimler<span class="en">Total discounts</span> |
| 18 | `TOTALDISCOUNTED`<span class="ty">float?</span> | İndirimler sonrası toplam<span class="en">Total after discounts</span> |
| 19 | `ADDEXPENSES`<span class="ty">float?</span> | Ek masraflar<span class="en">Additional surcharges</span> |
| 20 | `TOTALEXPENSES`<span class="ty">float?</span> | Toplam masraflar<span class="en">Total surcharges</span> |
| 21 | `TOTALPROMOTIONS`<span class="ty">float?</span> | Toplam promosyonlar<span class="en">Total promotions</span> |
| 22 | `TOTALVAT`<span class="ty">float?</span> | Toplam KDV<span class="en">Total VAT</span> |
| 23 | `GROSSTOTAL`<span class="ty">float?</span> | Brüt toplam<span class="en">Gross total</span> |
| 24 | `NETTOTAL`<span class="ty">float?</span> | Net toplam<span class="en">Net total</span> |
| 25 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 26 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 27 | `GENEXP1`<span class="ty">varchar(51)?</span> | Genel açıklama 1<span class="en">General explanation 1</span> |
| 28 | `GENEXP2`<span class="ty">varchar(51)?</span> | Genel açıklama 2<span class="en">General explanation 2</span> |
| 29 | `GENEXP3`<span class="ty">varchar(51)?</span> | Genel açıklama 3<span class="en">General explanation 3</span> |
| 30 | `GENEXP4`<span class="ty">varchar(51)?</span> | Genel açıklama 4<span class="en">General explanation 4</span> |
| 31 | `GENEXP5`<span class="ty">varchar(51)?</span> | Genel açıklama 5<span class="en">General explanation 5</span> |
| 32 | `GENEXP6`<span class="ty">varchar(51)?</span> | Genel açıklama 6<span class="en">General explanation 6</span> |
| 33 | `EXTENREF`<span class="ty">int?</span> |  |
| 34 | `PAYDEFREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 35 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 36 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 37 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 38 | [`STATUS`](#status)<span class="ty">smallint?</span> | Sipariş durumu<span class="en">Order status</span> |
| 39 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 40 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 41 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 42 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 43 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 44 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 45 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 46 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 47 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 48 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 49 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 50 | `SHPTYPCOD`<span class="ty">varchar(13)?</span> | Teslimat şekli<span class="en">Delivery type</span> |
| 51 | `SHPAGNCOD`<span class="ty">varchar(13)?</span> | Taşıyıcı kodu<span class="en">Shipping agent code</span> |
| 52 | `GENEXCTYP`<span class="ty">smallint?</span> |  |
| 53 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 54 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 55 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 56 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 57 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 58 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 59 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 60 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 61 | `SHIPINFOREF`<span class="ty">int?</span> | Teslimat bilgisi referansı<span class="en">Delivery information reference</span> |
| 62 | `CUSTORDNO`<span class="ty">varchar(51)?</span> | Müşteri sipariş fişi numarası<span class="en">Customer order voucher number</span> |
| 63 | `SENDCNT`<span class="ty">smallint?</span> | Gönderim sayısı<span class="en">Send count</span> |
| 64 | `DLVCLIENT`<span class="ty">smallint?</span> | Teslimat adresi müşteri tipi<span class="en">Delivery address client type</span> |
| 65 | `DOCTRACKINGNR`<span class="ty">varchar(21)?</span> | Belge izleme numarası<span class="en">Document tracking number</span> |
| 66 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 67 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 68 | `OFFERREF`<span class="ty">int?</span> | Teklif referansı<span class="en">Offer reference</span> |
| 69 | `OFFALTREF`<span class="ty">int?</span> | Teklif alternatifi referansı<span class="en">Offer alternative reference</span> |
| 70 | `TYP`<span class="ty">smallint?</span> |  |
| 71 | `ALTNR`<span class="ty">smallint?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 72 | `ADVANCEPAYM`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 73 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 74 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 75 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 76 | `PAYMENTTYPE`<span class="ty">smallint?</span> | Ödeme türü<span class="en">Payment type</span> |
| 77 | `ONLYONEPAYLINE`<span class="ty">smallint?</span> | Tek satırlı ödeme planı<span class="en">Single-line payment plan</span> |
| 78 | `OPSTAT`<span class="ty">smallint?</span> | Hareket durumu<span class="en">Transaction status</span> |
| 79 | `WITHPAYTRANS`<span class="ty">smallint?</span> | Ödemeli / ödemesiz<span class="en">With payment / without payment</span> |
| 80 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 81 | `WFLOWCRDREF`<span class="ty">int?</span> | İş akış kartı referansı<span class="en">Workflow card reference</span> |
| 82 | `UPDTRCURR`<span class="ty">smallint?</span> | Aktarımda işlem dövizi güncellenecek<span class="en">Transaction currency will be updated on transfer</span> |
| 83 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 84 | `POFFERBEGDT`<span class="ty">datetime?</span> |  |
| 85 | `POFFERENDDT`<span class="ty">datetime?</span> |  |
| 86 | `REVISNR`<span class="ty">varchar(17)?</span> | Revizyon numarası<span class="en">Revision number</span> |
| 87 | `LASTREVISION`<span class="ty">smallint?</span> | Son revizyon numarası<span class="en">Last revision number</span> |
| 88 | `CHECKAMOUNT`<span class="ty">smallint?</span> |  |
| 89 | `SLSOPPRREF`<span class="ty">int?</span> | Satış fırsatı referansı<span class="en">Sales opportunity reference</span> |
| 90 | `SLSACTREF`<span class="ty">int?</span> | Satış aktivitesi referansı<span class="en">Sales activity reference</span> |
| 91 | `SLSCUSTREF`<span class="ty">int?</span> |  |
| 92 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 93 | `TOTALADDTAX`<span class="ty">float?</span> | Ek vergi toplamı<span class="en">Additional tax total</span> |
| 94 | `TOTALEXADDTAX`<span class="ty">float?</span> |  |
| 95 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 96 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 97 | `CHECKPRICE`<span class="ty">smallint?</span> |  |
| 98 | `TRANSFERWITHPAY`<span class="ty">smallint?</span> |  |
| 99 | `FCSTATUSREF`<span class="ty">int?</span> |  |
| 100 | `CHECKTOTAL`<span class="ty">smallint?</span> |  |
| 101 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 102 | `CANTCREDEDUCT`<span class="ty">smallint?</span> |  |
| 103 | `DEDUCTIONPART1`<span class="ty">smallint?</span> | Tevkifat oranı (pay)<span class="en">Withholding rate (numerator)</span> |
| 104 | `DEDUCTIONPART2`<span class="ty">smallint?</span> | Tevkifat oranı (payda)<span class="en">Withholding rate (denominator)</span> |
| 105 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 106 | `DEFAULTFICHE`<span class="ty">smallint?</span> |  |
| 107 | `LEASINGREF`<span class="ty">int?</span> | Leasing kaydı referansı<span class="en">Leasing record reference</span> |
| 108 | `CAMPAIGNCODE`<span class="ty">varchar(25)?</span> | Kampanya kodu<span class="en">Campaign code</span> |
| 109 | `ADDEXPENSESVAT`<span class="ty">float?</span> |  |
| 110 | `TOTALEXPENSESVAT`<span class="ty">float?</span> | Masrafların KDV toplamı<span class="en">Total VAT on expenses</span> |
| 111 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |
| 112 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 113 | `DELIVERYCODE`<span class="ty">varchar(11)?</span> | Teslimat kodu<span class="en">Delivery code</span> |
| 114 | `EINVOICETYP`<span class="ty">smallint?</span> | E-Fatura tipi<span class="en">E-Invoice type</span> |
| 115 | `EINVOICE`<span class="ty">smallint?</span> | E-Fatura<span class="en">E-Invoice</span> |
| 116 | `PUBLICBNACCREF`<span class="ty">int?</span> |  |
| 117 | `ACCEPTEINVPUBLIC`<span class="ty">smallint?</span> |  |
| 118 | `INSTEADOFDESP`<span class="ty">smallint?</span> | İrsaliye yerine geçer<span class="en">Replaces dispatch note</span> |
| 119 | `VATEXCEPTCODE`<span class="ty">varchar(11)?</span> | KDV istisna kodu<span class="en">VAT exemption code</span> |
| 120 | `VATEXCEPTREASON`<span class="ty">varchar(201)?</span> | KDV istisna sebebi<span class="en">VAT exemption reason</span> |
| 121 | `ATAXEXCEPTCODE`<span class="ty">varchar(11)?</span> | Ek vergi istisna kodu<span class="en">Additional tax exemption code</span> |
| 122 | `ATAXEXCEPTREASON`<span class="ty">varchar(201)?</span> | Ek vergi istisna nedeni<span class="en">Additional tax exemption reason</span> |
| 123 | `TAXFREECHX`<span class="ty">smallint?</span> |  |
| 124 | `ORGDATE`<span class="ty">datetime?</span> |  |
| 125 | `ACTRENTING`<span class="ty">smallint?</span> |  |
| 126 | `ADDDISCOUNTSVAT`<span class="ty">float?</span> |  |
| 127 | `NOTIFYCRDREF`<span class="ty">int?</span> |  |
| 128 | `PAYERID`<span class="ty">varchar(37)?</span> |  |
| 129 | `PAYERTYPE`<span class="ty">smallint?</span> |  |
| 130 | `COMMITMENT`<span class="ty">smallint?</span> |  |
| 131 | `CMBEGDATE`<span class="ty">datetime?</span> |  |
| 132 | `CMENDDATE`<span class="ty">datetime?</span> |  |
| 133 | `CMEXP`<span class="ty">varchar(251)?</span> |  |
| 134 | `CMTYPE`<span class="ty">smallint?</span> |  |
| 135 | `CMAMOUNT`<span class="ty">float?</span> |  |
| 136 | `CMTOTAL`<span class="ty">float?</span> |  |
| 137 | `CMSHIPPEDAMOUNT`<span class="ty">float?</span> |  |
| 138 | `CMSHIPPEDTOTAL`<span class="ty">float?</span> |  |
| 139 | `CMPAYMENTTOTAL`<span class="ty">float?</span> |  |
| 140 | `CMPRICE`<span class="ty">float?</span> |  |
| 141 | `CMPAIDTOTAL`<span class="ty">float?</span> |  |
| 142 | `CMCANDEDUCT`<span class="ty">smallint?</span> |  |
| 143 | `CMDEDUCTPART1`<span class="ty">smallint?</span> |  |
| 144 | `CMDEDUCTPART2`<span class="ty">smallint?</span> |  |
| 145 | `CMVAT`<span class="ty">float?</span> |  |
| 146 | `CMDEVIRODEMEBAKIYE`<span class="ty">float?</span> |  |
| 147 | `CONTACTREF`<span class="ty">int?</span> | İlgili kişi referansı<span class="en">Contact person reference</span> |
| 148 | `PAYERMICRO`<span class="ty">smallint?</span> |  |
| 149 | `COLLSENT`<span class="ty">smallint?</span> |  |
| 150 | `PAYERVATVAL`<span class="ty">smallint?</span> |  |
| 151 | `FROMINTEGTYPE`<span class="ty">smallint?</span> |  |
| 152 | `FROMINTEGREF`<span class="ty">int?</span> |  |
| 153 | `STFICHEREF`<span class="ty">int?</span> | Malzeme fişi referansı<span class="en">Material voucher reference</span> |
| 154 | `COLLBEGDATE`<span class="ty">datetime?</span> |  |
| 155 | `COLLENDDATE`<span class="ty">datetime?</span> |  |
| 156 | `COLLDEFF`<span class="ty">varchar(251)?</span> |  |

## Kod değerleri

### TRCODE

*Sipariş türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#orfiche-trcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Satış siparişi<span class="en">Sales order</span> |
| 2 | Satınalma siparişi<span class="en">Purchase order</span> |

</div>

### STATUS

*Sipariş durumu. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#orfiche-status).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Öneri<span class="en">Proposal</span> |
| 2 | Sevkedilemez<span class="en">Not shippable</span> |
| 4 | Sevkedilebilir<span class="en">Shippable</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `RECVREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `EXTENREF` | [SRVCARD](LG_XXX_SRVCARD.md) | `LOGICALREF` |  |
| `PAYDEFREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `SALESMANREF` | L_SLSMAN | `LOGICALREF` |  |
| `SHIPINFOREF` | [SHIPINFO](LG_XXX_SHIPINFO.md) | `LOGICALREF` |  |
| `OFFERREF` | L_OFFER | `LOGICALREF` |  |
| `OFFALTREF` | L_OFFALTER | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |
| `WFLOWCRDREF` | [WFTASK](LG_XXX_WFTASK.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ORFICHE_I1 | evet | `LOGICALREF` |
| I021_06_ORFICHE_I2 | evet | `TRCODE`, `FICHENO` |
| I021_06_ORFICHE_I3 |  | `TRCODE`, `DATE_`, `TIME_` |
| I021_06_ORFICHE_I4 |  | `CLIENTREF`, `TRCODE`, `DATE_`, `TIME_` |
| I021_06_ORFICHE_I5 |  | `SALESMANREF`, `DATE_`, `TIME_` |
| I021_06_ORFICHE_I6 |  | `TRCODE` |
| I021_06_ORFICHE_I7 |  | `GLOBALID` |
| I021_06_ORFICHE_I8 |  | `GUID` |
