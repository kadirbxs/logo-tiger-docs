---
hide:
  - navigation
---

# PAYTRANS

<p class="lede">Ödeme/tahsilat hareketleri<span class="en">Payment/collection transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PAYTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>84</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Vade tarihi<span class="en">Due date</span> |
| 4 | [`MODULENR`](#modulenr)<span class="ty">smallint?</span> | Kaynak modül numarası<span class="en">Source module number</span> |
| 5 | [`SIGN`](#sign)<span class="ty">smallint?</span> | Borç/Alacak işareti<span class="en">Debit / credit sign</span> |
| 6 | `FICHEREF`<span class="ty">int?</span> | Kaynak fiş referansı (modül numarasına göre)<span class="en">Source voucher reference (by module number)</span> |
| 7 | `FICHELINEREF`<span class="ty">int?</span> | Fiş satırı referansı<span class="en">Voucher line reference</span> |
| 8 | `TRCODE`<span class="ty">smallint?</span> | Kaynak fiş türü<span class="en">Source voucher type</span> |
| 9 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 10 | `PAID`<span class="ty">float?</span> | Ödenen tutar<span class="en">Paid total</span> |
| 11 | `EARLYINTRATE`<span class="ty">float?</span> | Erken ödeme faiz oranı<span class="en">Early payment interest rate</span> |
| 12 | `LATELYINTRATE`<span class="ty">float?</span> | Geç ödeme faiz oranı<span class="en">Late payment interest rate</span> |
| 13 | `CROSSREF`<span class="ty">int?</span> | Kapanmış işlem referansı<span class="en">Closed transaction reference</span> |
| 14 | `PAIDINCASH`<span class="ty">smallint?</span> | Ödenmiş<span class="en">Already paid</span> |
| 15 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 16 | `PROCDATE`<span class="ty">datetime?</span> | Hareket tarihi<span class="en">Transaction date</span> |
| 17 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 18 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 19 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 20 | `MODIFIED`<span class="ty">smallint?</span> | Değiştirildi<span class="en">Modified</span> |
| 21 | `REMINDLEV`<span class="ty">smallint?</span> | İhtar seviyesi<span class="en">Reminder level</span> |
| 22 | `REMINDSENT`<span class="ty">smallint?</span> | İhtar gönderildi<span class="en">Reminder sent</span> |
| 23 | `CROSSCURR`<span class="ty">smallint?</span> | Kapanmış işlem döviz türü<span class="en">Closed transaction currency type</span> |
| 24 | `CROSSTOTAL`<span class="ty">float?</span> | Kapanmış işlem toplamı<span class="en">Closed transaction total</span> |
| 25 | `DISCFLAG`<span class="ty">smallint?</span> | İndirim satırı<span class="en">Discount line</span> |
| 26 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 27 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 28 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 29 | `CLOSINGRATE`<span class="ty">float?</span> | Kapatma kuru<span class="en">Closing exchange rate</span> |
| 30 | `DISCDUEDATE`<span class="ty">datetime?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 31 | `OPSTAT`<span class="ty">smallint?</span> | Hareket durumu<span class="en">Transaction status</span> |
| 32 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 33 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 34 | `PAYNO`<span class="ty">smallint?</span> | Ödeme numarası<span class="en">Payment number</span> |
| 35 | `DELAYTOTAL`<span class="ty">float?</span> | Gecikme tutarı<span class="en">Delay amount</span> |
| 36 | `LASTSENDREMLEV`<span class="ty">int?</span> | Son gönderilen ihtar seviyesi<span class="en">Last sent reminder level</span> |
| 37 | `POINTTRANS`<span class="ty">smallint?</span> |  |
| 38 | `BANKPAYDATE`<span class="ty">datetime?</span> | Banka geri ödeme tarihi<span class="en">Bank repayment date</span> |
| 39 | `POSCOMSN`<span class="ty">float?</span> | Hizmet komisyonu<span class="en">Service commission</span> |
| 40 | `POINTCOMSN`<span class="ty">float?</span> | Puan komisyonu<span class="en">Point commission</span> |
| 41 | `BANKACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 42 | `PAYMENTTYPE`<span class="ty">smallint?</span> | Ödeme türü<span class="en">Payment type</span> |
| 43 | `CASHACCREF`<span class="ty">int?</span> | Kasa referansı<span class="en">Cash register reference</span> |
| 44 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 45 | `REPAYPLANREF`<span class="ty">int?</span> | Geri ödeme planı referansı<span class="en">Repayment plan reference</span> |
| 46 | `DUEDIFFCOMSN`<span class="ty">float?</span> | Vade farkı komisyonu<span class="en">Due date difference commission</span> |
| 47 | `CALCTYPE`<span class="ty">smallint?</span> | Tutar hesaplama türü<span class="en">Amount calculation type</span> |
| 48 | `NETTOTAL`<span class="ty">float?</span> | Net toplam<span class="en">Net total</span> |
| 49 | `REPYPLNAPPLIED`<span class="ty">smallint?</span> | Geri ödeme planı uygulandı<span class="en">Repayment plan applied</span> |
| 50 | `PAYTRCURR`<span class="ty">smallint?</span> | Karşı hareket ödemesi döviz bilgisi<span class="en">Counter transaction payment currency info</span> |
| 51 | `PAYTRRATE`<span class="ty">float?</span> | Karşı hareket ödemesi döviz kuru<span class="en">Counter transaction payment currency exchange rate</span> |
| 52 | `PAYTRNET`<span class="ty">float?</span> | Karşı hareket ödeme tutarı<span class="en">Counter transaction payment amount</span> |
| 53 | `BNTRCREATED`<span class="ty">smallint?</span> | Kredi kartı açık tutarı sihirbazla işlendi<span class="en">Credit card open amount processed by wizard</span> |
| 54 | `BNFCHREF`<span class="ty">int?</span> | Banka fişi referansı<span class="en">Bank voucher reference</span> |
| 55 | `BNFLNREF`<span class="ty">int?</span> | Banka hareketi referansı<span class="en">Bank transaction reference</span> |
| 56 | `INSTALTYPE`<span class="ty">smallint?</span> | Taksit türü<span class="en">Installment type</span> |
| 57 | `INSTALREF`<span class="ty">int?</span> | Taksit referansı<span class="en">Installment reference</span> |
| 58 | `MAININSTALREF`<span class="ty">int?</span> | Ana taksit referansı<span class="en">Main installment reference</span> |
| 59 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 60 | `STLINEREF`<span class="ty">int?</span> |  |
| 61 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 62 | `CREDITCARDNUM`<span class="ty">varchar(17)?</span> | Kredi kartı numarası<span class="en">Credit card number</span> |
| 63 | `VALBEGDATE`<span class="ty">datetime?</span> |  |
| 64 | `RETREFNO`<span class="ty">varchar(13)?</span> |  |
| 65 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 66 | `BATCHNUM`<span class="ty">varchar(17)?</span> |  |
| 67 | `APPROVENUM`<span class="ty">varchar(17)?</span> | Onay numarası<span class="en">Approval number</span> |
| 68 | `POSTERMINALNUM`<span class="ty">varchar(31)?</span> | POS terminal numarası<span class="en">POS terminal number</span> |
| 69 | `CLDIFFINV`<span class="ty">smallint?</span> |  |
| 70 | `LINEEXP`<span class="ty">varchar(201)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 71 | `DEVIRPROCDATE`<span class="ty">datetime?</span> |  |
| 72 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |
| 73 | `DEVIRCARDREF`<span class="ty">int?</span> |  |
| 74 | `GLOBALCODE`<span class="ty">varchar(11)?</span> | Global kod<span class="en">Global code</span> |
| 75 | `CLBNACCOUNTNO`<span class="ty">varchar(17)?</span> | Cari hesap banka hesap numarası<span class="en">Account's bank account number</span> |
| 76 | `MATCHDATE`<span class="ty">datetime?</span> | Kapatma tarihi<span class="en">Matching (closing) date</span> |
| 77 | `DEVIRBRANCH`<span class="ty">smallint?</span> |  |
| 78 | `DEVIRDEPARTMENT`<span class="ty">smallint?</span> |  |
| 79 | `DEVIRFICHEREF`<span class="ty">int?</span> |  |
| 80 | `DEVIRLINEREF`<span class="ty">int?</span> |  |
| 81 | `CURRDIFFRATE`<span class="ty">float?</span> |  |
| 82 | `CURRDIFFCLOSED`<span class="ty">smallint?</span> |  |
| 83 | `CURRDIFFCLSREF`<span class="ty">int?</span> |  |
| 84 | `VATFLAG`<span class="ty">smallint?</span> |  |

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
| `CARDREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `FICHEREF` | [INVOICE](LG_XXX_YY_INVOICE.md) | `LOGICALREF` | MODULENR = 4 |
| `FICHEREF` | [CLFICHE](LG_XXX_YY_CLFICHE.md) | `LOGICALREF` | MODULENR = 5 |
| `FICHEREF` | [CSROLL](LG_XXX_YY_CSROLL.md) | `LOGICALREF` | MODULENR = 6 |
| `FICHEREF` | [BNFICHE](LG_XXX_YY_BNFICHE.md) | `LOGICALREF` | MODULENR = 7 |
| `FICHEREF` | [KSLINES](LG_XXX_YY_KSLINES.md) | `LOGICALREF` | MODULENR = 10 |
| `FICHELINEREF` | [CSTRANS](LG_XXX_YY_CSTRANS.md) | `LOGICALREF` | MODULENR=10 |
| `CROSSREF` | [PAYTRANS](LG_XXX_YY_PAYTRANS.md) | `LOGICALREF` | MODULENR=6 |
| `BANKACCREF` | [BANKACC](LG_XXX_BANKACC.md) | `LOGICALREF` |  |
| `CASHACCREF` | [KSCARD](LG_XXX_KSCARD.md) | `LOGICALREF` |  |
| `REPAYPLANREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `BNFCHREF` | [BNFICHE](LG_XXX_YY_BNFICHE.md) | `LOGICALREF` |  |
| `BNFLNREF` | [BNFLINE](LG_XXX_YY_BNFLINE.md) | `LOGICALREF` |  |
| `INSTALREF` | [INSTALCARD](LG_XXX_YY_INSTALCARD.md) | `LOGICALREF` |  |
| `MAININSTALREF` | [INSTALCARD](LG_XXX_YY_INSTALCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PAYTRANS_I1 | evet | `LOGICALREF` |
| I021_06_PAYTRANS_I10 |  | `SIGN`, `PAID` |
| I021_06_PAYTRANS_I2 |  | `CARDREF`, `TRCURR`, `DATE_`, `SIGN`, `MODULENR`, `FICHEREF` |
| I021_06_PAYTRANS_I3 |  | `MODULENR`, `FICHEREF`, `SIGN` |
| I021_06_PAYTRANS_I4 |  | `DATE_` |
| I021_06_PAYTRANS_I5 |  | `INSTALREF` |
| I021_06_PAYTRANS_I6 |  | `MODULENR`, `TRCODE`, `BANKACCREF` |
| I021_06_PAYTRANS_I7 |  | `BANKACCREF` |
| I021_06_PAYTRANS_I8 |  | `BNFCHREF` |
| I021_06_PAYTRANS_I9 |  | `BNFCHREF`, `BNFLNREF` |
