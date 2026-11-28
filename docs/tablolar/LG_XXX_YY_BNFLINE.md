---
hide:
  - navigation
---

# BNFLINE

<p class="lede">Banka hareketleri<span class="en">Bank transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_BNFLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>179</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BANKREF`<span class="ty">int?</span> | Banka referansı<span class="en">Bank reference</span> |
| 3 | `BNACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 4 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account receivable / payable reference</span> |
| 5 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 6 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 7 | `BNACCOUNTREF`<span class="ty">int?</span> | Banka genel muhasebe hesabı referansı<span class="en">Bank general ledger account reference</span> |
| 8 | `BNCENTERREF`<span class="ty">int?</span> | Banka masraf merkezi referansı<span class="en">Bank cost center reference</span> |
| 9 | `VIRMANREF`<span class="ty">int?</span> | Virman satırı referansı<span class="en">Transfer line reference</span> |
| 10 | `SOURCEFREF`<span class="ty">int?</span> | Bağlı fiş referansı<span class="en">Parent voucher reference</span> |
| 11 | `TRANSTYPE`<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 12 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 13 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 14 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 15 | [`SIGN`](#sign)<span class="ty">smallint?</span> | Borç/Alacak işareti<span class="en">Debit / credit sign</span> |
| 16 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 17 | [`MODULENR`](#modulenr)<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 18 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 19 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 20 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 21 | `TRANNO`<span class="ty">varchar(17)?</span> | Hareket numarası<span class="en">Transaction number</span> |
| 22 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 23 | `LINEEXP`<span class="ty">varchar(201)?</span> | Açıklama<span class="en">Description</span> |
| 24 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 25 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 26 | `AMOUNT`<span class="ty">float?</span> | Tutar<span class="en">Amount</span> |
| 27 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 28 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 29 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 30 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 31 | `EXTENREF`<span class="ty">int?</span> |  |
| 32 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 33 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 34 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 35 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 36 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 37 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 38 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 39 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 40 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 41 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 42 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 43 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 44 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 45 | `CLBNBRANCHNO`<span class="ty">varchar(17)?</span> | Cari hesap banka şube numarası<span class="en">Bank branch number of the account</span> |
| 46 | `CLBNACCOUNTNO`<span class="ty">varchar(51)?</span> | Cari hesap banka hesap numarası<span class="en">Bank account number of the account</span> |
| 47 | `BNTRACKINGNO`<span class="ty">varchar(51)?</span> | Banka izleme numarası<span class="en">Bank tracking number</span> |
| 48 | `TRNSTATE`<span class="ty">smallint?</span> | Hareket durumu<span class="en">Transaction status</span> |
| 49 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 50 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 51 | `DISCFLAG`<span class="ty">smallint?</span> | İndirim satırı<span class="en">Discount line</span> |
| 52 | `DISCRATE`<span class="ty">float?</span> | İndirim oranı<span class="en">Discount rate</span> |
| 53 | `VATRATE`<span class="ty">float?</span> | KDV oranı<span class="en">VAT rate</span> |
| 54 | `ARCLOSEAMOUNT`<span class="ty">float?</span> |  |
| 55 | `DISCACCREF`<span class="ty">int?</span> | İndirim genel muhasebe hesabı referansı<span class="en">Discount general ledger account reference</span> |
| 56 | `DISCCENREF`<span class="ty">int?</span> | İndirim masraf merkezi referansı<span class="en">Discount cost center reference</span> |
| 57 | `VATRACCREF`<span class="ty">int?</span> | KDV muhasebe hesabı referansı<span class="en">VAT GL account reference</span> |
| 58 | `VATRCENREF`<span class="ty">int?</span> | KDV masraf merkezi referansı<span class="en">VAT cost center reference</span> |
| 59 | `PAYMENTREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 60 | `BANKPROCTYPE`<span class="ty">smallint?</span> | Banka hareket türü<span class="en">Bank transaction type</span> |
| 61 | `BANKPROCCODE`<span class="ty">smallint?</span> | Banka hareket kodu<span class="en">Bank transaction code</span> |
| 62 | `TRANSDUEDATE`<span class="ty">datetime?</span> | Vade tarihi<span class="en">Due date</span> |
| 63 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 64 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 65 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 66 | `OPSTAT`<span class="ty">smallint?</span> | Hareket durumu<span class="en">Transaction status</span> |
| 67 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 68 | `EXIMFICHENO`<span class="ty">varchar(31)?</span> | İthalat/ihracat fiş numarası<span class="en">Import/export voucher number</span> |
| 69 | `BNTRANVATINC`<span class="ty">smallint?</span> | KDV dahil / hariç<span class="en">VAT included / excluded</span> |
| 70 | `BNTRANVATRAT`<span class="ty">float?</span> | KDV oranı<span class="en">VAT rate</span> |
| 71 | `BNTRANVATACCREF`<span class="ty">int?</span> | KDV muhasebe hesabı referansı<span class="en">VAT G/L account reference</span> |
| 72 | `BNTRANVATCENREF`<span class="ty">int?</span> | KDV masraf merkezi referansı<span class="en">VAT cost center reference</span> |
| 73 | `BNTRANVATTOT`<span class="ty">float?</span> | KDV tutarı<span class="en">VAT amount</span> |
| 74 | `CHEQINFO`<span class="ty">varchar(121)?</span> | Çek bilgisi<span class="en">Check info</span> |
| 75 | `EXIMINFOREF`<span class="ty">int?</span> | İthalat/ihracat dosyası referansı<span class="en">Import/export file reference</span> |
| 76 | `EXIMINFOPAR`<span class="ty">float?</span> | Eximbank kredisi paritesi<span class="en">Eximbank loan parity</span> |
| 77 | `EXCREREF`<span class="ty">int?</span> | İhracat kredisi referansı<span class="en">Export credit reference</span> |
| 78 | `CRCARDWZD`<span class="ty">smallint?</span> |  |
| 79 | `COMSTYPE`<span class="ty">smallint?</span> | Komisyon türü<span class="en">Commission type</span> |
| 80 | `PROVISIONREF`<span class="ty">int?</span> |  |
| 81 | `TRANGRPLINENO`<span class="ty">smallint?</span> | İşlem grubu satır numarası<span class="en">Transaction group line number</span> |
| 82 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 83 | `TRANGRPDATE`<span class="ty">datetime?</span> | İşlem grubu tarihi<span class="en">Transaction group date</span> |
| 84 | `TRANGRPNO`<span class="ty">varchar(17)?</span> | İşlem grubu numarası<span class="en">Transaction group number</span> |
| 85 | `BANKREFNR`<span class="ty">varchar(25)?</span> | Banka referans numarası<span class="en">Bank reference number</span> |
| 86 | `CUSTOMDOCNR`<span class="ty">varchar(17)?</span> |  |
| 87 | `DABLNREF`<span class="ty">int?</span> |  |
| 88 | `TRANSREF`<span class="ty">int?</span> |  |
| 89 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 90 | `COLLATROLLREF`<span class="ty">int?</span> | Teminat bordrosu referansı<span class="en">Collateral slip reference</span> |
| 91 | `COLLATTRNREF`<span class="ty">int?</span> | Teminat hareketi referansı<span class="en">Collateral transaction reference</span> |
| 92 | `COLLATCARDREF`<span class="ty">int?</span> | Teminat kartı referansı<span class="en">Collateral card reference</span> |
| 93 | `GRPFIRMTRANS`<span class="ty">smallint?</span> | Grup şirketleri arası işlem<span class="en">Intercompany (group company) transaction</span> |
| 94 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 95 | `BNCRSOURCE`<span class="ty">smallint?</span> |  |
| 96 | `BNCRREF`<span class="ty">int?</span> | Banka kredisi referansı<span class="en">Bank loan reference</span> |
| 97 | `BNCRLNTYPE`<span class="ty">smallint?</span> |  |
| 98 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 99 | `CSTRANSREF`<span class="ty">int?</span> | Çek/senet hareketi referansı<span class="en">Cheque/promissory note transaction reference</span> |
| 100 | `REFLECTED`<span class="ty">smallint?</span> | Yansıtıldı<span class="en">Reflected</span> |
| 101 | `REFLACCFICHEREF`<span class="ty">int?</span> | Yansıtma muhasebe fişi referansı<span class="en">Reflection accounting voucher reference</span> |
| 102 | `IBAN`<span class="ty">varchar(51)?</span> | IBAN numarası<span class="en">IBAN</span> |
| 103 | `BANKBRANCHS`<span class="ty">varchar(25)?</span> | Banka şubesi<span class="en">Bank branch</span> |
| 104 | `BANKACCOUNTS`<span class="ty">varchar(51)?</span> | Banka hesap numarası<span class="en">Bank account number</span> |
| 105 | `COSTOWNER`<span class="ty">smallint?</span> |  |
| 106 | `COSTACCOUNT`<span class="ty">varchar(25)?</span> | Masraf muhasebe hesabı kodu<span class="en">Expense GL account code</span> |
| 107 | `COSTACCREF`<span class="ty">int?</span> | Masraf muhasebe hesabı referansı<span class="en">Expense GL account reference</span> |
| 108 | `COSTTOT`<span class="ty">float?</span> | Masraf toplamı<span class="en">Expense total</span> |
| 109 | `BSMVTOT`<span class="ty">float?</span> | BSMV tutarı<span class="en">BSMV amount</span> |
| 110 | `BNTRCOSTACCREF`<span class="ty">int?</span> |  |
| 111 | `BNTRCOSTCENREF`<span class="ty">int?</span> |  |
| 112 | `BNBSMVACCREF`<span class="ty">int?</span> | BSMV muhasebe hesabı referansı<span class="en">BSMV GL account reference</span> |
| 113 | `BNBSMVCENREF`<span class="ty">int?</span> | BSMV masraf merkezi referansı<span class="en">BSMV cost center reference</span> |
| 114 | `REPCOSTTOT`<span class="ty">float?</span> | Masraf toplamı (raporlama dövizi)<span class="en">Expense total (reporting currency)</span> |
| 115 | `REPBSMVTOT`<span class="ty">float?</span> | BSMV toplamı (raporlama dövizi)<span class="en">BSMV total (reporting currency)</span> |
| 116 | `TRCOSTTOT`<span class="ty">float?</span> | İşlem dövizi cinsinden masraf toplamı<span class="en">Total expenses in transaction currency</span> |
| 117 | `TRBSMVTOT`<span class="ty">float?</span> | İşlem dövizi cinsinden BSMV toplamı<span class="en">Total BSMV (banking and insurance transaction tax) in transaction currency</span> |
| 118 | `CLTRCURR`<span class="ty">smallint?</span> | Cari hesap işlem dövizi türü<span class="en">Account transaction currency</span> |
| 119 | `CLTRRATE`<span class="ty">float?</span> | Cari hesap işlem dövizi kuru<span class="en">Account transaction currency rate</span> |
| 120 | `CLTRNET`<span class="ty">float?</span> | Cari hesap işlem dövizi cinsinden net tutar<span class="en">Net amount in account transaction currency</span> |
| 121 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 122 | `BNINTACCREF`<span class="ty">int?</span> | Faiz muhasebe hesabı referansı<span class="en">Interest GL account reference</span> |
| 123 | `BNINTCENREF`<span class="ty">int?</span> | Faiz masraf merkezi referansı<span class="en">Interest cost center reference</span> |
| 124 | `BNKKDFACCREF`<span class="ty">int?</span> | KKDF muhasebe hesabı referansı<span class="en">KKDF GL account reference</span> |
| 125 | `BNKKDFCENREF`<span class="ty">int?</span> | KKDF masraf merkezi referansı<span class="en">KKDF cost center reference</span> |
| 126 | `BNFINCOSTACCREF`<span class="ty">int?</span> |  |
| 127 | `BNFINCOSTCENREF`<span class="ty">int?</span> |  |
| 128 | `DBS`<span class="ty">smallint?</span> |  |
| 129 | `CLFLINEREF`<span class="ty">int?</span> | Cari hesap hareketi referansı<span class="en">Account transaction reference</span> |
| 130 | `KKBLOCKEDREF`<span class="ty">int?</span> |  |
| 131 | `CLFICHEREF`<span class="ty">int?</span> | Cari hesap fişi referansı<span class="en">Account voucher reference</span> |
| 132 | `CRELETTERREF`<span class="ty">int?</span> | Akreditif referansı<span class="en">Letter of credit reference</span> |
| 133 | `OFFERREF`<span class="ty">int?</span> | Teklif referansı<span class="en">Offer reference</span> |
| 134 | `BNTRANCOSTTOTINC`<span class="ty">smallint?</span> |  |
| 135 | `CRCARDFCREF`<span class="ty">int?</span> |  |
| 136 | `CCPAYTRREF`<span class="ty">int?</span> |  |
| 137 | `EMFLINEREF`<span class="ty">int?</span> | Muhasebe fişi satırı referansı<span class="en">Accounting voucher line reference</span> |
| 138 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 139 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 140 | `BNTRCOSTACCREF2`<span class="ty">int?</span> |  |
| 141 | `BNCRTRRATE`<span class="ty">float?</span> |  |
| 142 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 143 | `PROCESSACCREF`<span class="ty">int?</span> |  |
| 144 | `PROCESSCENREF`<span class="ty">int?</span> |  |
| 145 | `CUSTTITLE`<span class="ty">varchar(201)?</span> | Unvan<span class="en">Title (counterparty name)</span> |
| 146 | `BNGPADDR`<span class="ty">varchar(201)?</span> | Gider pusulası adresi<span class="en">Expense voucher address</span> |
| 147 | `BNGPPLATE`<span class="ty">varchar(17)?</span> | Gider pusulası plaka numarası<span class="en">Expense voucher plate number</span> |
| 148 | `BNGPTAXACCREF`<span class="ty">int?</span> | Gider pusulası stopaj muhasebe hesabı referansı<span class="en">Expense voucher withholding tax GL account reference</span> |
| 149 | `BNGPTAXCENREF`<span class="ty">int?</span> | Gider pusulası stopaj masraf merkezi referansı<span class="en">Expense voucher withholding tax cost center reference</span> |
| 150 | `BNGPFUNDACCREF`<span class="ty">int?</span> | Gider pusulası fon payı muhasebe hesabı referansı<span class="en">Expense voucher fund share GL account reference</span> |
| 151 | `BNGPFUNDCENREF`<span class="ty">int?</span> | Gider pusulası fon payı masraf merkezi referansı<span class="en">Expense voucher fund share cost center reference</span> |
| 152 | `BNGPOPTYPE`<span class="ty">smallint?</span> | Gider pusulası malzeme/hizmet türü<span class="en">Expense voucher item/service type</span> |
| 153 | `BNGPINCOMETAXRAT`<span class="ty">float?</span> | Gider pusulası stopaj oranı<span class="en">Expense voucher withholding tax rate</span> |
| 154 | `BNGPFUNDSHARERAT`<span class="ty">float?</span> | Gider pusulası fon payı oranı<span class="en">Expense voucher fund share rate</span> |
| 155 | `TYPECODE`<span class="ty">varchar(5)?</span> |  |
| 156 | `FUNDQUANTITY`<span class="ty">float?</span> |  |
| 157 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 158 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 159 | `PAYTYPE`<span class="ty">smallint?</span> |  |
| 160 | `PAYINFO`<span class="ty">smallint?</span> |  |
| 161 | `SPECODE2`<span class="ty">varchar(41)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 162 | `BNCRLONGDACCREF`<span class="ty">int?</span> |  |
| 163 | `BNCRLONGDCENREF`<span class="ty">int?</span> |  |
| 164 | `BNINTFYACCREF`<span class="ty">int?</span> |  |
| 165 | `BNINTFYCENREF`<span class="ty">int?</span> |  |
| 166 | `BNBSMVFYACCREF`<span class="ty">int?</span> |  |
| 167 | `BNBSMVFYCENREF`<span class="ty">int?</span> |  |
| 168 | `BNKKDFFYACCREF`<span class="ty">int?</span> |  |
| 169 | `BNKKDFFYCENREF`<span class="ty">int?</span> |  |
| 170 | `BNEXPACCRFMACCREF`<span class="ty">int?</span> |  |
| 171 | `BNEXPACCRFMCENREF`<span class="ty">int?</span> |  |
| 172 | `BNEXPACCRFYACCREF`<span class="ty">int?</span> |  |
| 173 | `BNEXPACCRFYCENREF`<span class="ty">int?</span> |  |
| 174 | `VATFLAG`<span class="ty">smallint?</span> |  |
| 175 | `EXPBNACCREF`<span class="ty">int?</span> |  |
| 176 | `EXPBNCENREF`<span class="ty">int?</span> |  |
| 177 | `EXPBANKREF`<span class="ty">int?</span> |  |
| 178 | `EXPPARENTREF`<span class="ty">int?</span> |  |
| 179 | `COSTTYPE`<span class="ty">smallint?</span> |  |

## Kod değerleri

### SIGN

*Borç/alacak yönü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#bnfline-sign).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Borç (bankaya giriş)<span class="en">Debit (into the bank account)</span> |
| 1 | Alacak (bankadan çıkış)<span class="en">Credit (out of the bank account)</span> |

</div>

### TRCODE

*Banka hareketi türü. Banka fişinden gelen satırlarda (MODULENR 7) kod, BNFICHE.TRCODE ile aynıdır. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#bnfline-trcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Banka işlem fişi; kasa kaynaklı satırlarda bankaya yatırılan ya da bankadan çekilen<span class="en">Bank transaction; on cash-sourced lines a deposit or withdrawal</span> |
| 2 | Banka virman fişi<span class="en">Bank transfer slip</span> |
| 3 | Gelen havale/EFT<span class="en">Incoming bank transfer</span> |
| 4 | Gönderilen havale/EFT<span class="en">Outgoing bank transfer</span> |
| 5 | Banka açılış fişi<span class="en">Bank opening slip</span> |
| 6 | Banka kur farkı fişi<span class="en">Bank exchange rate difference slip</span> |
| 10 | Bankaya tahsile verilen çek<span class="en">Cheque sent to bank for collection</span> |
| 11 | Bankaya tahsile verilen senet<span class="en">Promissory note sent to bank for collection</span> |

</div>

### MODULENR

*Hareketi oluşturan modül. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#bnfline-modulenr).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 6 | Çek/senet<span class="en">Cheque / promissory note</span> |
| 7 | Banka<span class="en">Bank</span> |
| 10 | Kasa<span class="en">Cash register</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `BANKREF` | [BNCARD](LG_XXX_BNCARD.md) | `LOGICALREF` |  |
| `BNACCREF` | [BANKACC](LG_XXX_BANKACC.md) | `LOGICALREF` |  |
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `BNACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `BNCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `VIRMANREF` | [BNFLINE](LG_XXX_YY_BNFLINE.md) | `LOGICALREF` |  |
| `SOURCEFREF` | [CSROLL](LG_XXX_YY_CSROLL.md) | `LOGICALREF` | MODULENR = 6 |
| `SOURCEFREF` | [BNFICHE](LG_XXX_YY_BNFICHE.md) | `LOGICALREF` | MODULENR = 7 |
| `SOURCEFREF` | [KSLINES](LG_XXX_YY_KSLINES.md) | `LOGICALREF` | MODULENR = 10 |
| `ACCFICHEREF` | [EMFICHE](LG_XXX_YY_EMFICHE.md) | `LOGICALREF` |  |
| `DISCACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `DISCCENREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `VATRACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `VATRCENREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PAYMENTREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |
| `CLFLINEREF` | [CLFLINE](LG_XXX_YY_CLFLINE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_BNFLINE_I1 | evet | `LOGICALREF` |
| I021_06_BNFLINE_I10 |  | `SOURCEFREF`, `MODULENR`, `LINENR` |
| I021_06_BNFLINE_I2 |  | `TRCODE`, `TRANNO`, `LINENR` |
| I021_06_BNFLINE_I3 |  | `DATE_`, `TRCODE`, `TRANNO` |
| I021_06_BNFLINE_I4 |  | `BNACCREF`, `DATE_`, `MODULENR`, `TRCODE` |
| I021_06_BNFLINE_I5 |  | `MODULENR`, `SOURCEFREF` |
| I021_06_BNFLINE_I6 |  | `BANKREF`, `DATE_`, `MODULENR`, `TRCODE` |
| I021_06_BNFLINE_I7 |  | `ACCFICHEREF` |
| I021_06_BNFLINE_I8 |  | `SOURCEFREF`, `LINENR` |
| I021_06_BNFLINE_I9 |  | `BNTRACKINGNO` |
| I021_06_BNFLINE_I98 | evet | `BNACCREF`, `LOGICALREF` · INCLUDE `SOURCEFREF` |
| I021_06_BNFLINE_I99 | evet | `TRANSTYPE`, `CCPAYTRREF`, `BANKPROCTYPE`, `LOGICALREF` · INCLUDE `TRNET` |
