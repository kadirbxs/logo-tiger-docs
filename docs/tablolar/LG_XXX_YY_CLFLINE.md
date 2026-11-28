---
hide:
  - navigation
---

# CLFLINE

<p class="lede">Cari hesap hareketleri<span class="en">Customer/vendor account transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CLFLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>130</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account receivable / payable reference</span> |
| 3 | `CLACCREF`<span class="ty">int?</span> | Cari hesap muhasebe hesabı referansı<span class="en">Account receivable / payable general ledger account reference</span> |
| 4 | `CLCENTERREF`<span class="ty">int?</span> | Cari hesap masraf merkezi referansı<span class="en">Account receivable / payable cost center reference</span> |
| 5 | `CASHCENTERREF`<span class="ty">int?</span> | Kasa masraf merkezi referansı<span class="en">Cash register cost center reference</span> |
| 6 | `CASHACCOUNTREF`<span class="ty">int?</span> | Kasa muhasebe hesabı referansı<span class="en">Cash register general ledger account reference</span> |
| 7 | `VIRMANREF`<span class="ty">int?</span> | Virman satırı referansı<span class="en">Transfer line reference</span> |
| 8 | `SOURCEFREF`<span class="ty">int?</span> | Kaynak fiş/hareket referansı (modül numarasına göre)<span class="en">Source voucher/transaction reference (by module number)</span> |
| 9 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 10 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 11 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 12 | [`MODULENR`](#modulenr)<span class="ty">smallint?</span> | Kaynak modül numarası<span class="en">Source module number</span> |
| 13 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 14 | `LINENR`<span class="ty">smallint?</span> |  |
| 15 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 16 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 17 | `TRANNO`<span class="ty">varchar(17)?</span> | Hareket numarası<span class="en">Transaction number</span> |
| 18 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 19 | `LINEEXP`<span class="ty">varchar(251)?</span> | Hareket açıklaması<span class="en">Transaction description</span> |
| 20 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 21 | [`SIGN`](#sign)<span class="ty">smallint?</span> | Borç/Alacak işareti<span class="en">Debit / credit sign</span> |
| 22 | `AMOUNT`<span class="ty">float?</span> | Tutar<span class="en">Amount</span> |
| 23 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 24 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 25 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 26 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 27 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 28 | `EXTENREF`<span class="ty">int?</span> |  |
| 29 | `PAYDEFREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 30 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 31 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 32 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 33 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 34 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 35 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 36 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 37 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 38 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 39 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 40 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 41 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 42 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 43 | `TRGFLAG`<span class="ty">smallint?</span> | Trigger işareti<span class="en">Trigger flag</span> |
| 44 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 45 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 46 | `ONLYONEPAYLINE`<span class="ty">smallint?</span> | Tek satırlı ödeme planı<span class="en">Single-line payment plan</span> |
| 47 | `DISCFLAG`<span class="ty">smallint?</span> | İndirim satırı<span class="en">Discount line</span> |
| 48 | `DISCRATE`<span class="ty">float?</span> | İndirim oranı<span class="en">Discount rate</span> |
| 49 | `VATRATE`<span class="ty">float?</span> | KDV oranı<span class="en">VAT rate</span> |
| 50 | `CASHAMOUNT`<span class="ty">float?</span> | Nakit (indirimli)<span class="en">Cash (discounted)</span> |
| 51 | `DISCACCREF`<span class="ty">int?</span> | İndirim genel muhasebe hesabı referansı<span class="en">Discount general ledger account reference</span> |
| 52 | `DISCCENREF`<span class="ty">int?</span> | İndirim masraf merkezi referansı<span class="en">Discount cost center reference</span> |
| 53 | `VATRACCREF`<span class="ty">int?</span> | KDV muhasebe hesabı referansı<span class="en">VAT GL account reference</span> |
| 54 | `VATRCENREF`<span class="ty">int?</span> | KDV masraf merkezi referansı<span class="en">VAT cost center reference</span> |
| 55 | `PAYMENTREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 56 | `VATAMOUNT`<span class="ty">float?</span> | KDV tutarı<span class="en">VAT amount</span> |
| 57 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 58 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 59 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 60 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 61 | `POSCOMMACCREF`<span class="ty">int?</span> | Hizmet komisyonu muhasebe hesabı referansı<span class="en">Service commission GL account reference</span> |
| 62 | `POSCOMMCENREF`<span class="ty">int?</span> | Hizmet komisyonu masraf merkezi referansı<span class="en">Service commission cost center reference</span> |
| 63 | `POINTCOMMACCREF`<span class="ty">int?</span> | Puan komisyonu muhasebe hesabı referansı<span class="en">Point commission GL account reference</span> |
| 64 | `POINTCOMMCENREF`<span class="ty">int?</span> | Puan komisyonu masraf merkezi referansı<span class="en">Point commission cost center reference</span> |
| 65 | `CHEQINFO`<span class="ty">varchar(121)?</span> | Çek bilgisi<span class="en">Cheque info</span> |
| 66 | `CREDITCNO`<span class="ty">varchar(25)?</span> | Kredi kartı numarası<span class="en">Credit card number</span> |
| 67 | `CLPRJREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 68 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 69 | `EXIMFILEREF`<span class="ty">int?</span> | İthalat/ihracat dosyası referansı<span class="en">Import/export file reference</span> |
| 70 | `EXIMPROCNR`<span class="ty">smallint?</span> |  |
| 71 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 72 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 73 | `FUNDSHARERAT`<span class="ty">float?</span> |  |
| 74 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 75 | `GRPFIRMTRANS`<span class="ty">smallint?</span> | Grup şirketleri arası işlem<span class="en">Intercompany (group company) transaction</span> |
| 76 | `REFLVATACCREF`<span class="ty">int?</span> |  |
| 77 | `REFLVATOTHACCREF`<span class="ty">int?</span> |  |
| 78 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 79 | `BATCHNR`<span class="ty">int?</span> |  |
| 80 | `APPROVENR`<span class="ty">int?</span> |  |
| 81 | `BATCHNUM`<span class="ty">varchar(17)?</span> |  |
| 82 | `APPROVENUM`<span class="ty">varchar(17)?</span> | Onay numarası<span class="en">Approval number</span> |
| 83 | `EUVATSTATUS`<span class="ty">int?</span> |  |
| 84 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 85 | `EXIMTYPE`<span class="ty">smallint?</span> |  |
| 86 | `EIDISTFLNNR`<span class="ty">smallint?</span> |  |
| 87 | `EISRVDSTTYP`<span class="ty">smallint?</span> |  |
| 88 | `EXIMDISTTYP`<span class="ty">smallint?</span> |  |
| 89 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 90 | `BANKACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 91 | `BNACCREF`<span class="ty">int?</span> | Banka muhasebe hesabı referansı<span class="en">Bank GL account reference</span> |
| 92 | `BNCENTERREF`<span class="ty">int?</span> | Banka masraf merkezi referansı<span class="en">Bank cost center reference</span> |
| 93 | `DEVIRPROCDATE`<span class="ty">datetime?</span> |  |
| 94 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 95 | `INSTALREF`<span class="ty">int?</span> | Taksit referansı<span class="en">Installment reference</span> |
| 96 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |
| 97 | `DEVIRMODULENR`<span class="ty">int?</span> |  |
| 98 | `FTIME`<span class="ty">int?</span> | Fiş saati<span class="en">Voucher time</span> |
| 99 | `OFFERREF`<span class="ty">int?</span> | Teklif referansı<span class="en">Offer reference</span> |
| 100 | `RETCCFCREF`<span class="ty">int?</span> |  |
| 101 | `EMFLINEREF`<span class="ty">int?</span> | Muhasebe fişi satırı referansı<span class="en">Accounting voucher line reference</span> |
| 102 | `FROMEXCHDIFF`<span class="ty">smallint?</span> | Kur farkı işleminden oluşturuldu<span class="en">Created from exchange difference process</span> |
| 103 | `CANDEDUCT`<span class="ty">smallint?</span> | Tevkifat uygulanabilir<span class="en">Withholding applicable</span> |
| 104 | `DEDUCTIONPART1`<span class="ty">smallint?</span> | Tevkifat oranı (pay)<span class="en">Withholding rate (numerator)</span> |
| 105 | `DEDUCTIONPART2`<span class="ty">smallint?</span> | Tevkifat oranı (payda)<span class="en">Withholding rate (denominator)</span> |
| 106 | `UNDERDEDUCTLIMIT`<span class="ty">smallint?</span> | Tevkifat limitinin altında<span class="en">Below withholding limit</span> |
| 107 | `VATDEDUCTRATE`<span class="ty">float?</span> | KDV tevkifat oranı<span class="en">VAT withholding rate</span> |
| 108 | `VATDEDUCTACCREF`<span class="ty">int?</span> | Tevkifat KDV muhasebe hesabı referansı<span class="en">Withholding VAT GL account reference</span> |
| 109 | `VATDEDUCTOTHACCREF`<span class="ty">int?</span> |  |
| 110 | `VATDEDUCTCENREF`<span class="ty">int?</span> | Tevkifat KDV masraf merkezi referansı<span class="en">Withholding VAT cost center reference</span> |
| 111 | `VATDEDUCTOTHCENREF`<span class="ty">int?</span> |  |
| 112 | `CANTCREDEDUCT`<span class="ty">smallint?</span> |  |
| 113 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 114 | `PAIDINCASH`<span class="ty">smallint?</span> | Ödenmiş<span class="en">Already paid</span> |
| 115 | `BRUTAMOUNT`<span class="ty">float?</span> | Brüt tutar<span class="en">Gross amount</span> |
| 116 | `NETAMOUNT`<span class="ty">float?</span> | Net tutar<span class="en">Net amount</span> |
| 117 | `BRUTAMOUNTTR`<span class="ty">float?</span> | Brüt tutar (işlem dövizi)<span class="en">Gross amount (transaction currency)</span> |
| 118 | `NETAMOUNTTR`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 119 | `BRUTAMOUNTREP`<span class="ty">float?</span> | Brüt tutar (raporlama dövizi)<span class="en">Gross amount (reporting currency)</span> |
| 120 | `NETAMOUNTREP`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 121 | `BNLNTRCURR`<span class="ty">smallint?</span> |  |
| 122 | `BNLNTRRATE`<span class="ty">float?</span> |  |
| 123 | `BNLNTRNET`<span class="ty">float?</span> |  |
| 124 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 125 | `INCDEDUCTAMNT`<span class="ty">smallint?</span> |  |
| 126 | `AFFECTCOST`<span class="ty">smallint?</span> | Maliyeti etkiler<span class="en">Affects cost</span> |
| 127 | `FOREXIM`<span class="ty">smallint?</span> |  |
| 128 | `EXIMFILECODECLF`<span class="ty">varchar(25)?</span> | İthalat/ihracat dosya kodu<span class="en">Import/export file code</span> |
| 129 | `SPECODE2`<span class="ty">varchar(41)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 130 | `SERVREASONDEF`<span class="ty">varchar(251)?</span> |  |

## Kod değerleri

### MODULENR

*Hareketi oluşturan modül. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#clfline-modulenr).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 4 | Fatura<span class="en">Invoice</span> |
| 5 | Cari hesap fişi<span class="en">Account slip</span> |
| 6 | Çek/senet<span class="en">Cheque / promissory note</span> |
| 7 | Banka<span class="en">Bank</span> |
| 10 | Kasa<span class="en">Cash register</span> |

</div>

### TRCODE

*Cari hesap hareketi türü. Fatura kaynaklı hareketlerde kod, 30 + INVOICE.TRCODE'dur (ör. 38 = toptan satış faturası). Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#clfline-trcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Nakit tahsilat<span class="en">Cash collection</span> |
| 2 | Nakit ödeme<span class="en">Cash payment</span> |
| 3 | Borç dekontu<span class="en">Debit note</span> |
| 4 | Alacak dekontu<span class="en">Credit note</span> |
| 5 | Virman fişi<span class="en">Transfer slip</span> |
| 6 | Kur farkı fişi<span class="en">Exchange rate difference slip</span> |
| 14 | Açılış fişi<span class="en">Opening slip</span> |
| 20 | Gelen havale/EFT<span class="en">Incoming bank transfer</span> |
| 21 | Gönderilen havale/EFT<span class="en">Outgoing bank transfer</span> |
| 31 | Satınalma faturası<span class="en">Purchase invoice</span> |
| 32 | Perakende satış iade faturası<span class="en">Retail sales return invoice</span> |
| 33 | Toptan satış iade faturası<span class="en">Wholesale return invoice</span> |
| 34 | Alınan hizmet faturası<span class="en">Purchased service invoice</span> |
| 36 | Satınalma iade faturası<span class="en">Purchase return invoice</span> |
| 37 | Perakende satış faturası<span class="en">Retail sales invoice</span> |
| 38 | Toptan satış faturası<span class="en">Wholesale invoice</span> |
| 39 | Verilen hizmet faturası<span class="en">Sold service invoice</span> |
| 43 | Satınalma fiyat farkı faturası<span class="en">Purchase price difference invoice</span> |
| 44 | Satış fiyat farkı faturası<span class="en">Sales price difference invoice</span> |
| 45 | Verilen serbest meslek makbuzu<span class="en">Issued self-employment receipt</span> |
| 46 | Alınan serbest meslek makbuzu<span class="en">Received self-employment receipt</span> |
| 61 | Çek girişi<span class="en">Cheque receipt</span> |
| 62 | Senet girişi<span class="en">Promissory note receipt</span> |
| 63 | Çek çıkışı (cari hesaba)<span class="en">Cheque issued to account</span> |
| 64 | Senet çıkışı (cari hesaba)<span class="en">Promissory note issued to account</span> |
| 70 | Kredi kartı fişi<span class="en">Credit card slip</span> |
| 71 | Kredi kartı iade fişi<span class="en">Credit card refund slip</span> |
| 72 | Firma kredi kartı fişi<span class="en">Company credit card slip</span> |
| 73 | Firma kredi kartı iade fişi<span class="en">Company credit card refund slip</span> |

</div>

### SIGN

*Borç/alacak yönü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#clfline-sign).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Borç<span class="en">Debit</span> |
| 1 | Alacak<span class="en">Credit</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `CLACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CLCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `CASHCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `CASHACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `VIRMANREF` | [CLFLINE](LG_XXX_YY_CLFLINE.md) | `LOGICALREF` |  |
| `SOURCEFREF` | [INVOICE](LG_XXX_YY_INVOICE.md) | `LOGICALREF` | MODULENR = 4 |
| `SOURCEFREF` | [CLFICHE](LG_XXX_YY_CLFICHE.md) | `LOGICALREF` | MODULENR = 5 |
| `SOURCEFREF` | [CSROLL](LG_XXX_YY_CSROLL.md) | `LOGICALREF` | MODULENR = 6 |
| `SOURCEFREF` | [BNFLINE](LG_XXX_YY_BNFLINE.md) | `LOGICALREF` | MODULENR = 7 |
| `SOURCEFREF` | [KSLINES](LG_XXX_YY_KSLINES.md) | `LOGICALREF` | MODULENR = 10 |
| `PAYDEFREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `ACCFICHEREF` | [EMFICHE](LG_XXX_YY_EMFICHE.md) | `LOGICALREF` |  |
| `DISCACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `DISCCENREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `VATRACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `VATRCENREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PAYMENTREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `POSCOMMACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `POINTCOMMACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `POINTCOMMCENREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `POINTCOMMCENREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `CLPRJREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CLFLINE_I1 | evet | `LOGICALREF` |
| I021_06_CLFLINE_I2 |  | `TRCODE`, `TRANNO`, `LINENR` |
| I021_06_CLFLINE_I3 |  | `DATE_`, `TRCODE`, `TRANNO` |
| I021_06_CLFLINE_I4 |  | `CLIENTREF`, `DATE_`, `MODULENR`, `TRCODE` |
| I021_06_CLFLINE_I5 |  | `MODULENR`, `SOURCEFREF` |
| I021_06_CLFLINE_I6 |  | `ACCFICHEREF` |
| I021_06_CLFLINE_I7 |  | `SOURCEFREF`, `LINENR` |
| I021_06_CLFLINE_I8 |  | `SOURCEFREF`, `MODULENR`, `LINENR` |
| IX_CANCELLED |  | `CANCELLED` · INCLUDE `CLIENTREF`, `DATE_`, `AMOUNT`, `FTIME`, `SIGN` |
| IX_SIGN_CANCELLED_PAIDINCASH |  | `SIGN`, `CANCELLED`, `PAIDINCASH` · INCLUDE `CLIENTREF`, `DATE_`, `REPORTNET`, `TRCURR`, `TRNET`, `AMOUNT` |
