---
hide:
  - navigation
---

# STFICHE

<p class="lede">Malzeme fişleri<span class="en">Item slips</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_STFICHE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>182</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | [`GRPCODE`](#grpcode)<span class="ty">smallint?</span> | Fiş modül grubu<span class="en">Slip module group</span> |
| 3 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 4 | [`IOCODE`](#iocode)<span class="ty">smallint?</span> | Girdi/Çıktı kodu<span class="en">Input / output code</span> |
| 5 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 6 | `DATE_`<span class="ty">datetime?</span> | Fiş tarihi<span class="en">Voucher date</span> |
| 7 | `FTIME`<span class="ty">int?</span> | Fiş zamanı<span class="en">Voucher time</span> |
| 8 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 9 | `INVNO`<span class="ty">varchar(17)?</span> | Fatura numarası<span class="en">Invoice number</span> |
| 10 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 11 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 12 | `INVOICEREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoice reference</span> |
| 13 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Customer/vendor account reference</span> |
| 14 | `RECVREF`<span class="ty">int?</span> | Sevkiyat cari hesabı referansı<span class="en">Ship-to account reference</span> |
| 15 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 16 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 17 | `PRODORDERREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 18 | `PORDERFICHENO`<span class="ty">varchar(17)?</span> | Üretim emri fiş numarası<span class="en">Production order voucher number</span> |
| 19 | `SOURCETYPE`<span class="ty">smallint?</span> | Kaynak türü<span class="en">Source type</span> |
| 20 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 21 | `SOURCEWSREF`<span class="ty">int?</span> | Kaynak iş istasyonu referansı<span class="en">Source workstation reference</span> |
| 22 | `SOURCEPOLNREF`<span class="ty">int?</span> | Kaynak iş emri referansı<span class="en">Source work order reference</span> |
| 23 | `SOURCECOSTGRP`<span class="ty">smallint?</span> | Kaynak ambar maliyet grubu<span class="en">Source warehouse cost group</span> |
| 24 | `DESTTYPE`<span class="ty">smallint?</span> | Hedef türü<span class="en">Target type</span> |
| 25 | `DESTINDEX`<span class="ty">smallint?</span> | Hedef ambar numarası<span class="en">Target warehouse number</span> |
| 26 | `DESTWSREF`<span class="ty">int?</span> | Hedef iş istasyonu referansı<span class="en">Target workstation reference</span> |
| 27 | `DESTPOLNREF`<span class="ty">int?</span> | Hedef iş emri referansı<span class="en">Target work order reference</span> |
| 28 | `DESTCOSTGRP`<span class="ty">smallint?</span> | Hedef ambar maliyet grubu<span class="en">Target warehouse cost group</span> |
| 29 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 30 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 31 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 32 | `COMPBRANCH`<span class="ty">smallint?</span> | Giriş işyeri (ambar transfer fişleri)<span class="en">Receiving division (warehouse transfer slips)</span> |
| 33 | `COMPDEPARTMENT`<span class="ty">smallint?</span> | Giriş bölümü (ambar transfer fişleri)<span class="en">Receiving department (warehouse transfer slips)</span> |
| 34 | `COMPFACTORY`<span class="ty">smallint?</span> | Giriş fabrikası (ambar transfer fişleri)<span class="en">Receiving factory (warehouse transfer slips)</span> |
| 35 | `PRODSTAT`<span class="ty">smallint?</span> | Fiş durumu<span class="en">Voucher status</span> |
| 36 | `DEVIR`<span class="ty">smallint?</span> | Açılış<span class="en">Opening</span> |
| 37 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 38 | `BILLED`<span class="ty">smallint?</span> | Faturalanmış<span class="en">Billed</span> |
| 39 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 40 | `UPDCURR`<span class="ty">smallint?</span> | (Bayi kullanımı için)<span class="en">Internal usage</span> |
| 41 | `INUSE`<span class="ty">smallint?</span> | Kullanımda<span class="en">In use</span> |
| 42 | `INVKIND`<span class="ty">smallint?</span> | Fatura türü<span class="en">Invoice type</span> |
| 43 | `ADDDISCOUNTS`<span class="ty">float?</span> | Ek indirimler<span class="en">Additional discounts</span> |
| 44 | `TOTALDISCOUNTS`<span class="ty">float?</span> | Toplam indirimler<span class="en">Total discounts</span> |
| 45 | `TOTALDISCOUNTED`<span class="ty">float?</span> | İndirimler satır toplamı<span class="en">Total after line discounts</span> |
| 46 | `ADDEXPENSES`<span class="ty">float?</span> | Ek masraflar<span class="en">Additional surcharges</span> |
| 47 | `TOTALEXPENSES`<span class="ty">float?</span> | Toplam masraflar<span class="en">Total surcharges</span> |
| 48 | `TOTALDEPOZITO`<span class="ty">float?</span> | Toplam depozito<span class="en">Total deposit</span> |
| 49 | `TOTALPROMOTIONS`<span class="ty">float?</span> | Toplam promosyonlar<span class="en">Total promotions</span> |
| 50 | `TOTALVAT`<span class="ty">float?</span> | Toplam KDV<span class="en">Total VAT</span> |
| 51 | `GROSSTOTAL`<span class="ty">float?</span> | Brüt toplam<span class="en">Gross total</span> |
| 52 | `NETTOTAL`<span class="ty">float?</span> | Net toplam<span class="en">Net total</span> |
| 53 | `GENEXP1`<span class="ty">varchar(51)?</span> | Genel açıklama 1<span class="en">General explanation 1</span> |
| 54 | `GENEXP2`<span class="ty">varchar(51)?</span> | Genel açıklama 2<span class="en">General explanation 2</span> |
| 55 | `GENEXP3`<span class="ty">varchar(51)?</span> | Genel açıklama 3<span class="en">General explanation 3</span> |
| 56 | `GENEXP4`<span class="ty">varchar(51)?</span> | Genel açıklama 4<span class="en">General explanation 4</span> |
| 57 | `GENEXP5`<span class="ty">varchar(51)?</span> | Genel açıklama 5<span class="en">General explanation 5</span> |
| 58 | `GENEXP6`<span class="ty">varchar(51)?</span> | Genel açıklama 6<span class="en">General explanation 6</span> |
| 59 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 60 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 61 | `EXTENREF`<span class="ty">int?</span> |  |
| 62 | `PAYDEFREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 63 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 64 | `FICHECNT`<span class="ty">smallint?</span> | Faturalanacak irsaliye<span class="en">Dispatch that which in order to invoice</span> |
| 65 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 66 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 67 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 68 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 69 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 70 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 71 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 72 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 73 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 74 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 75 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 76 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 77 | `CANCELLEDACC`<span class="ty">smallint?</span> | Muhasebeleştirme iptal edildi<span class="en">Accounting posting cancelled</span> |
| 78 | `SHPTYPCOD`<span class="ty">varchar(13)?</span> | Teslimat şekli<span class="en">Delivery type</span> |
| 79 | `SHPAGNCOD`<span class="ty">varchar(13)?</span> | Taşıyıcı kodu<span class="en">Carrier code</span> |
| 80 | `TRACKNR`<span class="ty">varchar(65)?</span> | Paket/Koli no<span class="en">Parcel/Item number</span> |
| 81 | `GENEXCTYP`<span class="ty">smallint?</span> |  |
| 82 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 83 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 84 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 85 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 86 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 87 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 88 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 89 | `SHIPINFOREF`<span class="ty">int?</span> | Teslimat bilgisi referansı<span class="en">Delivery information reference</span> |
| 90 | `DISTORDERREF`<span class="ty">int?</span> | Dağıtım emri referansı<span class="en">Distribution order reference</span> |
| 91 | `SENDCNT`<span class="ty">smallint?</span> | Gönderim sayısı<span class="en">Send count</span> |
| 92 | `DLVCLIENT`<span class="ty">smallint?</span> | Teslimat adresi müşteri tipi<span class="en">Delivery address client type</span> |
| 93 | `DOCTRACKINGNR`<span class="ty">varchar(21)?</span> | Belge izleme numarası<span class="en">Document tracking number</span> |
| 94 | `ADDTAXCALC`<span class="ty">smallint?</span> | Hesaplanan ek vergi<span class="en">Additional tax calculated</span> |
| 95 | `TOTALADDTAX`<span class="ty">float?</span> | Ek vergi toplamı<span class="en">Additional tax total</span> |
| 96 | `UGIRTRACKINGNO`<span class="ty">varchar(17)?</span> | Üretimden giriş fişi bağlantılı izleme numarası<span class="en">Tracking number related input from production voucher</span> |
| 97 | `QPRODFCREF`<span class="ty">int?</span> | Hızlı üretim fişi referansı<span class="en">Quick production slip reference</span> |
| 98 | `VAACCREF`<span class="ty">int?</span> | Genel muhasebe hesapları referansı<span class="en">General ledger accounts reference</span> |
| 99 | `VACENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 100 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 101 | `FROMEXIM`<span class="ty">smallint?</span> | İthalat - ihracat ilişkisi<span class="en">Imports - export relation</span> |
| 102 | `FRGTYPCOD`<span class="ty">varchar(13)?</span> | Nakliye türü kodu (ithalat/ihracat)<span class="en">Freight type code (import/export)</span> |
| 103 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 104 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 105 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 106 | `EXIMWHFCREF`<span class="ty">int?</span> | İthalat / ihracat ambar fişi referansı<span class="en">Import / export warehouse slip reference</span> |
| 107 | `EXIMFCTYPE`<span class="ty">smallint?</span> | İthalat / ihracat fiş türü<span class="en">Foreign trade slip type</span> |
| 108 | `MAINSTFCREF`<span class="ty">int?</span> | Ana malzeme fişi referansı<span class="en">Main item voucher reference</span> |
| 109 | `FROMORDWITHPAY`<span class="ty">smallint?</span> | Ödemeli siparişten oluşturuldu<span class="en">Created from an order with payment</span> |
| 110 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 111 | `WFLOWCRDREF`<span class="ty">int?</span> | İş akış kartı referansı<span class="en">Workflow card reference</span> |
| 112 | `STATUS`<span class="ty">smallint?</span> | Durumu<span class="en">Status</span> |
| 113 | `UPDTRCURR`<span class="ty">smallint?</span> | Aktarımda işlem dövizi güncellenecek<span class="en">Transaction currency will be updated on transfer</span> |
| 114 | `TOTALEXADDTAX`<span class="ty">float?</span> |  |
| 115 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 116 | `DEDUCTIONPART1`<span class="ty">smallint?</span> | Tevkifat oranı (pay)<span class="en">Withholding rate (numerator)</span> |
| 117 | `DEDUCTIONPART2`<span class="ty">smallint?</span> | Tevkifat oranı (payda)<span class="en">Withholding rate (denominator)</span> |
| 118 | `GRPFIRMTRANS`<span class="ty">smallint?</span> | Grup şirketleri arası işlem<span class="en">Intercompany (group company) transaction</span> |
| 119 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 120 | `DISPSTATUS`<span class="ty">smallint?</span> |  |
| 121 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 122 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 123 | `CANTCREDEDUCT`<span class="ty">smallint?</span> |  |
| 124 | `SHIPDATE`<span class="ty">datetime?</span> | Sevk tarihi<span class="en">Shipment date</span> |
| 125 | `SHIPTIME`<span class="ty">int?</span> | Sevk saati<span class="en">Shipment time</span> |
| 126 | `ENTRUSTDEVIR`<span class="ty">smallint?</span> |  |
| 127 | `RELTRANSFCREF`<span class="ty">int?</span> | İlişkili fiş referansı<span class="en">Related slip reference</span> |
| 128 | `FROMTRANSFER`<span class="ty">smallint?</span> |  |
| 129 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 130 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 131 | `COMPSTFCREF`<span class="ty">int?</span> |  |
| 132 | `COMPINVREF`<span class="ty">int?</span> |  |
| 133 | `TOTALSERVICES`<span class="ty">float?</span> | Hizmetler toplamı<span class="en">Total services</span> |
| 134 | `CAMPAIGNCODE`<span class="ty">varchar(25)?</span> | Kampanya kodu<span class="en">Campaign code</span> |
| 135 | `OFFERREF`<span class="ty">int?</span> | Teklif referansı<span class="en">Offer reference</span> |
| 136 | `EINVOICETYP`<span class="ty">smallint?</span> | E-Fatura tipi<span class="en">E-Invoice type</span> |
| 137 | `EINVOICE`<span class="ty">smallint?</span> | E-Fatura<span class="en">E-Invoice</span> |
| 138 | `NOCALCULATE`<span class="ty">smallint?</span> |  |
| 139 | `PRODORDERTYP`<span class="ty">smallint?</span> |  |
| 140 | `QPRODFCTYP`<span class="ty">smallint?</span> |  |
| 141 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 142 | `PRDORDSLPLNRESERVE`<span class="ty">smallint?</span> |  |
| 143 | `CONTROLINFO`<span class="ty">smallint?</span> |  |
| 144 | `EDESPATCH`<span class="ty">smallint?</span> | E-İrsaliye<span class="en">E-Despatch</span> |
| 145 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 146 | `DOCTIME`<span class="ty">int?</span> | Belge saati<span class="en">Document time</span> |
| 147 | `EDESPSTATUS`<span class="ty">smallint?</span> | E-İrsaliye durumu<span class="en">E-Despatch status</span> |
| 148 | `PROFILEID`<span class="ty">smallint?</span> | E-Belge profili<span class="en">E-Document profile</span> |
| 149 | `DELIVERYCODE`<span class="ty">varchar(11)?</span> | Teslimat kodu<span class="en">Delivery code</span> |
| 150 | `DESTSTATUS`<span class="ty">smallint?</span> |  |
| 151 | `CANCELEXP`<span class="ty">varchar(251)?</span> | İptal açıklaması<span class="en">Cancellation explanation</span> |
| 152 | `UNDOEXP`<span class="ty">varchar(251)?</span> |  |
| 153 | `CANCELDATE`<span class="ty">datetime?</span> | İptal tarihi<span class="en">Cancellation date</span> |
| 154 | `CREATEWHERE`<span class="ty">smallint?</span> |  |
| 155 | `PUBLICBNACCREF`<span class="ty">int?</span> |  |
| 156 | `ACCEPTEINVPUBLIC`<span class="ty">smallint?</span> |  |
| 157 | `VATEXCEPTCODE`<span class="ty">varchar(11)?</span> | KDV istisna kodu<span class="en">VAT exemption code</span> |
| 158 | `VATEXCEPTREASON`<span class="ty">varchar(201)?</span> | KDV istisna sebebi<span class="en">VAT exemption reason</span> |
| 159 | `ATAXEXCEPTCODE`<span class="ty">varchar(11)?</span> | Ek vergi istisna kodu<span class="en">Additional tax exemption code</span> |
| 160 | `ATAXEXCEPTREASON`<span class="ty">varchar(201)?</span> | Ek vergi istisna nedeni<span class="en">Additional tax exemption reason</span> |
| 161 | `TAXFREECHX`<span class="ty">smallint?</span> |  |
| 162 | `MNTORDERFREF`<span class="ty">int?</span> | Bakım iş emri referansı<span class="en">Maintenance order reference</span> |
| 163 | `PRINTEDDESPFCNO`<span class="ty">varchar(17)?</span> |  |
| 164 | `OKCFICHE`<span class="ty">smallint?</span> | ÖKC fişi<span class="en">Cash register (ÖKC) receipt</span> |
| 165 | `ESENDDATE`<span class="ty">datetime?</span> | E-Belge gönderim tarihi<span class="en">E-Document sending date</span> |
| 166 | `NOTIFYCRDREF`<span class="ty">int?</span> |  |
| 167 | `CANCELLEDINVREF1`<span class="ty">int?</span> |  |
| 168 | `CANCELLEDINVREF2`<span class="ty">int?</span> |  |
| 169 | `CANCELLEDINVREF3`<span class="ty">int?</span> |  |
| 170 | `CANCELLEDINVREF4`<span class="ty">int?</span> |  |
| 171 | `FROMINTEGTYPE`<span class="ty">smallint?</span> |  |
| 172 | `FROMINTEGREF`<span class="ty">int?</span> |  |
| 173 | `EPRINTCNT`<span class="ty">smallint?</span> | E-Belge yazdırılma sayısı<span class="en">E-Document print count</span> |
| 174 | `CLNOTREFLAACCREF`<span class="ty">int?</span> | Cari hesaba yansıtılmayan fiş için muhasebe hesabı referansı<span class="en">GL account reference when not reflected to the account</span> |
| 175 | `CLNOTREFLACNTRREF`<span class="ty">int?</span> | Cari hesaba yansıtılmayan fiş için karşı muhasebe hesabı referansı<span class="en">Counter GL account reference when not reflected to the account</span> |
| 176 | `PAYERCRPROVIDER`<span class="ty">varchar(101)?</span> |  |
| 177 | `PAYERCRKEY`<span class="ty">varchar(21)?</span> |  |
| 178 | `FORENTRUST`<span class="ty">smallint?</span> |  |
| 179 | `ORDFICHECMREF`<span class="ty">int?</span> |  |
| 180 | `ESENDTIME`<span class="ty">int?</span> | E-Belge gönderim saati<span class="en">E-Document sending time</span> |
| 181 | `ORDFICHEREF2`<span class="ty">int?</span> |  |
| 182 | `IDISSHIPNO`<span class="ty">varchar(11)?</span> |  |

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

*Malzeme fişi ve irsaliye türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#stfiche-trcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Satınalma irsaliyesi<span class="en">Purchase dispatch note</span> |
| 2 | Perakende satış iade irsaliyesi<span class="en">Retail sales return dispatch note</span> |
| 3 | Toptan satış iade irsaliyesi<span class="en">Wholesale return dispatch note</span> |
| 4 | Konsinye çıkış iade irsaliyesi<span class="en">Consignment-out return dispatch note</span> |
| 5 | Konsinye giriş irsaliyesi<span class="en">Consignment-in dispatch note</span> |
| 6 | Satınalma iade irsaliyesi<span class="en">Purchase return dispatch note</span> |
| 7 | Perakende satış irsaliyesi<span class="en">Retail sales dispatch note</span> |
| 8 | Toptan satış irsaliyesi<span class="en">Wholesale dispatch note</span> |
| 9 | Konsinye çıkış irsaliyesi<span class="en">Consignment-out dispatch note</span> |
| 10 | Konsinye giriş iade irsaliyesi<span class="en">Consignment-in return dispatch note</span> |
| 11 | Fire fişi<span class="en">Scrap slip</span> |
| 12 | Sarf fişi<span class="en">Consumption slip</span> |
| 13 | Üretimden giriş fişi<span class="en">Production receipt slip</span> |
| 14 | Devir fişi<span class="en">Carry-over slip</span> |
| 25 | Ambar fişi (ambarlar arası transfer)<span class="en">Warehouse transfer slip</span> |
| 26 | Müstahsil irsaliyesi<span class="en">Producer dispatch note</span> |
| 50 | Sayım fazlası fişi<span class="en">Stock count surplus slip</span> |
| 51 | Sayım eksiği fişi<span class="en">Stock count shortage slip</span> |

</div>

### IOCODE

*Fiş giriş/çıkış yönü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#stfiche-iocode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Giriş<span class="en">Inbound</span> |
| 2 | Ambar transferi<span class="en">Warehouse transfer</span> |
| 3 | Çıkış<span class="en">Outbound</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `INVOICEREF` | [INVOICE](LG_XXX_YY_INVOICE.md) | `LOGICALREF` |  |
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `RECVREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PRODORDERREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |
| `SOURCEWSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `SOURCEPOLNREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `DESTWSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `DESTPOLNREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `PAYDEFREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `ACCFICHEREF` | [EMFICHE](LG_XXX_YY_EMFICHE.md) | `LOGICALREF` |  |
| `SALESMANREF` | L_SLSMAN | `LOGICALREF` |  |
| `SHIPINFOREF` | [SHIPINFO](LG_XXX_SHIPINFO.md) | `LOGICALREF` |  |
| `DISTORDERREF` | [DISTORD](LG_XXX_YY_DISTORD.md) | `LOGICALREF` |  |
| `VAACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `VACENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |
| `WFLOWCRDREF` | [WFTASK](LG_XXX_WFTASK.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_STFICHE_I1 | evet | `LOGICALREF` |
| I021_06_STFICHE_I10 |  | `SOURCEPOLNREF`, `TRCODE` |
| I021_06_STFICHE_I11 |  | `DESTPOLNREF`, `TRCODE` |
| I021_06_STFICHE_I12 |  | `ORGLOGICREF`, `SITEID` |
| I021_06_STFICHE_I13 |  | `PRODORDERREF`, `GRPCODE`, `DATE_`, `FTIME`, `IOCODE`, `TRCODE` |
| I021_06_STFICHE_I14 |  | `SOURCEPOLNREF`, `PRODSTAT`, `TRCODE` |
| I021_06_STFICHE_I15 | evet | `ORGLOGICREF`, `LOGICALREF`, `SITEID` |
| I021_06_STFICHE_I16 |  | `MAINSTFCREF` |
| I021_06_STFICHE_I17 |  | `GRPCODE`, `DOCODE` |
| I021_06_STFICHE_I18 |  | `STATUS`, `DISPSTATUS` |
| I021_06_STFICHE_I19 |  | `GRPCODE`, `FICHENO`, `TRCODE` |
| I021_06_STFICHE_I2 | evet | `GRPCODE`, `TRCODE`, `FICHENO` |
| I021_06_STFICHE_I20 |  | `GLOBALID` |
| I021_06_STFICHE_I21 |  | `GUID` |
| I021_06_STFICHE_I22 |  | `CLIENTREF`, `TRCODE`, `DATE_`, `FTIME` |
| I021_06_STFICHE_I3 |  | `GRPCODE`, `DATE_`, `FTIME`, `IOCODE`, `TRCODE` |
| I021_06_STFICHE_I4 |  | `INVOICEREF`, `FICHECNT` |
| I021_06_STFICHE_I5 | evet | `TRCODE`, `FICHENO` |
| I021_06_STFICHE_I6 |  | `DATE_`, `FTIME`, `IOCODE`, `TRCODE` |
| I021_06_STFICHE_I7 |  | `ACCFICHEREF` |
| I021_06_STFICHE_I8 |  | `SALESMANREF`, `DATE_`, `FTIME` |
| I021_06_STFICHE_I9 |  | `PRODORDERREF` |
| IX_EDESPATCH_FICHENO |  | `EDESPATCH`, `FICHENO` · INCLUDE `GRPCODE`, `TRCODE` |
| IX_EDESPATCH_PRINTEDDESPFCNO |  | `EDESPATCH`, `PRINTEDDESPFCNO` · INCLUDE `GRPCODE`, `TRCODE` |
| LG_XXX_YY_STFICHE_TRCODE_BRANCH_FICHENO_SOURCEINDEX_CAPIBLOCK_CREADEDDATE |  | `TRCODE`, `BRANCH`, `FICHENO`, `SOURCEINDEX`, `CAPIBLOCK_CREADEDDATE` · INCLUDE `CLIENTREF`, `DOCODE`, `DATE_` |
