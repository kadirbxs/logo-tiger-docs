---
hide:
  - navigation
---

# Fiş türleri

<p class="lede">Logo Tiger 3'teki fiş, hareket ve kart türü kodlarının tamamı tek sayfada. Kod numarasını ya da adını yazın.</p>

<div class="codefilter"><input type="search" placeholder="Kod ya da ad ara (ör. 38, satış, havale)" aria-label="Kod ya da ad ara (ör. 38, satış, havale)"><span class="codefilter-none" hidden>Eşleşen kod yok.</span></div>

## Belge zinciri

Bir faturanın diğer modüllerdeki karşılığı (sütunlar sırasıyla INVOICE.TRCODE, STFICHE.TRCODE, CLFLINE.TRCODE ve EMFICHE.MODULENR). Cari hesap hareketi kodu her zaman 30 + fatura kodudur.

<div class="chain" markdown>

| Fatura | Fatura türü | İrsaliye | Cari | Muhasebe modülü |
|---:|---|---:|---:|---|
| 1 | Satınalma faturası | 1 | 31 | 2 · Satınalma |
| 2 | Perakende satış iade faturası | 2 | 32 | 3 · Satış |
| 3 | Toptan satış iade faturası | 3 | 33 | 3 · Satış |
| 4 | Alınan hizmet faturası | — | 34 | 2 · Satınalma |
| 6 | Satınalma iade faturası | 6 | 36 | 2 · Satınalma |
| 7 | Perakende satış faturası | 7 | 37 | 3 · Satış |
| 8 | Toptan satış faturası | 8 | 38 | 3 · Satış |
| 9 | Verilen hizmet faturası | — | 39 | 3 · Satış |
| 13 | Satınalma fiyat farkı faturası | — | 43 | 2 · Satınalma |
| 14 | Satış fiyat farkı faturası | — | 44 | 3 · Satış |

</div>

## Malzeme yönetimi

### Malzeme fişi ve irsaliye türü { #stfiche-trcode }

Alanlar: [STFICHE.TRCODE](tablolar/LG_XXX_YY_STFICHE.md#trcode)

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

### Malzeme hareketi türü (satırın bağlı olduğu fişin türü) { #stline-trcode }

Alanlar: [STLINE.TRCODE](tablolar/LG_XXX_YY_STLINE.md#trcode). İrsaliyeli satırlarda STFICHE.TRCODE, irsaliyesiz fatura satırlarında INVOICE.TRCODE ile aynıdır.

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Satınalma<span class="en">Purchase</span> |
| 2 | Perakende satış iade<span class="en">Retail sales return</span> |
| 3 | Toptan satış iade<span class="en">Wholesale return</span> |
| 4 | Konsinye çıkış iade ya da alınan hizmet faturası satırı<span class="en">Consignment-out return or purchased service invoice line</span> |
| 5 | Konsinye giriş<span class="en">Consignment in</span> |
| 6 | Satınalma iade<span class="en">Purchase return</span> |
| 7 | Perakende satış<span class="en">Retail sales</span> |
| 8 | Toptan satış<span class="en">Wholesale</span> |
| 9 | Konsinye çıkış ya da verilen hizmet faturası satırı<span class="en">Consignment-out or sold service invoice line</span> |
| 10 | Konsinye giriş iade<span class="en">Consignment-in return</span> |
| 11 | Fire<span class="en">Scrap</span> |
| 12 | Sarf<span class="en">Consumption</span> |
| 13 | Üretimden giriş ya da satınalma fiyat farkı faturası satırı<span class="en">Production receipt or purchase price difference invoice line</span> |
| 14 | Devir ya da satış fiyat farkı faturası satırı<span class="en">Carry-over or sales price difference invoice line</span> |
| 25 | Ambarlar arası transfer<span class="en">Warehouse transfer</span> |
| 26 | Müstahsil<span class="en">Producer purchase</span> |
| 50 | Sayım fazlası<span class="en">Stock count surplus</span> |
| 51 | Sayım eksiği<span class="en">Stock count shortage</span> |

</div>

### Fiş grubu { #stfiche-grpcode }

Alanlar: [STFICHE.GRPCODE](tablolar/LG_XXX_YY_STFICHE.md#grpcode), [INVOICE.GRPCODE](tablolar/LG_XXX_YY_INVOICE.md#grpcode)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Satınalma<span class="en">Purchasing</span> |
| 2 | Satış<span class="en">Sales</span> |
| 3 | Malzeme yönetimi<span class="en">Materials management</span> |

</div>

### Fiş giriş/çıkış yönü { #stfiche-iocode }

Alanlar: [STFICHE.IOCODE](tablolar/LG_XXX_YY_STFICHE.md#iocode)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Giriş<span class="en">Inbound</span> |
| 2 | Ambar transferi<span class="en">Warehouse transfer</span> |
| 3 | Çıkış<span class="en">Outbound</span> |

</div>

### Satır giriş/çıkış yönü { #stline-iocode }

Alanlar: [STLINE.IOCODE](tablolar/LG_XXX_YY_STLINE.md#iocode)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Stok etkisi yok (indirim<span class="en">masraf</span> |
| 1 | Giriş<span class="en">Inbound</span> |
| 2 | Ambar transferinde giriş<span class="en">Inbound leg of a warehouse transfer</span> |
| 3 | Ambar transferinde çıkış<span class="en">Outbound leg of a warehouse transfer</span> |
| 4 | Çıkış<span class="en">Outbound</span> |

</div>

### Satır türü { #stline-linetype }

Alanlar: [STLINE.LINETYPE](tablolar/LG_XXX_YY_STLINE.md#linetype), [ORFLINE.LINETYPE](tablolar/LG_XXX_YY_ORFLINE.md#linetype)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Malzeme<span class="en">Material</span> |
| 1 | Promosyon<span class="en">Promotion</span> |
| 2 | İndirim<span class="en">Discount</span> |
| 3 | Masraf<span class="en">Expense</span> |
| 4 | Hizmet<span class="en">Service</span> |
| 8 | Sabit kıymet<span class="en">Fixed asset</span> |

</div>

### Malzeme kartı türü { #items-cardtype }

Alanlar: [ITEMS.CARDTYPE](tablolar/LG_XXX_ITEMS.md#cardtype)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Ticari mal<span class="en">Merchandise</span> |
| 2 | Karma koli<span class="en">Mixed parcel</span> |
| 3 | Depozitolu mal<span class="en">Deposit item</span> |
| 4 | Sabit kıymet<span class="en">Fixed asset</span> |
| 10 | Hammadde<span class="en">Raw material</span> |
| 11 | Yarı mamul<span class="en">Semi-finished good</span> |
| 12 | Mamul<span class="en">Finished good</span> |
| 13 | Tüketim malı<span class="en">Consumable</span> |
| 20 | Malzeme sınıfı (genel)<span class="en">Material class (general)</span> |
| 21 | Malzeme sınıfı (tablolu)<span class="en">Material class (table)</span> |

</div>

## Fatura

### Fatura türü { #invoice-trcode }

Alanlar: [INVOICE.TRCODE](tablolar/LG_XXX_YY_INVOICE.md#trcode)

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

### Hizmet kartı türü { #srvcard-cardtype }

Alanlar: [SRVCARD.CARDTYPE](tablolar/LG_XXX_SRVCARD.md#cardtype)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Alınan hizmet<span class="en">Purchased service</span> |
| 2 | Verilen hizmet<span class="en">Sold service</span> |

</div>

## Sipariş

### Sipariş türü { #orfiche-trcode }

Alanlar: [ORFICHE.TRCODE](tablolar/LG_XXX_YY_ORFICHE.md#trcode), [ORFLINE.TRCODE](tablolar/LG_XXX_YY_ORFLINE.md#trcode)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Satış siparişi<span class="en">Sales order</span> |
| 2 | Satınalma siparişi<span class="en">Purchase order</span> |

</div>

### Sipariş durumu { #orfiche-status }

Alanlar: [ORFICHE.STATUS](tablolar/LG_XXX_YY_ORFICHE.md#status)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Öneri<span class="en">Proposal</span> |
| 2 | Sevkedilemez<span class="en">Not shippable</span> |
| 4 | Sevkedilebilir<span class="en">Shippable</span> |

</div>

## Cari hesap

### Cari hesap fişi türü { #clfiche-trcode }

Alanlar: [CLFICHE.TRCODE](tablolar/LG_XXX_YY_CLFICHE.md#trcode)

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
| 45 | Verilen serbest meslek makbuzu<span class="en">Issued self-employment receipt</span> |
| 46 | Alınan serbest meslek makbuzu<span class="en">Received self-employment receipt</span> |
| 70 | Kredi kartı fişi<span class="en">Credit card slip</span> |
| 71 | Kredi kartı iade fişi<span class="en">Credit card refund slip</span> |
| 72 | Firma kredi kartı fişi<span class="en">Company credit card slip</span> |
| 73 | Firma kredi kartı iade fişi<span class="en">Company credit card refund slip</span> |

</div>

### Cari hesap hareketi türü { #clfline-trcode }

Alanlar: [CLFLINE.TRCODE](tablolar/LG_XXX_YY_CLFLINE.md#trcode). Fatura kaynaklı hareketlerde kod, 30 + INVOICE.TRCODE'dur (ör. 38 = toptan satış faturası).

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

### Borç/alacak yönü { #clfline-sign }

Alanlar: [CLFLINE.SIGN](tablolar/LG_XXX_YY_CLFLINE.md#sign), [PAYTRANS.SIGN](tablolar/LG_XXX_YY_PAYTRANS.md#sign)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Borç<span class="en">Debit</span> |
| 1 | Alacak<span class="en">Credit</span> |

</div>

### Hareketi oluşturan modül { #clfline-modulenr }

Alanlar: [CLFLINE.MODULENR](tablolar/LG_XXX_YY_CLFLINE.md#modulenr), [PAYTRANS.MODULENR](tablolar/LG_XXX_YY_PAYTRANS.md#modulenr)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 4 | Fatura<span class="en">Invoice</span> |
| 5 | Cari hesap fişi<span class="en">Account slip</span> |
| 6 | Çek/senet<span class="en">Cheque / promissory note</span> |
| 7 | Banka<span class="en">Bank</span> |
| 10 | Kasa<span class="en">Cash register</span> |

</div>

### Cari hesap kartı türü { #clcard-cardtype }

Alanlar: [CLCARD.CARDTYPE](tablolar/LG_XXX_CLCARD.md#cardtype)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Alıcı<span class="en">Customer</span> |
| 2 | Satıcı<span class="en">Vendor</span> |
| 3 | Alıcı + satıcı<span class="en">Customer and vendor</span> |
| 4 | Grup şirketi<span class="en">Group company</span> |

</div>

## Kasa

### Kasa işlemi türü { #kslines-trcode }

Alanlar: [KSLINES.TRCODE](tablolar/LG_XXX_YY_KSLINES.md#trcode)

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

### Kasa giriş/çıkış yönü { #kslines-sign }

Alanlar: [KSLINES.SIGN](tablolar/LG_XXX_YY_KSLINES.md#sign)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Giriş (borç)<span class="en">Inbound (debit)</span> |
| 1 | Çıkış (alacak)<span class="en">Outbound (credit)</span> |

</div>

## Banka

### Banka fişi türü { #bnfiche-trcode }

Alanlar: [BNFICHE.TRCODE](tablolar/LG_XXX_YY_BNFICHE.md#trcode)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Banka işlem fişi<span class="en">Bank transaction slip</span> |
| 2 | Banka virman fişi<span class="en">Bank transfer slip</span> |
| 3 | Gelen havale/EFT<span class="en">Incoming bank transfer</span> |
| 4 | Gönderilen havale/EFT<span class="en">Outgoing bank transfer</span> |
| 5 | Banka açılış fişi<span class="en">Bank opening slip</span> |
| 6 | Banka kur farkı fişi<span class="en">Bank exchange rate difference slip</span> |

</div>

### Banka hareketi türü { #bnfline-trcode }

Alanlar: [BNFLINE.TRCODE](tablolar/LG_XXX_YY_BNFLINE.md#trcode). Banka fişinden gelen satırlarda (MODULENR 7) kod, BNFICHE.TRCODE ile aynıdır.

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

### Hareketi oluşturan modül { #bnfline-modulenr }

Alanlar: [BNFLINE.MODULENR](tablolar/LG_XXX_YY_BNFLINE.md#modulenr)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 6 | Çek/senet<span class="en">Cheque / promissory note</span> |
| 7 | Banka<span class="en">Bank</span> |
| 10 | Kasa<span class="en">Cash register</span> |

</div>

### Borç/alacak yönü { #bnfline-sign }

Alanlar: [BNFLINE.SIGN](tablolar/LG_XXX_YY_BNFLINE.md#sign)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Borç (bankaya giriş)<span class="en">Debit (into the bank account)</span> |
| 1 | Alacak (bankadan çıkış)<span class="en">Credit (out of the bank account)</span> |

</div>

## Çek ve senet

### Çek/senet bordrosu türü { #csroll-trcode }

Alanlar: [CSROLL.TRCODE](tablolar/LG_XXX_YY_CSROLL.md#trcode)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Çek girişi (müşteriden)<span class="en">Cheque receipt (from customer)</span> |
| 2 | Senet girişi (müşteriden)<span class="en">Promissory note receipt (from customer)</span> |
| 3 | Çek çıkışı (cari hesaba)<span class="en">Cheque issued to account</span> |
| 4 | Senet çıkışı (cari hesaba)<span class="en">Promissory note issued to account</span> |
| 5 | Çek çıkışı (bankaya tahsile)<span class="en">Cheque sent to bank for collection</span> |
| 6 | Senet çıkışı (bankaya tahsile)<span class="en">Promissory note sent to bank for collection</span> |
| 7 | Çek çıkışı (bankaya teminata)<span class="en">Cheque given to bank as collateral</span> |
| 8 | Senet çıkışı (bankaya teminata)<span class="en">Promissory note given to bank as collateral</span> |
| 9 | İşyerleri arası işlem bordrosu (müşteri çeki)<span class="en">Inter-division roll (customer cheque)</span> |
| 10 | İşyerleri arası işlem bordrosu (müşteri senedi)<span class="en">Inter-division roll (customer note)</span> |

</div>

### Çek/senet türü { #cscard-doc }

Alanlar: [CSCARD.DOC](tablolar/LG_XXX_YY_CSCARD.md#doc)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Müşteri çeki<span class="en">Customer cheque</span> |
| 2 | Müşteri senedi<span class="en">Customer promissory note</span> |
| 3 | Kendi çekimiz<span class="en">Own cheque</span> |
| 4 | Borç senedimiz<span class="en">Own promissory note</span> |

</div>

## Genel muhasebe

### Muhasebe fişi türü { #emfiche-trcode }

Alanlar: [EMFICHE.TRCODE](tablolar/LG_XXX_YY_EMFICHE.md#trcode), [EMFLINE.TRCODE](tablolar/LG_XXX_YY_EMFLINE.md#trcode)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Açılış fişi<span class="en">Opening voucher</span> |
| 2 | Tahsil fişi<span class="en">Receipt voucher</span> |
| 3 | Tediye fişi<span class="en">Payment voucher</span> |
| 4 | Mahsup fişi<span class="en">Journal voucher</span> |
| 5 | Özel fiş<span class="en">Special voucher</span> |
| 6 | Kur farkı fişi<span class="en">Exchange rate difference voucher</span> |
| 7 | Kapanış fişi<span class="en">Closing voucher</span> |

</div>

### Fişi oluşturan modül { #emfiche-modulenr }

Alanlar: [EMFICHE.MODULENR](tablolar/LG_XXX_YY_EMFICHE.md#modulenr). Numaralandırma CLFLINE/PAYTRANS/BNFLINE.MODULENR'den farklıdır (burada 6 banka, 7 kasa).

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Genel muhasebe (doğrudan girilen fiş)<span class="en">General ledger (entered directly)</span> |
| 1 | Malzeme yönetimi<span class="en">Materials management</span> |
| 2 | Satınalma<span class="en">Purchasing</span> |
| 3 | Satış<span class="en">Sales</span> |
| 4 | Cari hesap<span class="en">Accounts</span> |
| 5 | Çek/senet<span class="en">Cheque / promissory note</span> |
| 6 | Banka<span class="en">Bank</span> |
| 7 | Kasa<span class="en">Cash register</span> |

</div>

### Borç/alacak yönü { #emfline-sign }

Alanlar: [EMFLINE.SIGN](tablolar/LG_XXX_YY_EMFLINE.md#sign)

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Borç<span class="en">Debit</span> |
| 1 | Alacak<span class="en">Credit</span> |

</div>
