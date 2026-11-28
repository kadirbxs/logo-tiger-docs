---
hide:
  - navigation
---

# Voucher types

<p class="lede">Every voucher, transaction and card type code in Logo Tiger 3 on one page. Type a code number or name.</p>

<div class="codefilter"><input type="search" placeholder="Search code or name (e.g. 38, sales, transfer)" aria-label="Search code or name (e.g. 38, sales, transfer)"><span class="codefilter-none" hidden>No matching code.</span></div>

## Document chain

What an invoice becomes in the other modules (columns: INVOICE.TRCODE, STFICHE.TRCODE, CLFLINE.TRCODE and EMFICHE.MODULENR). The account transaction code is always 30 + the invoice code.

<div class="chain" markdown>

| Invoice | Invoice type | Dispatch | Account | Ledger module |
|---:|---|---:|---:|---|
| 1 | Purchase invoice | 1 | 31 | 2 · Purchasing |
| 2 | Retail sales return invoice | 2 | 32 | 3 · Sales |
| 3 | Wholesale return invoice | 3 | 33 | 3 · Sales |
| 4 | Purchased service invoice | — | 34 | 2 · Purchasing |
| 6 | Purchase return invoice | 6 | 36 | 2 · Purchasing |
| 7 | Retail sales invoice | 7 | 37 | 3 · Sales |
| 8 | Wholesale invoice | 8 | 38 | 3 · Sales |
| 9 | Sold service invoice | — | 39 | 3 · Sales |
| 13 | Purchase price difference invoice | — | 43 | 2 · Purchasing |
| 14 | Sales price difference invoice | — | 44 | 3 · Sales |

</div>

## Materials management

### Stock slip and dispatch note type { #stfiche-trcode }

Fields: [STFICHE.TRCODE](tablolar/LG_XXX_YY_STFICHE.md#trcode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Purchase dispatch note<span class="en">Satınalma irsaliyesi</span> |
| 2 | Retail sales return dispatch note<span class="en">Perakende satış iade irsaliyesi</span> |
| 3 | Wholesale return dispatch note<span class="en">Toptan satış iade irsaliyesi</span> |
| 4 | Consignment-out return dispatch note<span class="en">Konsinye çıkış iade irsaliyesi</span> |
| 5 | Consignment-in dispatch note<span class="en">Konsinye giriş irsaliyesi</span> |
| 6 | Purchase return dispatch note<span class="en">Satınalma iade irsaliyesi</span> |
| 7 | Retail sales dispatch note<span class="en">Perakende satış irsaliyesi</span> |
| 8 | Wholesale dispatch note<span class="en">Toptan satış irsaliyesi</span> |
| 9 | Consignment-out dispatch note<span class="en">Konsinye çıkış irsaliyesi</span> |
| 10 | Consignment-in return dispatch note<span class="en">Konsinye giriş iade irsaliyesi</span> |
| 11 | Scrap slip<span class="en">Fire fişi</span> |
| 12 | Consumption slip<span class="en">Sarf fişi</span> |
| 13 | Production receipt slip<span class="en">Üretimden giriş fişi</span> |
| 14 | Carry-over slip<span class="en">Devir fişi</span> |
| 25 | Warehouse transfer slip<span class="en">Ambar fişi (ambarlar arası transfer)</span> |
| 26 | Producer dispatch note<span class="en">Müstahsil irsaliyesi</span> |
| 50 | Stock count surplus slip<span class="en">Sayım fazlası fişi</span> |
| 51 | Stock count shortage slip<span class="en">Sayım eksiği fişi</span> |

</div>

### Stock transaction type (type of the parent slip) { #stline-trcode }

Fields: [STLINE.TRCODE](tablolar/LG_XXX_YY_STLINE.md#trcode). Equals STFICHE.TRCODE on dispatch lines and INVOICE.TRCODE on invoice-only lines.

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Purchase<span class="en">Satınalma</span> |
| 2 | Retail sales return<span class="en">Perakende satış iade</span> |
| 3 | Wholesale return<span class="en">Toptan satış iade</span> |
| 4 | Consignment-out return or purchased service invoice line<span class="en">Konsinye çıkış iade ya da alınan hizmet faturası satırı</span> |
| 5 | Consignment in<span class="en">Konsinye giriş</span> |
| 6 | Purchase return<span class="en">Satınalma iade</span> |
| 7 | Retail sales<span class="en">Perakende satış</span> |
| 8 | Wholesale<span class="en">Toptan satış</span> |
| 9 | Consignment-out or sold service invoice line<span class="en">Konsinye çıkış ya da verilen hizmet faturası satırı</span> |
| 10 | Consignment-in return<span class="en">Konsinye giriş iade</span> |
| 11 | Scrap<span class="en">Fire</span> |
| 12 | Consumption<span class="en">Sarf</span> |
| 13 | Production receipt or purchase price difference invoice line<span class="en">Üretimden giriş ya da satınalma fiyat farkı faturası satırı</span> |
| 14 | Carry-over or sales price difference invoice line<span class="en">Devir ya da satış fiyat farkı faturası satırı</span> |
| 25 | Warehouse transfer<span class="en">Ambarlar arası transfer</span> |
| 26 | Producer purchase<span class="en">Müstahsil</span> |
| 50 | Stock count surplus<span class="en">Sayım fazlası</span> |
| 51 | Stock count shortage<span class="en">Sayım eksiği</span> |

</div>

### Slip group { #stfiche-grpcode }

Fields: [STFICHE.GRPCODE](tablolar/LG_XXX_YY_STFICHE.md#grpcode), [INVOICE.GRPCODE](tablolar/LG_XXX_YY_INVOICE.md#grpcode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Purchasing<span class="en">Satınalma</span> |
| 2 | Sales<span class="en">Satış</span> |
| 3 | Materials management<span class="en">Malzeme yönetimi</span> |

</div>

### Slip direction { #stfiche-iocode }

Fields: [STFICHE.IOCODE](tablolar/LG_XXX_YY_STFICHE.md#iocode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Inbound<span class="en">Giriş</span> |
| 2 | Warehouse transfer<span class="en">Ambar transferi</span> |
| 3 | Outbound<span class="en">Çıkış</span> |

</div>

### Line direction { #stline-iocode }

Fields: [STLINE.IOCODE](tablolar/LG_XXX_YY_STLINE.md#iocode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 0 | masraf<span class="en">Stok etkisi yok (indirim</span> |
| 1 | Inbound<span class="en">Giriş</span> |
| 2 | Inbound leg of a warehouse transfer<span class="en">Ambar transferinde giriş</span> |
| 3 | Outbound leg of a warehouse transfer<span class="en">Ambar transferinde çıkış</span> |
| 4 | Outbound<span class="en">Çıkış</span> |

</div>

### Line type { #stline-linetype }

Fields: [STLINE.LINETYPE](tablolar/LG_XXX_YY_STLINE.md#linetype), [ORFLINE.LINETYPE](tablolar/LG_XXX_YY_ORFLINE.md#linetype)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 0 | Material<span class="en">Malzeme</span> |
| 1 | Promotion<span class="en">Promosyon</span> |
| 2 | Discount<span class="en">İndirim</span> |
| 3 | Expense<span class="en">Masraf</span> |
| 4 | Service<span class="en">Hizmet</span> |
| 8 | Fixed asset<span class="en">Sabit kıymet</span> |

</div>

### Material card type { #items-cardtype }

Fields: [ITEMS.CARDTYPE](tablolar/LG_XXX_ITEMS.md#cardtype)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Merchandise<span class="en">Ticari mal</span> |
| 2 | Mixed parcel<span class="en">Karma koli</span> |
| 3 | Deposit item<span class="en">Depozitolu mal</span> |
| 4 | Fixed asset<span class="en">Sabit kıymet</span> |
| 10 | Raw material<span class="en">Hammadde</span> |
| 11 | Semi-finished good<span class="en">Yarı mamul</span> |
| 12 | Finished good<span class="en">Mamul</span> |
| 13 | Consumable<span class="en">Tüketim malı</span> |
| 20 | Material class (general)<span class="en">Malzeme sınıfı (genel)</span> |
| 21 | Material class (table)<span class="en">Malzeme sınıfı (tablolu)</span> |

</div>

## Invoices

### Invoice type { #invoice-trcode }

Fields: [INVOICE.TRCODE](tablolar/LG_XXX_YY_INVOICE.md#trcode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Purchase invoice<span class="en">Satınalma faturası</span> |
| 2 | Retail sales return invoice<span class="en">Perakende satış iade faturası</span> |
| 3 | Wholesale return invoice<span class="en">Toptan satış iade faturası</span> |
| 4 | Purchased service invoice<span class="en">Alınan hizmet faturası</span> |
| 5 | Purchase proforma invoice<span class="en">Alınan proforma fatura</span> |
| 6 | Purchase return invoice<span class="en">Satınalma iade faturası</span> |
| 7 | Retail sales invoice<span class="en">Perakende satış faturası</span> |
| 8 | Wholesale invoice<span class="en">Toptan satış faturası</span> |
| 9 | Sold service invoice<span class="en">Verilen hizmet faturası</span> |
| 10 | Sales proforma invoice<span class="en">Verilen proforma fatura</span> |
| 13 | Purchase price difference invoice<span class="en">Satınalma fiyat farkı faturası</span> |
| 14 | Sales price difference invoice<span class="en">Satış fiyat farkı faturası</span> |
| 26 | Producer receipt<span class="en">Müstahsil makbuzu</span> |

</div>

### Service card type { #srvcard-cardtype }

Fields: [SRVCARD.CARDTYPE](tablolar/LG_XXX_SRVCARD.md#cardtype)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Purchased service<span class="en">Alınan hizmet</span> |
| 2 | Sold service<span class="en">Verilen hizmet</span> |

</div>

## Orders

### Order type { #orfiche-trcode }

Fields: [ORFICHE.TRCODE](tablolar/LG_XXX_YY_ORFICHE.md#trcode), [ORFLINE.TRCODE](tablolar/LG_XXX_YY_ORFLINE.md#trcode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Sales order<span class="en">Satış siparişi</span> |
| 2 | Purchase order<span class="en">Satınalma siparişi</span> |

</div>

### Order status { #orfiche-status }

Fields: [ORFICHE.STATUS](tablolar/LG_XXX_YY_ORFICHE.md#status)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Proposal<span class="en">Öneri</span> |
| 2 | Not shippable<span class="en">Sevkedilemez</span> |
| 4 | Shippable<span class="en">Sevkedilebilir</span> |

</div>

## Accounts (customers and vendors)

### Account slip type { #clfiche-trcode }

Fields: [CLFICHE.TRCODE](tablolar/LG_XXX_YY_CLFICHE.md#trcode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Cash collection<span class="en">Nakit tahsilat</span> |
| 2 | Cash payment<span class="en">Nakit ödeme</span> |
| 3 | Debit note<span class="en">Borç dekontu</span> |
| 4 | Credit note<span class="en">Alacak dekontu</span> |
| 5 | Transfer slip<span class="en">Virman fişi</span> |
| 6 | Exchange rate difference slip<span class="en">Kur farkı fişi</span> |
| 14 | Opening slip<span class="en">Açılış fişi</span> |
| 45 | Issued self-employment receipt<span class="en">Verilen serbest meslek makbuzu</span> |
| 46 | Received self-employment receipt<span class="en">Alınan serbest meslek makbuzu</span> |
| 70 | Credit card slip<span class="en">Kredi kartı fişi</span> |
| 71 | Credit card refund slip<span class="en">Kredi kartı iade fişi</span> |
| 72 | Company credit card slip<span class="en">Firma kredi kartı fişi</span> |
| 73 | Company credit card refund slip<span class="en">Firma kredi kartı iade fişi</span> |

</div>

### Account transaction type { #clfline-trcode }

Fields: [CLFLINE.TRCODE](tablolar/LG_XXX_YY_CLFLINE.md#trcode). For invoice-based lines the code is 30 + INVOICE.TRCODE (e.g. 38 = wholesale invoice).

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Cash collection<span class="en">Nakit tahsilat</span> |
| 2 | Cash payment<span class="en">Nakit ödeme</span> |
| 3 | Debit note<span class="en">Borç dekontu</span> |
| 4 | Credit note<span class="en">Alacak dekontu</span> |
| 5 | Transfer slip<span class="en">Virman fişi</span> |
| 6 | Exchange rate difference slip<span class="en">Kur farkı fişi</span> |
| 14 | Opening slip<span class="en">Açılış fişi</span> |
| 20 | Incoming bank transfer<span class="en">Gelen havale/EFT</span> |
| 21 | Outgoing bank transfer<span class="en">Gönderilen havale/EFT</span> |
| 31 | Purchase invoice<span class="en">Satınalma faturası</span> |
| 32 | Retail sales return invoice<span class="en">Perakende satış iade faturası</span> |
| 33 | Wholesale return invoice<span class="en">Toptan satış iade faturası</span> |
| 34 | Purchased service invoice<span class="en">Alınan hizmet faturası</span> |
| 36 | Purchase return invoice<span class="en">Satınalma iade faturası</span> |
| 37 | Retail sales invoice<span class="en">Perakende satış faturası</span> |
| 38 | Wholesale invoice<span class="en">Toptan satış faturası</span> |
| 39 | Sold service invoice<span class="en">Verilen hizmet faturası</span> |
| 43 | Purchase price difference invoice<span class="en">Satınalma fiyat farkı faturası</span> |
| 44 | Sales price difference invoice<span class="en">Satış fiyat farkı faturası</span> |
| 45 | Issued self-employment receipt<span class="en">Verilen serbest meslek makbuzu</span> |
| 46 | Received self-employment receipt<span class="en">Alınan serbest meslek makbuzu</span> |
| 61 | Cheque receipt<span class="en">Çek girişi</span> |
| 62 | Promissory note receipt<span class="en">Senet girişi</span> |
| 63 | Cheque issued to account<span class="en">Çek çıkışı (cari hesaba)</span> |
| 64 | Promissory note issued to account<span class="en">Senet çıkışı (cari hesaba)</span> |
| 70 | Credit card slip<span class="en">Kredi kartı fişi</span> |
| 71 | Credit card refund slip<span class="en">Kredi kartı iade fişi</span> |
| 72 | Company credit card slip<span class="en">Firma kredi kartı fişi</span> |
| 73 | Company credit card refund slip<span class="en">Firma kredi kartı iade fişi</span> |

</div>

### Debit/credit side { #clfline-sign }

Fields: [CLFLINE.SIGN](tablolar/LG_XXX_YY_CLFLINE.md#sign), [PAYTRANS.SIGN](tablolar/LG_XXX_YY_PAYTRANS.md#sign)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 0 | Debit<span class="en">Borç</span> |
| 1 | Credit<span class="en">Alacak</span> |

</div>

### Source module { #clfline-modulenr }

Fields: [CLFLINE.MODULENR](tablolar/LG_XXX_YY_CLFLINE.md#modulenr), [PAYTRANS.MODULENR](tablolar/LG_XXX_YY_PAYTRANS.md#modulenr)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 4 | Invoice<span class="en">Fatura</span> |
| 5 | Account slip<span class="en">Cari hesap fişi</span> |
| 6 | Cheque / promissory note<span class="en">Çek/senet</span> |
| 7 | Bank<span class="en">Banka</span> |
| 10 | Cash register<span class="en">Kasa</span> |

</div>

### Account card type { #clcard-cardtype }

Fields: [CLCARD.CARDTYPE](tablolar/LG_XXX_CLCARD.md#cardtype)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Customer<span class="en">Alıcı</span> |
| 2 | Vendor<span class="en">Satıcı</span> |
| 3 | Customer and vendor<span class="en">Alıcı + satıcı</span> |
| 4 | Group company<span class="en">Grup şirketi</span> |

</div>

## Cash register

### Cash transaction type { #kslines-trcode }

Fields: [KSLINES.TRCODE](tablolar/LG_XXX_YY_KSLINES.md#trcode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 11 | Collection from account<span class="en">Cari hesap tahsilatı</span> |
| 12 | Payment to account<span class="en">Cari hesap ödemesi</span> |
| 21 | Deposited to bank<span class="en">Bankaya yatırılan</span> |
| 22 | Withdrawn from bank<span class="en">Bankadan çekilen</span> |
| 34 | Purchased service invoice<span class="en">Alınan hizmet faturası</span> |
| 38 | Sold service invoice<span class="en">Verilen hizmet faturası</span> |
| 71 | Opening slip (debit)<span class="en">Açılış fişi (borç)</span> |
| 72 | Opening slip (credit)<span class="en">Açılış fişi (alacak)</span> |
| 73 | Transfer slip (inbound)<span class="en">Virman fişi (giriş)</span> |
| 74 | Transfer slip (outbound)<span class="en">Virman fişi (çıkış)</span> |

</div>

### Cash direction { #kslines-sign }

Fields: [KSLINES.SIGN](tablolar/LG_XXX_YY_KSLINES.md#sign)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 0 | Inbound (debit)<span class="en">Giriş (borç)</span> |
| 1 | Outbound (credit)<span class="en">Çıkış (alacak)</span> |

</div>

## Bank

### Bank slip type { #bnfiche-trcode }

Fields: [BNFICHE.TRCODE](tablolar/LG_XXX_YY_BNFICHE.md#trcode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Bank transaction slip<span class="en">Banka işlem fişi</span> |
| 2 | Bank transfer slip<span class="en">Banka virman fişi</span> |
| 3 | Incoming bank transfer<span class="en">Gelen havale/EFT</span> |
| 4 | Outgoing bank transfer<span class="en">Gönderilen havale/EFT</span> |
| 5 | Bank opening slip<span class="en">Banka açılış fişi</span> |
| 6 | Bank exchange rate difference slip<span class="en">Banka kur farkı fişi</span> |

</div>

### Bank transaction type { #bnfline-trcode }

Fields: [BNFLINE.TRCODE](tablolar/LG_XXX_YY_BNFLINE.md#trcode). On lines from a bank slip (MODULENR 7) the code equals BNFICHE.TRCODE.

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Bank transaction; on cash-sourced lines a deposit or withdrawal<span class="en">Banka işlem fişi; kasa kaynaklı satırlarda bankaya yatırılan ya da bankadan çekilen</span> |
| 2 | Bank transfer slip<span class="en">Banka virman fişi</span> |
| 3 | Incoming bank transfer<span class="en">Gelen havale/EFT</span> |
| 4 | Outgoing bank transfer<span class="en">Gönderilen havale/EFT</span> |
| 5 | Bank opening slip<span class="en">Banka açılış fişi</span> |
| 6 | Bank exchange rate difference slip<span class="en">Banka kur farkı fişi</span> |
| 10 | Cheque sent to bank for collection<span class="en">Bankaya tahsile verilen çek</span> |
| 11 | Promissory note sent to bank for collection<span class="en">Bankaya tahsile verilen senet</span> |

</div>

### Source module { #bnfline-modulenr }

Fields: [BNFLINE.MODULENR](tablolar/LG_XXX_YY_BNFLINE.md#modulenr)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 6 | Cheque / promissory note<span class="en">Çek/senet</span> |
| 7 | Bank<span class="en">Banka</span> |
| 10 | Cash register<span class="en">Kasa</span> |

</div>

### Debit/credit side { #bnfline-sign }

Fields: [BNFLINE.SIGN](tablolar/LG_XXX_YY_BNFLINE.md#sign)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 0 | Debit (into the bank account)<span class="en">Borç (bankaya giriş)</span> |
| 1 | Credit (out of the bank account)<span class="en">Alacak (bankadan çıkış)</span> |

</div>

## Cheques and promissory notes

### Cheque / note roll type { #csroll-trcode }

Fields: [CSROLL.TRCODE](tablolar/LG_XXX_YY_CSROLL.md#trcode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Cheque receipt (from customer)<span class="en">Çek girişi (müşteriden)</span> |
| 2 | Promissory note receipt (from customer)<span class="en">Senet girişi (müşteriden)</span> |
| 3 | Cheque issued to account<span class="en">Çek çıkışı (cari hesaba)</span> |
| 4 | Promissory note issued to account<span class="en">Senet çıkışı (cari hesaba)</span> |
| 5 | Cheque sent to bank for collection<span class="en">Çek çıkışı (bankaya tahsile)</span> |
| 6 | Promissory note sent to bank for collection<span class="en">Senet çıkışı (bankaya tahsile)</span> |
| 7 | Cheque given to bank as collateral<span class="en">Çek çıkışı (bankaya teminata)</span> |
| 8 | Promissory note given to bank as collateral<span class="en">Senet çıkışı (bankaya teminata)</span> |
| 9 | Inter-division roll (customer cheque)<span class="en">İşyerleri arası işlem bordrosu (müşteri çeki)</span> |
| 10 | Inter-division roll (customer note)<span class="en">İşyerleri arası işlem bordrosu (müşteri senedi)</span> |

</div>

### Document type { #cscard-doc }

Fields: [CSCARD.DOC](tablolar/LG_XXX_YY_CSCARD.md#doc)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Customer cheque<span class="en">Müşteri çeki</span> |
| 2 | Customer promissory note<span class="en">Müşteri senedi</span> |
| 3 | Own cheque<span class="en">Kendi çekimiz</span> |
| 4 | Own promissory note<span class="en">Borç senedimiz</span> |

</div>

## General ledger

### Accounting voucher type { #emfiche-trcode }

Fields: [EMFICHE.TRCODE](tablolar/LG_XXX_YY_EMFICHE.md#trcode), [EMFLINE.TRCODE](tablolar/LG_XXX_YY_EMFLINE.md#trcode)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 1 | Opening voucher<span class="en">Açılış fişi</span> |
| 2 | Receipt voucher<span class="en">Tahsil fişi</span> |
| 3 | Payment voucher<span class="en">Tediye fişi</span> |
| 4 | Journal voucher<span class="en">Mahsup fişi</span> |
| 5 | Special voucher<span class="en">Özel fiş</span> |
| 6 | Exchange rate difference voucher<span class="en">Kur farkı fişi</span> |
| 7 | Closing voucher<span class="en">Kapanış fişi</span> |

</div>

### Source module { #emfiche-modulenr }

Fields: [EMFICHE.MODULENR](tablolar/LG_XXX_YY_EMFICHE.md#modulenr). Numbering differs from CLFLINE/PAYTRANS/BNFLINE.MODULENR (here 6 is bank, 7 is cash).

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 0 | General ledger (entered directly)<span class="en">Genel muhasebe (doğrudan girilen fiş)</span> |
| 1 | Materials management<span class="en">Malzeme yönetimi</span> |
| 2 | Purchasing<span class="en">Satınalma</span> |
| 3 | Sales<span class="en">Satış</span> |
| 4 | Accounts<span class="en">Cari hesap</span> |
| 5 | Cheque / promissory note<span class="en">Çek/senet</span> |
| 6 | Bank<span class="en">Banka</span> |
| 7 | Cash register<span class="en">Kasa</span> |

</div>

### Debit/credit side { #emfline-sign }

Fields: [EMFLINE.SIGN](tablolar/LG_XXX_YY_EMFLINE.md#sign)

<div class="codes" markdown>

| Code | Meaning |
|---:|---|
| 0 | Debit<span class="en">Borç</span> |
| 1 | Credit<span class="en">Alacak</span> |

</div>
