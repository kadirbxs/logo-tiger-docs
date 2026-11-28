---
hide:
  - navigation
---

# KSLINES

<p class="lede">Kasa hareketleri<span class="en">Cash register transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_KSLINES</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>136</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Kasa referansı<span class="en">Cash register reference</span> |
| 3 | `VCARDREF`<span class="ty">int?</span> | Virman yapılan kasa referansı<span class="en">Transfer target cash register reference</span> |
| 4 | `TRANSREF`<span class="ty">int?</span> | Karşı modül hareketi referansı<span class="en">Counter-module transaction reference</span> |
| 5 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 6 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 7 | `CSACCREF`<span class="ty">int?</span> | Karşı muhasebe hesabı referansı<span class="en">Contra GL account reference</span> |
| 8 | `CSCENTERREF`<span class="ty">int?</span> | Karşı masraf merkezi referansı<span class="en">Contra cost center reference</span> |
| 9 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 10 | `HOUR_`<span class="ty">smallint?</span> | Saat<span class="en">Hour</span> |
| 11 | `MINUTE_`<span class="ty">smallint?</span> | Dakika<span class="en">Minute</span> |
| 12 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 13 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 14 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 15 | `DESTBRANCH`<span class="ty">smallint?</span> | Hedef işyeri<span class="en">Target division</span> |
| 16 | `DESTDEPARTMENT`<span class="ty">smallint?</span> | Hedef bölüm<span class="en">Target department</span> |
| 17 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 18 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 19 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 20 | `CUSTTITLE`<span class="ty">varchar(51)?</span> | Unvan<span class="en">Title (counterparty name)</span> |
| 21 | `LINEEXP`<span class="ty">varchar(201)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 22 | `AMOUNT`<span class="ty">float?</span> | Tutar<span class="en">Amount</span> |
| 23 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 24 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 25 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 26 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 27 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 28 | [`SIGN`](#sign)<span class="ty">smallint?</span> | Borç/Alacak işareti<span class="en">Debit / credit sign</span> |
| 29 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 30 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 31 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 32 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 33 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 34 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 35 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 36 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 37 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 38 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 39 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 40 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 41 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 42 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 43 | `CANCELLEDACC`<span class="ty">smallint?</span> | Muhasebeleştirme iptal edildi<span class="en">Accounting posting cancelled</span> |
| 44 | `GENEXCTYP`<span class="ty">smallint?</span> |  |
| 45 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 46 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 47 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 48 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 49 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 50 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 51 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 52 | `GPOPTYPE`<span class="ty">smallint?</span> | Gider pusulası malzeme/hizmet türü<span class="en">Expense voucher item/service type</span> |
| 53 | `GPINCOMETACRAT`<span class="ty">float?</span> | Gider pusulası stopaj oranı<span class="en">Expense voucher withholding tax rate</span> |
| 54 | `GPFUNDSHARERAT`<span class="ty">float?</span> | Gider pusulası fon payı oranı<span class="en">Expense voucher fund share rate</span> |
| 55 | `GPPLATE`<span class="ty">varchar(17)?</span> | Gider pusulası plaka numarası<span class="en">Expense voucher plate number</span> |
| 56 | `GPTAXACC`<span class="ty">int?</span> | Gider pusulası stopaj muhasebe hesabı referansı<span class="en">Expense voucher withholding tax GL account reference</span> |
| 57 | `GPFUNDACC`<span class="ty">int?</span> | Gider pusulası fon payı muhasebe hesabı referansı<span class="en">Expense voucher fund share GL account reference</span> |
| 58 | `GPADDR`<span class="ty">varchar(51)?</span> | Gider pusulası adresi<span class="en">Expense voucher address</span> |
| 59 | `SMMVATRATE`<span class="ty">float?</span> | Serbest meslek makbuzu KDV oranı<span class="en">Self-employment receipt VAT rate</span> |
| 60 | `SMMVATACREF`<span class="ty">int?</span> | Serbest meslek makbuzu KDV muhasebe hesabı referansı<span class="en">Self-employment receipt VAT GL account reference</span> |
| 61 | `SMMVATCENTREF`<span class="ty">int?</span> | Serbest meslek makbuzu KDV masraf merkezi referansı<span class="en">Self-employment receipt VAT cost center reference</span> |
| 62 | `SMMDOCODE`<span class="ty">varchar(33)?</span> | Serbest meslek makbuzu belge numarası<span class="en">Self-employment receipt document number</span> |
| 63 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 64 | `TRANGRPNO`<span class="ty">varchar(17)?</span> | İşlem grubu numarası<span class="en">Transaction group number</span> |
| 65 | `TRANGRPLINENO`<span class="ty">smallint?</span> | İşlem grubu satır numarası<span class="en">Transaction group line number</span> |
| 66 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 67 | `VATINC`<span class="ty">smallint?</span> | KDV dahil / hariç<span class="en">VAT included / excluded</span> |
| 68 | `VATRAT`<span class="ty">float?</span> | KDV oranı<span class="en">VAT rate</span> |
| 69 | `VATACCREF`<span class="ty">int?</span> | KDV muhasebe hesabı referansı<span class="en">VAT GL account reference</span> |
| 70 | `VATTOT`<span class="ty">float?</span> | KDV tutarı<span class="en">VAT amount</span> |
| 71 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 72 | `CSTRANSREF`<span class="ty">int?</span> | Çek/senet hareketi referansı<span class="en">Cheque/promissory note transaction reference</span> |
| 73 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 74 | `WFLOWCRDREF`<span class="ty">int?</span> | İş akışı kartı referansı<span class="en">Workflow card reference</span> |
| 75 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 76 | `GRPFIRMTRANS`<span class="ty">smallint?</span> | Grup şirketleri arası işlem<span class="en">Intercompany (group company) transaction</span> |
| 77 | `TRANNO`<span class="ty">varchar(17)?</span> | Hareket numarası<span class="en">Transaction number</span> |
| 78 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 79 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 80 | `REFLECTED`<span class="ty">smallint?</span> | Yansıtıldı<span class="en">Reflected</span> |
| 81 | `REFLACCFICHEREF`<span class="ty">int?</span> | Yansıtma muhasebe fişi referansı<span class="en">Reflection accounting voucher reference</span> |
| 82 | `CANCELLEDREFLACC`<span class="ty">smallint?</span> | Yansıtma muhasebeleştirmesi iptal edildi<span class="en">Reflection accounting posting cancelled</span> |
| 83 | `TAXNR`<span class="ty">varchar(12)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 84 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 85 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 86 | `TCKNO`<span class="ty">varchar(12)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |
| 87 | `ISPERSCOMP`<span class="ty">smallint?</span> | Şahıs şirketi<span class="en">Sole proprietorship</span> |
| 88 | `EXIMTYPE`<span class="ty">smallint?</span> |  |
| 89 | `EXIMFILEREF`<span class="ty">int?</span> | İthalat/ihracat dosyası referansı<span class="en">Import/export file reference</span> |
| 90 | `EXIMPROCNR`<span class="ty">smallint?</span> |  |
| 91 | `EIDISTFLNNR`<span class="ty">smallint?</span> |  |
| 92 | `EISRVDSTTYP`<span class="ty">smallint?</span> |  |
| 93 | `EXIMDISTTYP`<span class="ty">smallint?</span> |  |
| 94 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 95 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 96 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 97 | `OFFERREF`<span class="ty">int?</span> | Teklif referansı<span class="en">Offer reference</span> |
| 98 | `EMFLINEREF`<span class="ty">int?</span> | Muhasebe fişi satırı referansı<span class="en">Accounting voucher line reference</span> |
| 99 | `CANDEDUCT`<span class="ty">smallint?</span> | Tevkifat uygulanabilir<span class="en">Withholding applicable</span> |
| 100 | `DEDUCTIONPART1`<span class="ty">smallint?</span> | Tevkifat oranı (pay)<span class="en">Withholding rate (numerator)</span> |
| 101 | `DEDUCTIONPART2`<span class="ty">smallint?</span> | Tevkifat oranı (payda)<span class="en">Withholding rate (denominator)</span> |
| 102 | `UNDERDEDUCTLIMIT`<span class="ty">smallint?</span> | Tevkifat limitinin altında<span class="en">Below withholding limit</span> |
| 103 | `VATDEDUCTRATE`<span class="ty">float?</span> | KDV tevkifat oranı<span class="en">VAT withholding rate</span> |
| 104 | `VATDEDUCTACCREF`<span class="ty">int?</span> | Tevkifat KDV muhasebe hesabı referansı<span class="en">Withholding VAT GL account reference</span> |
| 105 | `VATDEDUCTOTHACCREF`<span class="ty">int?</span> |  |
| 106 | `VATDEDUCTCENREF`<span class="ty">int?</span> | Tevkifat KDV masraf merkezi referansı<span class="en">Withholding VAT cost center reference</span> |
| 107 | `VATDEDUCTOTHCENREF`<span class="ty">int?</span> |  |
| 108 | `CANTCREDEDUCT`<span class="ty">smallint?</span> |  |
| 109 | `CLTRCURR`<span class="ty">smallint?</span> | Cari hesap işlem dövizi türü<span class="en">Account transaction currency</span> |
| 110 | `CLTRRATE`<span class="ty">float?</span> | Cari hesap işlem dövizi kuru<span class="en">Account transaction currency rate</span> |
| 111 | `CLTRNET`<span class="ty">float?</span> | Cari hesap işlem dövizi cinsinden net tutar<span class="en">Net amount in account transaction currency</span> |
| 112 | `BRUTAMOUNT`<span class="ty">float?</span> | Brüt tutar<span class="en">Gross amount</span> |
| 113 | `NETAMOUNT`<span class="ty">float?</span> | Net tutar<span class="en">Net amount</span> |
| 114 | `BRUTAMOUNTTR`<span class="ty">float?</span> | Brüt tutar (işlem dövizi)<span class="en">Gross amount (transaction currency)</span> |
| 115 | `NETAMOUNTTR`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 116 | `BRUTAMOUNTREP`<span class="ty">float?</span> | Brüt tutar (raporlama dövizi)<span class="en">Gross amount (reporting currency)</span> |
| 117 | `NETAMOUNTREP`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 118 | `CRCARDWZD`<span class="ty">smallint?</span> |  |
| 119 | `SMMSERIALCODE`<span class="ty">varchar(17)?</span> | Serbest meslek makbuzu seri kodu<span class="en">Self-employment receipt serial code</span> |
| 120 | `CASHACCREF`<span class="ty">int?</span> | Kasa muhasebe hesabı referansı<span class="en">Cash register GL account reference</span> |
| 121 | `CASHCENREF`<span class="ty">int?</span> | Kasa masraf merkezi referansı<span class="en">Cash register cost center reference</span> |
| 122 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 123 | `INCDEDUCTAMNT`<span class="ty">smallint?</span> |  |
| 124 | `AFFECTCOST`<span class="ty">smallint?</span> | Maliyeti etkiler<span class="en">Affects cost</span> |
| 125 | `CUSTTITLE2`<span class="ty">varchar(51)?</span> | Unvan (2. satır)<span class="en">Title (second line)</span> |
| 126 | `TYPECODE`<span class="ty">varchar(5)?</span> |  |
| 127 | `EINVOICE`<span class="ty">smallint?</span> | E-Fatura<span class="en">E-Invoice</span> |
| 128 | `DEDUCTCODE`<span class="ty">varchar(11)?</span> | Tevkifat kodu<span class="en">Withholding code</span> |
| 129 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 130 | `SERVREASONDEF`<span class="ty">varchar(251)?</span> |  |
| 131 | `ELECTDOC`<span class="ty">smallint?</span> | Elektronik belge<span class="en">Electronic document</span> |
| 132 | `NOTIFYCRDREF`<span class="ty">int?</span> |  |
| 133 | `GIBACCFICHEREF`<span class="ty">int?</span> |  |
| 134 | `PARTIALCSPAYREF`<span class="ty">int?</span> |  |
| 135 | `CUSTTITLE3`<span class="ty">varchar(17)?</span> |  |
| 136 | `GIBINCMTAXREF`<span class="ty">int?</span> |  |

## Kod değerleri

### TRCODE

*Kasa işlemi türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#kslines-trcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 11 | Cari hesap tahsilatı<span class="en">Collection from account</span> |
| 12 | Cari hesap ödemesi<span class="en">Payment to account</span> |
| 21 | Bankaya yatırılan<span class="en">Deposited to bank</span> |
| 22 | Bankadan çekilen<span class="en">Withdrawn from bank</span> |
| 34 | Alınan hizmet faturası<span class="en">Purchased service invoice</span> |
| 38 | Verilen hizmet faturası<span class="en">Sold service invoice</span> |
| 71 | Açılış fişi (borç)<span class="en">Opening slip (debit)</span> |
| 72 | Açılış fişi (alacak)<span class="en">Opening slip (credit)</span> |
| 73 | Virman fişi (giriş)<span class="en">Transfer slip (inbound)</span> |
| 74 | Virman fişi (çıkış)<span class="en">Transfer slip (outbound)</span> |

</div>

### SIGN

*Kasa giriş/çıkış yönü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#kslines-sign).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Giriş (borç)<span class="en">Inbound (debit)</span> |
| 1 | Çıkış (alacak)<span class="en">Outbound (credit)</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [KSCARD](LG_XXX_KSCARD.md) | `LOGICALREF` |  |
| `VCARDREF` | [KSCARD](LG_XXX_KSCARD.md) | `LOGICALREF` |  |
| `TRANSREF` | [CLFLINE](LG_XXX_YY_CLFLINE.md) | `LOGICALREF` | TRCODE=11 - 12 |
| `TRANSREF` | [INVOICE](LG_XXX_YY_INVOICE.md) | `LOGICALREF` | TRCODE=31 - 39 |
| `TRANSREF` | [BNFLINE](LG_XXX_YY_BNFLINE.md) | `LOGICALREF` | TRCODE=21 - 22 |
| `ACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `CSACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CSCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `ACCFICHEREF` | [EMFICHE](LG_XXX_YY_EMFICHE.md) | `LOGICALREF` |  |
| `GPTAXACC` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `GPFUNDACC` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `SMMVATACREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_KSLINES_I1 | evet | `LOGICALREF` |
| I021_06_KSLINES_I10 |  | `GUID` |
| I021_06_KSLINES_I2 | evet | `CARDREF`, `DATE_`, `HOUR_`, `MINUTE_`, `FICHENO` |
| I021_06_KSLINES_I3 | evet | `CARDREF`, `FICHENO` |
| I021_06_KSLINES_I4 |  | `TRANSREF` |
| I021_06_KSLINES_I5 |  | `SIGN` |
| I021_06_KSLINES_I6 |  | `ACCFICHEREF` |
| I021_06_KSLINES_I7 |  | `TRANGRPNO`, `TRANGRPLINENO` |
| I021_06_KSLINES_I8 |  | `TRANNO`, `TRCODE` |
| I021_06_KSLINES_I9 |  | `FICHENO` |
