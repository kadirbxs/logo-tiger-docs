---
hide:
  - navigation
---

# INVOICE

<p class="lede">Faturalar<span class="en">Invoices</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_INVOICE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>184</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | [`GRPCODE`](#grpcode)<span class="ty">smallint?</span> | Fatura grubu (satınalma/satış)<span class="en">Invoice group (purchase/sales)</span> |
| 3 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Fatura türü<span class="en">Invoice type</span> |
| 4 | `FICHENO`<span class="ty">varchar(17)?</span> | Fatura numarası<span class="en">Invoice number</span> |
| 5 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 6 | `TIME_`<span class="ty">int?</span> | Fatura saati<span class="en">Invoice time</span> |
| 7 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 8 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 9 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 10 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account receivable / payable reference</span> |
| 11 | `RECVREF`<span class="ty">int?</span> | Sevkiyat (teslimat) cari hesabı referansı<span class="en">Shipment (delivery) account reference</span> |
| 12 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 13 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 14 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 15 | `SOURCECOSTGRP`<span class="ty">smallint?</span> | Ambar maliyet grubu<span class="en">Warehouse cost group</span> |
| 16 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 17 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 18 | `PAIDINCASH`<span class="ty">smallint?</span> | Ödenmiş<span class="en">Already paid</span> |
| 19 | `FROMKASA`<span class="ty">smallint?</span> | Kasadan fatura<span class="en">Invoice from cash register</span> |
| 20 | `ENTEGSET`<span class="ty">smallint?</span> | İndirimler / masraflar / promosyonlar dağıtıldı<span class="en">Discounts / surcharges / promotions have been distributed</span> |
| 21 | `VAT`<span class="ty">float?</span> | KDV<span class="en">VAT</span> |
| 22 | `ADDDISCOUNTS`<span class="ty">float?</span> | Satırlara uygulanan ek indirimler<span class="en">Additional discounts applied to lines</span> |
| 23 | `TOTALDISCOUNTS`<span class="ty">float?</span> | Toplam indirimler<span class="en">Total discounts</span> |
| 24 | `TOTALDISCOUNTED`<span class="ty">float?</span> | İndirimler sonrası toplam<span class="en">Total after discounts</span> |
| 25 | `ADDEXPENSES`<span class="ty">float?</span> | Satırlara uygulanan ek masraflar<span class="en">Additional surcharges applied to lines</span> |
| 26 | `TOTALEXPENSES`<span class="ty">float?</span> | Toplam masraflar<span class="en">Total surcharges</span> |
| 27 | `DISTEXPENSE`<span class="ty">float?</span> | Malzeme maliyetine dağıtılacak masraf<span class="en">Expense to be distributed to material cost</span> |
| 28 | `TOTALDEPOZITO`<span class="ty">float?</span> | Toplam depozito<span class="en">Total deposit</span> |
| 29 | `TOTALPROMOTIONS`<span class="ty">float?</span> | Toplam promosyonlar<span class="en">Total promotion</span> |
| 30 | `VATINCGROSS`<span class="ty">float?</span> | KDV dahil tutar<span class="en">VAT-inclusive amount</span> |
| 31 | `TOTALVAT`<span class="ty">float?</span> | Toplam KDV<span class="en">Total VAT</span> |
| 32 | `GROSSTOTAL`<span class="ty">float?</span> | Brüt toplam<span class="en">Gross total</span> |
| 33 | `NETTOTAL`<span class="ty">float?</span> | Net toplam<span class="en">Net total</span> |
| 34 | `GENEXP1`<span class="ty">varchar(51)?</span> | Genel açıklama 1<span class="en">General explanation 1</span> |
| 35 | `GENEXP2`<span class="ty">varchar(51)?</span> | Genel açıklama 2<span class="en">General explanation 2</span> |
| 36 | `GENEXP3`<span class="ty">varchar(51)?</span> | Genel açıklama 3<span class="en">General explanation 3</span> |
| 37 | `GENEXP4`<span class="ty">varchar(51)?</span> | Genel açıklama 4<span class="en">General explanation 4</span> |
| 38 | `GENEXP5`<span class="ty">varchar(51)?</span> | Genel açıklama 5<span class="en">General explanation 5</span> |
| 39 | `GENEXP6`<span class="ty">varchar(51)?</span> | Genel açıklama 6<span class="en">General explanation 6</span> |
| 40 | `INTERESTAPP`<span class="ty">float?</span> | Uygulanan vade farkı<span class="en">Applied late payment interest</span> |
| 41 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 42 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 43 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 44 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 45 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 46 | `ONLYONEPAYLINE`<span class="ty">smallint?</span> | Tek satırlı ödeme planı<span class="en">Single-line payment plan</span> |
| 47 | `KASTRANSREF`<span class="ty">int?</span> | Kasa hareketi referansı<span class="en">Cash transaction reference</span> |
| 48 | `PAYDEFREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 49 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 50 | `GVATINC`<span class="ty">smallint?</span> | KDV dahil / hariç<span class="en">VAT included/excluded</span> |
| 51 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 52 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 53 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 54 | `ADDEXPACCREF`<span class="ty">int?</span> | Ek masraflar genel muhasebe hesabı referansı<span class="en">Additional surcharge general ledger account reference</span> |
| 55 | `ADDEXPCENTREF`<span class="ty">int?</span> | Ek masraflar masraf merkezi referansı<span class="en">Additional surcharge cost center reference</span> |
| 56 | `DECPRDIFF`<span class="ty">smallint?</span> | Azalan fiyat farkı<span class="en">Decreasing price difference</span> |
| 57 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 58 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 59 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 60 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 61 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 62 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 63 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 64 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 65 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 66 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 67 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 68 | `CANCELLEDACC`<span class="ty">smallint?</span> | Muhasebeleştirme iptal edildi<span class="en">Accounting posting cancelled</span> |
| 69 | `SHPTYPCOD`<span class="ty">varchar(13)?</span> | Teslimat şekli<span class="en">Delivery type</span> |
| 70 | `SHPAGNCOD`<span class="ty">varchar(13)?</span> | Taşıyıcı kodu<span class="en">Shipping agent code</span> |
| 71 | `TRACKNR`<span class="ty">varchar(65)?</span> | Paket/koli numarası<span class="en">Parcel / package number</span> |
| 72 | `GENEXCTYP`<span class="ty">smallint?</span> |  |
| 73 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 74 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 75 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 76 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 77 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 78 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 79 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 80 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 81 | `SHIPINFOREF`<span class="ty">int?</span> | Teslimat bilgisi referansı<span class="en">Delivery information reference</span> |
| 82 | `DISTORDERREF`<span class="ty">int?</span> | Dağıtım emri referansı<span class="en">Distribution order reference</span> |
| 83 | `SENDCNT`<span class="ty">smallint?</span> | Gönderim sayısı<span class="en">Send count</span> |
| 84 | `DLVCLIENT`<span class="ty">smallint?</span> | Teslimat adresi müşteri tipi<span class="en">Delivery address client type</span> |
| 85 | `COSTOFSALEFCREF`<span class="ty">int?</span> | Satış maliyeti muhasebe fişi referansı<span class="en">Cost of sales accounting voucher reference</span> |
| 86 | `OPSTAT`<span class="ty">smallint?</span> | Hareket durumu<span class="en">Transaction status</span> |
| 87 | `DOCTRACKINGNR`<span class="ty">varchar(21)?</span> | Belge izleme numarası<span class="en">Document tracking number</span> |
| 88 | `TOTALADDTAX`<span class="ty">float?</span> | Ek vergi toplamı<span class="en">Additional tax total</span> |
| 89 | `PAYMENTTYPE`<span class="ty">smallint?</span> | Ödeme türü<span class="en">Payment type</span> |
| 90 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 91 | `ACCOUNTEDCNT`<span class="ty">smallint?</span> | Muhasebeleştirme sayısı<span class="en">Posting count</span> |
| 92 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 93 | `FROMEXIM`<span class="ty">smallint?</span> | İthalat/İhracat ilişkisi<span class="en">Import - export relation</span> |
| 94 | `FRGTYPCOD`<span class="ty">varchar(13)?</span> | Taşıma türü kodu<span class="en">Transport type code</span> |
| 95 | `EXIMFCTYPE`<span class="ty">smallint?</span> | İthalat/ihracat fiş türü<span class="en">Import/export voucher type</span> |
| 96 | `FROMORDWITHPAY`<span class="ty">smallint?</span> | Ödemeli / ödemesiz sipariş?<span class="en">With payment / without payment from order?</span> |
| 97 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 98 | `WFLOWCRDREF`<span class="ty">int?</span> | İş akış kartı referansı<span class="en">Workflow card reference</span> |
| 99 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 100 | `DEDUCTIONPART1`<span class="ty">smallint?</span> | Tevkifat oranı (pay)<span class="en">Withholding rate (numerator)</span> |
| 101 | `DEDUCTIONPART2`<span class="ty">smallint?</span> | Tevkifat oranı (payda)<span class="en">Withholding rate (denominator)</span> |
| 102 | `TOTALEXADDTAX`<span class="ty">float?</span> |  |
| 103 | `EXACCOUNTED`<span class="ty">smallint?</span> |  |
| 104 | `FROMBANK`<span class="ty">smallint?</span> | Bankadan<span class="en">From bank</span> |
| 105 | `BNTRANSREF`<span class="ty">int?</span> | Banka hareketi referansı<span class="en">Bank transaction reference</span> |
| 106 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 107 | `GRPFIRMTRANS`<span class="ty">smallint?</span> | Grup şirketleri arası işlem<span class="en">Intercompany (group company) transaction</span> |
| 108 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 109 | `CONTROLINFO`<span class="ty">smallint?</span> |  |
| 110 | `POSTRANSFERINFO`<span class="ty">smallint?</span> |  |
| 111 | `TAXFREECHX`<span class="ty">smallint?</span> |  |
| 112 | `PASSPORTNO`<span class="ty">varchar(51)?</span> | Pasaport numarası<span class="en">Passport number</span> |
| 113 | `CREDITCARDNO`<span class="ty">varchar(17)?</span> | Kredi kartı numarası<span class="en">Credit card number</span> |
| 114 | `INEFFECTIVECOST`<span class="ty">smallint?</span> |  |
| 115 | `REFLECTED`<span class="ty">smallint?</span> | Yansıtıldı<span class="en">Reflected</span> |
| 116 | `REFLACCFICHEREF`<span class="ty">int?</span> | Yansıtma muhasebe fişi referansı<span class="en">Reflection accounting voucher reference</span> |
| 117 | `CANCELLEDREFLACC`<span class="ty">smallint?</span> |  |
| 118 | `CREDITCARDNUM`<span class="ty">varchar(17)?</span> | Kredi kartı numarası<span class="en">Credit card number</span> |
| 119 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 120 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 121 | `CANTCREDEDUCT`<span class="ty">smallint?</span> |  |
| 122 | `ENTRUST`<span class="ty">smallint?</span> |  |
| 123 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 124 | `EINVOICE`<span class="ty">smallint?</span> | E-Fatura<span class="en">E-Invoice</span> |
| 125 | `PROFILEID`<span class="ty">smallint?</span> | E-Fatura profili<span class="en">E-Invoice profile</span> |
| 126 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 127 | `ESTATUS`<span class="ty">smallint?</span> | E-Belge durumu<span class="en">E-Document status</span> |
| 128 | `ESTARTDATE`<span class="ty">datetime?</span> | Fatura dönemi başlangıç tarihi<span class="en">Invoice period start date</span> |
| 129 | `EENDDATE`<span class="ty">datetime?</span> | Fatura dönemi bitiş tarihi<span class="en">Invoice period end date</span> |
| 130 | `EDESCRIPTION`<span class="ty">varchar(51)?</span> | Fatura dönemi açıklaması<span class="en">Invoice period description</span> |
| 131 | `EDURATION`<span class="ty">float?</span> | Fatura dönemi süresi<span class="en">Invoice period duration</span> |
| 132 | `EDURATIONTYPE`<span class="ty">smallint?</span> | Fatura dönemi süre birimi<span class="en">Invoice period duration unit</span> |
| 133 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |
| 134 | `DISTADJPRICEUFRS`<span class="ty">float?</span> |  |
| 135 | `COSFCREFUFRS`<span class="ty">int?</span> | Satış maliyeti muhasebe fişi referansı (UFRS)<span class="en">Cost of sales accounting voucher reference (IFRS)</span> |
| 136 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 137 | `TOTALSERVICES`<span class="ty">float?</span> | Hizmetler toplamı<span class="en">Total services</span> |
| 138 | `FROMLEASING`<span class="ty">smallint?</span> | Leasing işleminden oluşturuldu<span class="en">Created from leasing</span> |
| 139 | `CANCELEXP`<span class="ty">varchar(251)?</span> | İptal açıklaması<span class="en">Cancellation explanation</span> |
| 140 | `UNDOEXP`<span class="ty">varchar(251)?</span> |  |
| 141 | `VATEXCEPTREASON`<span class="ty">varchar(201)?</span> | KDV istisna sebebi<span class="en">VAT exemption reason</span> |
| 142 | `CAMPAIGNCODE`<span class="ty">varchar(25)?</span> | Kampanya kodu<span class="en">Campaign code</span> |
| 143 | `CANCELDESPSINV`<span class="ty">smallint?</span> |  |
| 144 | `FROMEXCHDIFF`<span class="ty">smallint?</span> | Kur farkı işleminden oluşturuldu<span class="en">Created from exchange difference process</span> |
| 145 | `EXIMVAT`<span class="ty">smallint?</span> |  |
| 146 | `SERIALCODE`<span class="ty">varchar(17)?</span> |  |
| 147 | `APPCLDEDUCTLIM`<span class="ty">smallint?</span> |  |
| 148 | `EINVOICETYP`<span class="ty">smallint?</span> | E-Fatura tipi<span class="en">E-Invoice type</span> |
| 149 | `VATEXCEPTCODE`<span class="ty">varchar(11)?</span> | KDV istisna kodu<span class="en">VAT exemption code</span> |
| 150 | `OFFERREF`<span class="ty">int?</span> | Teklif referansı<span class="en">Offer reference</span> |
| 151 | `ATAXEXCEPTREASON`<span class="ty">varchar(201)?</span> | Ek vergi istisna nedeni<span class="en">Additional tax exemption reason</span> |
| 152 | `ATAXEXCEPTCODE`<span class="ty">varchar(11)?</span> | Ek vergi istisna kodu<span class="en">Additional tax exemption code</span> |
| 153 | `FROMSTAFFOTHEREX`<span class="ty">smallint?</span> |  |
| 154 | `NOCALCULATE`<span class="ty">smallint?</span> |  |
| 155 | `INSTEADOFDESP`<span class="ty">smallint?</span> | İrsaliye yerine geçer<span class="en">Replaces dispatch note</span> |
| 156 | `OKCFICHE`<span class="ty">smallint?</span> | ÖKC fişi<span class="en">Cash register (ÖKC) receipt</span> |
| 157 | `CANCELDATE`<span class="ty">datetime?</span> | İptal tarihi<span class="en">Cancellation date</span> |
| 158 | `FRGTYPDESC`<span class="ty">varchar(251)?</span> | Taşıma türü açıklaması<span class="en">Transport type description</span> |
| 159 | `MARKREF`<span class="ty">int?</span> |  |
| 160 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 161 | `DELIVERCODE`<span class="ty">varchar(11)?</span> | Teslimat kodu<span class="en">Delivery code</span> |
| 162 | `ACCEPTEINVPUBLIC`<span class="ty">smallint?</span> |  |
| 163 | `PUBLICBNACCREF`<span class="ty">int?</span> |  |
| 164 | `TYPECODE`<span class="ty">varchar(5)?</span> |  |
| 165 | `FUTMNTHYREXPINC`<span class="ty">smallint?</span> |  |
| 166 | `DOCDETAIL`<span class="ty">smallint?</span> |  |
| 167 | `CALCADDTAXVATSEP`<span class="ty">smallint?</span> |  |
| 168 | `ESENDDATE`<span class="ty">datetime?</span> | E-Belge gönderim tarihi<span class="en">E-Document sending date</span> |
| 169 | `ELECTDOC`<span class="ty">smallint?</span> | Elektronik belge<span class="en">Electronic document</span> |
| 170 | `NOTIFYCRDREF`<span class="ty">int?</span> |  |
| 171 | `GIBACCFICHEREF`<span class="ty">int?</span> |  |
| 172 | `FROMINTEGTYPE`<span class="ty">smallint?</span> |  |
| 173 | `EPRINTCNT`<span class="ty">smallint?</span> | E-Belge yazdırılma sayısı<span class="en">E-Document print count</span> |
| 174 | `CLNOTREFLAACCREF`<span class="ty">int?</span> | Cari hesaba yansıtılmayan fiş için muhasebe hesabı referansı<span class="en">GL account reference when not reflected to the account</span> |
| 175 | `CLNOTREFLACNTRREF`<span class="ty">int?</span> | Cari hesaba yansıtılmayan fiş için karşı muhasebe hesabı referansı<span class="en">Counter GL account reference when not reflected to the account</span> |
| 176 | `RIGHTOFRETURNTYP`<span class="ty">varchar(4)?</span> |  |
| 177 | `ORDFICHECMREF`<span class="ty">int?</span> |  |
| 178 | `ESENDTIME`<span class="ty">int?</span> | E-Belge gönderim saati<span class="en">E-Document sending time</span> |
| 179 | `COSFCREFINFL`<span class="ty">int?</span> | Satış maliyeti muhasebe fişi referansı (enflasyon muhasebesi)<span class="en">Cost of sales accounting voucher reference (inflation accounting)</span> |
| 180 | `VATCNTEX`<span class="ty">smallint?</span> |  |
| 181 | `IDISSHIPNO`<span class="ty">varchar(251)?</span> |  |
| 182 | `YTBDATE`<span class="ty">datetime?</span> | Yatırım teşvik belgesi tarihi<span class="en">Investment incentive certificate date</span> |
| 183 | `YTBNO`<span class="ty">varchar(7)?</span> | Yatırım teşvik belgesi numarası<span class="en">Investment incentive certificate number</span> |
| 184 | `RECEIPT`<span class="ty">smallint?</span> |  |

## Kod değerleri

### GRPCODE

*Fiş grubu. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#stfiche-grpcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Satınalma<span class="en">Purchasing</span> |
| 2 | Satış<span class="en">Sales</span> |
| 3 | Malzeme yönetimi<span class="en">Materials management</span> |

</div>

### TRCODE

*Fatura türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#invoice-trcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Satınalma faturası<span class="en">Purchase invoice</span> |
| 2 | Perakende satış iade faturası<span class="en">Retail sales return invoice</span> |
| 3 | Toptan satış iade faturası<span class="en">Wholesale return invoice</span> |
| 4 | Alınan hizmet faturası<span class="en">Purchased service invoice</span> |
| 5 | Alınan proforma fatura<span class="en">Purchase proforma invoice</span> |
| 6 | Satınalma iade faturası<span class="en">Purchase return invoice</span> |
| 7 | Perakende satış faturası<span class="en">Retail sales invoice</span> |
| 8 | Toptan satış faturası<span class="en">Wholesale invoice</span> |
| 9 | Verilen hizmet faturası<span class="en">Sold service invoice</span> |
| 10 | Verilen proforma fatura<span class="en">Sales proforma invoice</span> |
| 13 | Satınalma fiyat farkı faturası<span class="en">Purchase price difference invoice</span> |
| 14 | Satış fiyat farkı faturası<span class="en">Sales price difference invoice</span> |
| 26 | Müstahsil makbuzu<span class="en">Producer receipt</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `RECVREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `KASTRANSREF` | [KSLINES](LG_XXX_YY_KSLINES.md) | `LOGICALREF` |  |
| `PAYDEFREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `ACCFICHEREF` | [EMFICHE](LG_XXX_YY_EMFICHE.md) | `LOGICALREF` |  |
| `ADDEXPACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `ADDEXPCENTREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `SALESMANREF` | L_SLSMAN | `LOGICALREF` |  |
| `SHIPINFOREF` | [SHIPINFO](LG_XXX_SHIPINFO.md) | `LOGICALREF` |  |
| `DISTORDERREF` | [DISTORD](LG_XXX_YY_DISTORD.md) | `LOGICALREF` |  |
| `COSTOFSALEFCREF` | [EMFICHE](LG_XXX_YY_EMFICHE.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |
| `WFLOWCRDREF` | [WFTASK](LG_XXX_WFTASK.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_INVOICE_I1 | evet | `LOGICALREF` |
| I021_06_INVOICE_I10 |  | `DATE_`, `TRCODE`, `FICHENO` |
| I021_06_INVOICE_I11 |  | `GRPCODE`, `EXIMFCTYPE` |
| I021_06_INVOICE_I12 |  | `CANCELLED`, `ENTRUST` |
| I021_06_INVOICE_I13 |  | `GRPCODE`, `FICHENO`, `TRCODE` |
| I021_06_INVOICE_I14 |  | `GLOBALID` |
| I021_06_INVOICE_I15 |  | `GUID` |
| I021_06_INVOICE_I16 |  | `TRCODE`, `GUID` |
| I021_06_INVOICE_I17 |  | `BNTRANSREF` |
| I021_06_INVOICE_I2 | evet | `GRPCODE`, `TRCODE`, `FICHENO` |
| I021_06_INVOICE_I3 |  | `GRPCODE`, `DATE_`, `TIME_`, `TRCODE` |
| I021_06_INVOICE_I4 | evet | `TRCODE`, `FICHENO` |
| I021_06_INVOICE_I5 |  | `DATE_`, `TIME_`, `TRCODE` |
| I021_06_INVOICE_I6 |  | `ACCFICHEREF` |
| I021_06_INVOICE_I7 |  | `CLIENTREF`, `DATE_`, `TIME_` |
| I021_06_INVOICE_I8 |  | `SALESMANREF`, `DATE_`, `TIME_` |
| I021_06_INVOICE_I9 |  | `GRPCODE`, `CLIENTREF`, `DATE_`, `TIME_` |
| IX_BRANCH_GRPCODE_ACCOUNTED_DATE_ |  | `BRANCH`, `GRPCODE`, `ACCOUNTED`, `DATE_` |
| IX_FICHENO |  | `FICHENO` · INCLUDE `BRANCH`, `SOURCEINDEX` |
| IX_SOURCEINDEX |  | `SOURCEINDEX` · INCLUDE `BRANCH`, `CYPHCODE`, `CLIENTREF`, `TRNET`, `DATE_`, `TRCURR`, `FICHENO`, `TOTALVAT`, `SPECODE`, `SALESMANREF`, `GRPCODE`, `REPORTNET`, `DOCODE` |
