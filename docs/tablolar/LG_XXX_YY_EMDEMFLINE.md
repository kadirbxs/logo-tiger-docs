---
hide:
  - navigation
---

# EMDEMFLINE

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EMDEMFLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>85</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 3 | `SIGN`<span class="ty">smallint?</span> | Borç/alacak işareti<span class="en">Debit/credit sign</span> |
| 4 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 5 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 6 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 7 | `TRCODE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 8 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 9 | `KEBIRCODE`<span class="ty">varchar(101)?</span> | Defter-i kebir kodu<span class="en">General ledger code</span> |
| 10 | `ACCOUNTCODE`<span class="ty">varchar(101)?</span> | Muhasebe hesap kodu<span class="en">GL account code</span> |
| 11 | `SPECODE`<span class="ty">varchar(17)?</span> | Özel kod<span class="en">Special code</span> |
| 12 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 13 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 14 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 15 | `LINEEXP`<span class="ty">varchar(251)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 16 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 17 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 18 | `CURRDIFFCALC`<span class="ty">smallint?</span> |  |
| 19 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 20 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 21 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 22 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 23 | `AMNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 24 | `EXTENREF`<span class="ty">int?</span> |  |
| 25 | `EMUDEBIT`<span class="ty">float?</span> | Borç (EURO)<span class="en">Debit (EURO)</span> |
| 26 | `EMUCREDIT`<span class="ty">float?</span> | Alacak (EURO)<span class="en">Credit (EURO)</span> |
| 27 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 28 | `CROSSCODE`<span class="ty">varchar(101)?</span> | Karşı hesap kodu<span class="en">Counter account code</span> |
| 29 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 30 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 31 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 32 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 33 | `NOTINFLATED`<span class="ty">smallint?</span> |  |
| 34 | `NOTCALCULATED`<span class="ty">smallint?</span> |  |
| 35 | `FROMWHERE`<span class="ty">smallint?</span> |  |
| 36 | `OWNERACCREF`<span class="ty">int?</span> |  |
| 37 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 38 | `BDGTLINETYPE`<span class="ty">smallint?</span> |  |
| 39 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 40 | `BDGTFCTYPE`<span class="ty">smallint?</span> |  |
| 41 | `BDGTFCREF`<span class="ty">int?</span> |  |
| 42 | `BDGTFCLNREF`<span class="ty">int?</span> |  |
| 43 | `BDGTFCPRDREF`<span class="ty">int?</span> |  |
| 44 | `FROMDEMTYPE`<span class="ty">smallint?</span> |  |
| 45 | `EMDEMFCREF`<span class="ty">int?</span> |  |
| 46 | `EMDEMLNREF`<span class="ty">int?</span> |  |
| 47 | `PARENTLNREF`<span class="ty">int?</span> | Üst satır referansı<span class="en">Parent line reference</span> |
| 48 | `PAIDTOTAL`<span class="ty">float?</span> |  |
| 49 | `CLOSED`<span class="ty">smallint?</span> |  |
| 50 | `OUTFCTYPE`<span class="ty">smallint?</span> |  |
| 51 | `OUTFCREF`<span class="ty">int?</span> |  |
| 52 | `CREATEBDGTLN`<span class="ty">smallint?</span> |  |
| 53 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 54 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 55 | `GRPFIRMTRANS`<span class="ty">smallint?</span> | Grup şirketleri arası işlem<span class="en">Intercompany (group company) transaction</span> |
| 56 | `INVOICENO`<span class="ty">varchar(17)?</span> | Fatura numarası<span class="en">Invoice number</span> |
| 57 | `CLDEF`<span class="ty">varchar(201)?</span> | Cari hesap unvanı<span class="en">Account title</span> |
| 58 | `TAXNR`<span class="ty">varchar(12)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 59 | `FORTAXDECL`<span class="ty">smallint?</span> |  |
| 60 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 61 | `UFRSLNREF`<span class="ty">int?</span> |  |
| 62 | `UFRSNETAMNT`<span class="ty">float?</span> |  |
| 63 | `GLOBLINENO`<span class="ty">int?</span> |  |
| 64 | `LINETYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 65 | `CODEREF`<span class="ty">int?</span> |  |
| 66 | `SPECODE2`<span class="ty">varchar(41)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 67 | `SOURCEFREF`<span class="ty">int?</span> | Kaynak fiş referansı<span class="en">Source slip reference</span> |
| 68 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 69 | `CLCODE`<span class="ty">varchar(17)?</span> | Cari hesap kodu<span class="en">Account code</span> |
| 70 | `SOURCEFLNREF`<span class="ty">int?</span> | Kaynak fiş satırı referansı<span class="en">Source slip line reference</span> |
| 71 | `DISTTEMPREF`<span class="ty">int?</span> | Dağıtım şablonu referansı<span class="en">Distribution template reference</span> |
| 72 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 73 | `TCKNO`<span class="ty">varchar(16)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |
| 74 | `CASHLINE`<span class="ty">smallint?</span> |  |
| 75 | `MNTHLINE`<span class="ty">smallint?</span> |  |
| 76 | `MNTHSOURCEREF`<span class="ty">int?</span> |  |
| 77 | `MNTHCOUNT`<span class="ty">smallint?</span> |  |
| 78 | `ELECTDOC`<span class="ty">smallint?</span> | Elektronik belge<span class="en">Electronic document</span> |
| 79 | `INFLATIONDIFF`<span class="ty">smallint?</span> |  |
| 80 | `FAYEARLNREF`<span class="ty">int?</span> | Sabit kıymet yıllık kaydı referansı<span class="en">Fixed asset annual record reference</span> |
| 81 | `PREVPERDATE`<span class="ty">datetime?</span> |  |
| 82 | `INFDIFFACCTYP`<span class="ty">smallint?</span> |  |
| 83 | `ASSETNO`<span class="ty">int?</span> |  |
| 84 | `ASSETLINENO`<span class="ty">int?</span> |  |
| 85 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EMDEMFLINE_I1 | evet | `LOGICALREF` |
| I021_06_EMDEMFLINE_I2 |  | `KEBIRCODE`, `DATE_`, `SIGN`, `ACCOUNTCODE` |
| I021_06_EMDEMFLINE_I3 |  | `CENTERREF`, `DATE_`, `SIGN` |
| I021_06_EMDEMFLINE_I4 |  | `ACCFICHEREF`, `LINENO_` |
| I021_06_EMDEMFLINE_I5 |  | `ACCOUNTREF`, `DATE_`, `SIGN` |
