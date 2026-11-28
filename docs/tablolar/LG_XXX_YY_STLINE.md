---
hide:
  - navigation
---

# STLINE

<p class="lede">Malzeme hareketleri (stok fişi ve fatura satırları)<span class="en">Item transactions (stock slip and invoice lines)</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_STLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>342</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STOCKREF`<span class="ty">int?</span> | Malzeme ya da hizmet kartı referansı<span class="en">Material or service card reference</span> |
| 3 | [`LINETYPE`](#linetype)<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 4 | `PREVLINEREF`<span class="ty">int?</span> | Üst malzeme sınıfı satır referansı<span class="en">Parent material class line reference</span> |
| 5 | `PREVLINENO`<span class="ty">smallint?</span> | Üst malzeme sınıfı satır numarası<span class="en">Parent material class line number</span> |
| 6 | `DETLINE`<span class="ty">smallint?</span> | Malzeme sınıfı satır ayrıntısı<span class="en">Detail line of material class</span> |
| 7 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Bağlı olduğu fişin türü<span class="en">Type of the parent slip</span> |
| 8 | `DATE_`<span class="ty">datetime?</span> | Fiş tarihi<span class="en">Voucher date</span> |
| 9 | `FTIME`<span class="ty">int?</span> | Fiş zamanı<span class="en">Voucher time</span> |
| 10 | `GLOBTRANS`<span class="ty">smallint?</span> | Fiş geneline uygulanır (indirim, masraf, promosyon satırları)<span class="en">Applied to slip total (discount, expense, promotion lines)</span> |
| 11 | `CALCTYPE`<span class="ty">smallint?</span> | Hesaplama türü (indirim, masraf, promosyon satırları)<span class="en">Calculation type (discount, expense, promotion lines)</span> |
| 12 | `PRODORDERREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 13 | `SOURCETYPE`<span class="ty">smallint?</span> | Kaynak türü<span class="en">Source type</span> |
| 14 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 15 | `SOURCECOSTGRP`<span class="ty">smallint?</span> | Kaynak ambar maliyet grubu<span class="en">Source warehouse cost group</span> |
| 16 | `SOURCEWSREF`<span class="ty">int?</span> | Kaynak iş istasyonu referansı<span class="en">Source workstation reference</span> |
| 17 | `SOURCEPOLNREF`<span class="ty">int?</span> | Kaynak iş emri referansı<span class="en">Source work order reference</span> |
| 18 | `DESTTYPE`<span class="ty">smallint?</span> | Hedef türü<span class="en">Target type</span> |
| 19 | `DESTINDEX`<span class="ty">smallint?</span> | Hedef ambar numarası<span class="en">Target warehouse number</span> |
| 20 | `DESTCOSTGRP`<span class="ty">smallint?</span> | Hedef ambar maliyet grubu<span class="en">Target warehouse cost group</span> |
| 21 | `DESTWSREF`<span class="ty">int?</span> | Hedef iş istasyonu referansı<span class="en">Target workstation reference</span> |
| 22 | `DESTPOLNREF`<span class="ty">int?</span> | Hedef iş emri referansı<span class="en">Target work order reference</span> |
| 23 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 24 | [`IOCODE`](#iocode)<span class="ty">smallint?</span> | Girdi/Çıktı kodu<span class="en">Input / output code</span> |
| 25 | `STFICHEREF`<span class="ty">int?</span> | Malzeme fişi referansı<span class="en">Item slip reference</span> |
| 26 | `STFICHELNNO`<span class="ty">smallint?</span> | Malzeme fişi satır numarası<span class="en">Item voucher line number</span> |
| 27 | `INVOICEREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoice reference</span> |
| 28 | `INVOICELNNO`<span class="ty">smallint?</span> | Fatura satır numarası<span class="en">Invoice line number</span> |
| 29 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Customer/vendor account reference</span> |
| 30 | `ORDTRANSREF`<span class="ty">int?</span> | Sipariş satırı referansı<span class="en">Order line reference</span> |
| 31 | `ORDFICHEREF`<span class="ty">int?</span> | Sipariş fişi referansı<span class="en">Order voucher reference</span> |
| 32 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 33 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 34 | `VATACCREF`<span class="ty">int?</span> | KDV muhasebe hesabı referansı<span class="en">VAT GL account reference</span> |
| 35 | `VATCENTERREF`<span class="ty">int?</span> | KDV masraf merkezi referansı<span class="en">VAT cost center reference</span> |
| 36 | `PRACCREF`<span class="ty">int?</span> | Promosyon hesabı referansı<span class="en">Promotion account reference</span> |
| 37 | `PRCENTERREF`<span class="ty">int?</span> | Promosyon masraf merkezi referansı<span class="en">Promotion cost center reference</span> |
| 38 | `PRVATACCREF`<span class="ty">int?</span> | Promosyon KDV muhasebe hesabı referansı<span class="en">Promotion VAT GL account reference</span> |
| 39 | `PRVATCENREF`<span class="ty">int?</span> | Promosyon KDV masraf merkezi referansı<span class="en">Promotion VAT cost center reference</span> |
| 40 | `PROMREF`<span class="ty">int?</span> | Promosyon kartı referansı<span class="en">Promotion card reference</span> |
| 41 | `PAYDEFREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 42 | `SPECODE`<span class="ty">varchar(17)?</span> | Özel kod<span class="en">Special code</span> |
| 43 | `DELVRYCODE`<span class="ty">varchar(11)?</span> | Teslimat kodu<span class="en">Delivery code</span> |
| 44 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 45 | `PRICE`<span class="ty">float?</span> | Birim fiyat<span class="en">Unit price</span> |
| 46 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 47 | `PRCURR`<span class="ty">smallint?</span> | Fiyatlandırma dövizi türü<span class="en">Pricing currency</span> |
| 48 | `PRPRICE`<span class="ty">float?</span> | Fiyat (fiyatlandırma dövizi)<span class="en">Price in pricing currency</span> |
| 49 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 50 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 51 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 52 | `DISTCOST`<span class="ty">float?</span> | Satıra dağıtılan maliyet<span class="en">Distributed cost to line</span> |
| 53 | `DISTDISC`<span class="ty">float?</span> | Satıra dağıtılan indirim<span class="en">Distributed discount to line</span> |
| 54 | `DISTEXP`<span class="ty">float?</span> | Satıra dağıtılan masraf<span class="en">Distributed surcharge to line</span> |
| 55 | `DISTPROM`<span class="ty">float?</span> | Satıra dağıtılan promosyon<span class="en">Distributed promotion to line</span> |
| 56 | `DISCPER`<span class="ty">float?</span> | İndirim yüzdesi<span class="en">Percentage of discount</span> |
| 57 | `LINEEXP`<span class="ty">varchar(251)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 58 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 59 | `USREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 60 | `UINFO1`<span class="ty">float?</span> | Birim çevrim katsayısı 1<span class="en">Unit conversion factor 1</span> |
| 61 | `UINFO2`<span class="ty">float?</span> | Birim çevrim katsayısı 2<span class="en">Unit conversion factor 2</span> |
| 62 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 63 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 64 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 65 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 66 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 67 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 68 | `PLNAMOUNT`<span class="ty">float?</span> | Planlanan miktar<span class="en">Planned quantity</span> |
| 69 | `VATINC`<span class="ty">smallint?</span> | KDV Dahil/Hariç<span class="en">Included / excluded VAT</span> |
| 70 | `VAT`<span class="ty">float?</span> | KDV<span class="en">VAT</span> |
| 71 | `VATAMNT`<span class="ty">float?</span> | Net KDV tutarı<span class="en">Net VAT amount</span> |
| 72 | `VATMATRAH`<span class="ty">float?</span> | KDV matrahı<span class="en">VAT base amount</span> |
| 73 | `BILLEDITEM`<span class="ty">int?</span> | Faturalanacak malzeme<span class="en">Item that need to be billed</span> |
| 74 | `BILLED`<span class="ty">smallint?</span> | Faturalanmış<span class="en">Billed</span> |
| 75 | `CPSTFLAG`<span class="ty">smallint?</span> | Karma koli satırı<span class="en">Mixed case line</span> |
| 76 | `RETCOSTTYPE`<span class="ty">smallint?</span> | İade hareketi maliyet türü<span class="en">Return transaction cost type</span> |
| 77 | `SOURCELINK`<span class="ty">int?</span> | İade edilen kaynak hareketin referansı<span class="en">Returned source transaction reference</span> |
| 78 | `RETCOST`<span class="ty">float?</span> | İade fişi için iade maliyeti<span class="en">Return cost for return voucher</span> |
| 79 | `RETCOSTCURR`<span class="ty">float?</span> | İade maliyeti (raporlama dövizi)<span class="en">Return cost (reporting currency)</span> |
| 80 | `OUTCOST`<span class="ty">float?</span> | Çıkış maliyeti<span class="en">Output cost</span> |
| 81 | `OUTCOSTCURR`<span class="ty">float?</span> | Çıkış maliyeti (raporlama dövizi)<span class="en">Output cost (reporting currency)</span> |
| 82 | `RETAMOUNT`<span class="ty">float?</span> | İade miktarı<span class="en">Return quantity</span> |
| 83 | `FAREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 84 | `FAATTRIB`<span class="ty">smallint?</span> | Sabit kıymet kaydı bağlantı türü<span class="en">Fixed asset record relation type</span> |
| 85 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 86 | `LINENET`<span class="ty">float?</span> | Net satır toplamı<span class="en">Net line total</span> |
| 87 | `DISTADDEXP`<span class="ty">float?</span> | Satıra dağıtılan ek masraf<span class="en">Distributed additional surcharge to line</span> |
| 88 | `FADACCREF`<span class="ty">int?</span> | Sabit kıymet birikmiş amortisman hesabı referansı<span class="en">Fixed asset accumulated depreciation account reference</span> |
| 89 | `FADCENTERREF`<span class="ty">int?</span> | Sabit kıymet birikmiş amortisman masraf merkezi referansı<span class="en">Fixed asset accumulated depreciation cost center reference</span> |
| 90 | `FARACCREF`<span class="ty">int?</span> | Sabit kıymet değerleme muhasebe hesabı referansı<span class="en">Fixed asset revaluation GL account reference</span> |
| 91 | `FARCENTERREF`<span class="ty">int?</span> | Sabit kıymet değerleme masraf merkezi referansı<span class="en">Fixed asset revaluation cost center reference</span> |
| 92 | `DIFFPRICE`<span class="ty">float?</span> | Fiyat farkı toplamı<span class="en">Price difference total</span> |
| 93 | `DIFFPRCOST`<span class="ty">float?</span> | Fiyat farkı maliyeti<span class="en">Cost because of price difference</span> |
| 94 | `DECPRDIFF`<span class="ty">smallint?</span> | Azalan fiyat farkı<span class="en">Decreasing price difference</span> |
| 95 | `LPRODSTAT`<span class="ty">smallint?</span> | Durumu<span class="en">Status</span> |
| 96 | `PRDEXPTOTAL`<span class="ty">float?</span> | Üretimden girişe eklenen masraf toplamı<span class="en">Total expenses added to production input</span> |
| 97 | `DIFFREPPRICE`<span class="ty">float?</span> | Fiyat farkı toplamı (raporlama dövizi)<span class="en">Price difference total (reporting currency)</span> |
| 98 | `DIFFPRCRCOST`<span class="ty">float?</span> | Fiyat farkı maliyeti (raporlama dövizi)<span class="en">Cost due to price difference (reporting currency)</span> |
| 99 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 100 | `FAPLACCREF`<span class="ty">int?</span> | Sabit kıymet kâr/zarar muhasebe hesabı referansı<span class="en">Fixed asset profit/loss GL account reference</span> |
| 101 | `FAPLCENTERREF`<span class="ty">int?</span> | Sabit kıymet kâr/zarar masraf merkezi referansı<span class="en">Fixed asset profit/loss cost center reference</span> |
| 102 | `OUTPUTIDCODE`<span class="ty">varchar(25)?</span> | Çıkış izleme kodu<span class="en">Output tracking code</span> |
| 103 | `DREF`<span class="ty">int?</span> | Dağıtım şablonu referansı<span class="en">Distribution template reference</span> |
| 104 | `COSTRATE`<span class="ty">float?</span> | Üretimden giriş fişi satır maliyeti yüzdesi<span class="en">Percentage of line cost for input from production slip</span> |
| 105 | `XPRICEUPD`<span class="ty">smallint?</span> | (Bayi kullanımı için)<span class="en">Internal usage</span> |
| 106 | `XPRICE`<span class="ty">float?</span> | (Bayi kullanımı için)<span class="en">Internal usage</span> |
| 107 | `XREPRATE`<span class="ty">float?</span> | (Bayi kullanımı için)<span class="en">Internal usage</span> |
| 108 | `DISTCOEF`<span class="ty">float?</span> | Fiyat farkı dağıtım faktörü<span class="en">Price difference distribution factor</span> |
| 109 | `TRANSQCOK`<span class="ty">smallint?</span> | Kalite kontrol uygunluğu<span class="en">Inspection conformity</span> |
| 110 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 111 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 112 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 113 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 114 | `POLINEREF`<span class="ty">int?</span> | Üretim emri satır referansı<span class="en">Production order line reference</span> |
| 115 | `PLNSTTRANSREF`<span class="ty">int?</span> | Planlanan malzeme hareketi referansı<span class="en">Planned item transaction reference</span> |
| 116 | `NETDISCFLAG`<span class="ty">smallint?</span> | Net indirim satırı ve tutar işareti<span class="en">Net discount line and amount flag</span> |
| 117 | `NETDISCPERC`<span class="ty">float?</span> | Net indirim oranı (%)<span class="en">Net discount rate (%)</span> |
| 118 | `NETDISCAMNT`<span class="ty">float?</span> | Net indirim tutarı<span class="en">Net discount amount</span> |
| 119 | `VATCALCDIFF`<span class="ty">float?</span> | Alım faturasında KDV farkı<span class="en">VAT difference in purchase invoice</span> |
| 120 | `CONDITIONREF`<span class="ty">int?</span> | Satınalma / satış koşulları referansı<span class="en">Purchase / sales condition reference</span> |
| 121 | `DISTORDERREF`<span class="ty">int?</span> | Dağıtım emri referansı<span class="en">Distribution order reference</span> |
| 122 | `DISTORDLINEREF`<span class="ty">int?</span> | Dağıtım emri satırı referansı<span class="en">Distribution order line reference</span> |
| 123 | `CAMPAIGNREFS1`<span class="ty">int?</span> | Kampanya kartı referansı 1<span class="en">Campaign card reference 1</span> |
| 124 | `CAMPAIGNREFS2`<span class="ty">int?</span> | Kampanya kartı referansı 2<span class="en">Campaign card reference 2</span> |
| 125 | `CAMPAIGNREFS3`<span class="ty">int?</span> | Kampanya kartı referansı 3<span class="en">Campaign card reference 3</span> |
| 126 | `CAMPAIGNREFS4`<span class="ty">int?</span> | Kampanya kartı referansı 4<span class="en">Campaign card reference 4</span> |
| 127 | `CAMPAIGNREFS5`<span class="ty">int?</span> | Kampanya kartı referansı 5<span class="en">Campaign card reference 5</span> |
| 128 | `POINTCAMPREF`<span class="ty">int?</span> | Puan kampanyası referansı<span class="en">Point campaign reference</span> |
| 129 | `CAMPPOINT`<span class="ty">float?</span> | Kampanya puanı<span class="en">Campaign point</span> |
| 130 | `PROMCLASITEMREF`<span class="ty">int?</span> | Kampanyadan kazanılan promosyon malzeme sınıfı referansı<span class="en">Promotion item class reference (earned from campaign)</span> |
| 131 | `CMPGLINEREF`<span class="ty">int?</span> | Kampanya satırı referansı<span class="en">Campaign line reference</span> |
| 132 | `PLNSTTRANSPERNR`<span class="ty">int?</span> | Planlanan malzeme hareketi dönem numarası<span class="en">Planned item transaction period number</span> |
| 133 | `PORDCLSPLNAMNT`<span class="ty">float?</span> | Planlanan kapanış miktarı<span class="en">Planned closed amount</span> |
| 134 | `VENDCOMM`<span class="ty">float?</span> | Komisyon oranı<span class="en">Commission rate</span> |
| 135 | `PREVIOUSOUTCOST`<span class="ty">float?</span> | Önceki çıkış maliyeti<span class="en">Previous output cost</span> |
| 136 | `COSTOFSALEACCREF`<span class="ty">int?</span> | Satış maliyeti muhasebe hesabı referansı<span class="en">Cost of sales general ledger account reference</span> |
| 137 | `PURCHACCREF`<span class="ty">int?</span> | Satınalma muhasebe hesabı referansı<span class="en">Purchase general ledger account reference</span> |
| 138 | `COSTOFSALECNTREF`<span class="ty">int?</span> | Satış maliyeti masraf merkezi referansı<span class="en">Cost of sales cost center reference</span> |
| 139 | `PURCHCENTREF`<span class="ty">int?</span> | Satınalma masraf merkezi referansı<span class="en">Purchase cost center reference</span> |
| 140 | `PREVOUTCOSTCURR`<span class="ty">float?</span> | Önceki çıkış maliyeti (raporlama dövizi)<span class="en">Previous output cost (reporting currency)</span> |
| 141 | `ABVATAMOUNT`<span class="ty">float?</span> | AB KDV tutarı<span class="en">EU VAT amount</span> |
| 142 | `ABVATSTATUS`<span class="ty">int?</span> | KDV hesaplama durumu<span class="en">VAT calculating status</span> |
| 143 | `PRRATE`<span class="ty">float?</span> | Fiyatlandırma dövizi kuru<span class="en">Pricing currency exchange rate</span> |
| 144 | `ADDTAXRATE`<span class="ty">float?</span> | Ek vergi oranı<span class="en">Additional tax rate</span> |
| 145 | `ADDTAXCONVFACT`<span class="ty">float?</span> | Ek vergi çevrim katsayısı<span class="en">Additional tax conversion factor</span> |
| 146 | `ADDTAXAMOUNT`<span class="ty">float?</span> | Ek vergi tutarı<span class="en">Additional tax amount</span> |
| 147 | `ADDTAXPRCOST`<span class="ty">float?</span> | Ek vergi maliyeti<span class="en">Additional tax cost</span> |
| 148 | `ADDTAXRETCOST`<span class="ty">float?</span> | Ek vergi iade maliyeti<span class="en">Additional tax return cost</span> |
| 149 | `ADDTAXRETCOSTCURR`<span class="ty">float?</span> | Ek vergi iade maliyeti (raporlama dövizi)<span class="en">Additional tax return cost (reporting currency)</span> |
| 150 | `GROSSUINFO1`<span class="ty">float?</span> | Brüt birim çevrim katsayısı 1<span class="en">Gross unit conversion factor 1</span> |
| 151 | `GROSSUINFO2`<span class="ty">float?</span> | Brüt birim çevrim katsayısı 2<span class="en">Gross unit conversion factor 2</span> |
| 152 | `ADDTAXPRCOSTCURR`<span class="ty">float?</span> | Ek vergi maliyeti (raporlama dövizi)<span class="en">Additional tax cost (reporting currency)</span> |
| 153 | `ADDTAXACCREF`<span class="ty">int?</span> | Ek vergi genel muhasebe hesabı referansı<span class="en">Additional tax general ledger account reference</span> |
| 154 | `ADDTAXCENTERREF`<span class="ty">int?</span> | Ek vergi masraf merkezi referansı<span class="en">Additional tax cost center reference</span> |
| 155 | `ADDTAXAMNTISUPD`<span class="ty">smallint?</span> | Ek vergi tutarı elle değiştirildi<span class="en">Additional tax amount manually edited</span> |
| 156 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 157 | `ADDTAXCOSACCREF`<span class="ty">int?</span> | İndirilecek ÖTV muhasebe hesabı referansı<span class="en">Reduced additional tax G/L account reference</span> |
| 158 | `ADDTAXCOSCNTREF`<span class="ty">int?</span> | İndirilecek ÖTV masraf merkezi referansı<span class="en">Reduced additional tax cost center reference</span> |
| 159 | `PREVIOUSATAXPRCOST`<span class="ty">float?</span> | Önceki ek vergi maliyeti<span class="en">Previous additional tax cost</span> |
| 160 | `PREVATAXPRCOSTCURR`<span class="ty">float?</span> | Önceki ek vergi maliyeti (raporlama dövizi)<span class="en">Previous additional tax cost (reporting currency)</span> |
| 161 | `PRDORDTOTCOEF`<span class="ty">float?</span> | Üretimden girişler toplamı (miktar * maliyet katsayısı)<span class="en">Total of input from production (quantity * cost factor)</span> |
| 162 | `DEMPEGGEDAMNT`<span class="ty">float?</span> | Talep karşılamada kullanılan miktar<span class="en">Quantity used in demand delivery</span> |
| 163 | `STDUNITCOST`<span class="ty">float?</span> | Standart malzeme maliyeti<span class="en">Standard material cost</span> |
| 164 | `STDRPUNITCOST`<span class="ty">float?</span> | Standart malzeme maliyeti (raporlama dövizi)<span class="en">Standard material cost (reporting currency)</span> |
| 165 | `COSTDIFFACCREF`<span class="ty">int?</span> | Maliyet farkı muhasebe hesabı referansı<span class="en">Cost difference GL account reference</span> |
| 166 | `COSTDIFFCENREF`<span class="ty">int?</span> | Maliyet farkı masraf merkezi referansı<span class="en">Cost difference cost center reference</span> |
| 167 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 168 | `ADDTAXDISCAMOUNT`<span class="ty">float?</span> | Ek vergi indirim tutarı<span class="en">Additional tax discount amount</span> |
| 169 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 170 | `EXIMFICHENO`<span class="ty">varchar(31)?</span> | İthalat/ihracat dosya numarası<span class="en">Import/export file number</span> |
| 171 | `EXIMFCTYPE`<span class="ty">smallint?</span> | İthalat / ihracat fiş türü<span class="en">Foreign trade slip type</span> |
| 172 | `TRANSEXPLINE`<span class="ty">smallint?</span> | Navlun masraf satırı<span class="en">Freight expense line</span> |
| 173 | `INSEXPLINE`<span class="ty">smallint?</span> | Sigorta masraf satırı<span class="en">Insurance expense line</span> |
| 174 | `EXIMWHFCREF`<span class="ty">int?</span> | İthalat / ihracat ambar fişi referansı<span class="en">Import / export warehouse slip reference</span> |
| 175 | `EXIMWHLNREF`<span class="ty">int?</span> | İthalat / ihracat ambar hareketi referansı<span class="en">Import / export warehouse transaction reference</span> |
| 176 | `EXIMFILEREF`<span class="ty">int?</span> | İthalat/ihracat dosyası referansı<span class="en">Import/export file reference</span> |
| 177 | `EXIMPROCNR`<span class="ty">smallint?</span> | İthalat / ihracat hareket emri<span class="en">Foreign trade transaction order</span> |
| 178 | `EISRVDSTTYP`<span class="ty">smallint?</span> | Hizmet dağıtım türü<span class="en">Service distribution type</span> |
| 179 | `MAINSTLNREF`<span class="ty">int?</span> | Ana malzeme hareketi referansı<span class="en">Main item transaction reference</span> |
| 180 | `MADEOFSHRED`<span class="ty">smallint?</span> | Parçalama yoluyla oluşturuldu<span class="en">Created by splitting</span> |
| 181 | `FROMORDWITHPAY`<span class="ty">smallint?</span> | Ödemeli siparişten oluşturuldu<span class="en">Created from an order with payment</span> |
| 182 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 183 | `STATUS`<span class="ty">smallint?</span> | Durumu<span class="en">Status</span> |
| 184 | `DORESERVE`<span class="ty">smallint?</span> | Malzeme rezerve edilecek<span class="en">Item to be reserved</span> |
| 185 | `POINTCAMPREFS1`<span class="ty">int?</span> | Puan kampanyası referansı 1<span class="en">Point campaign reference 1</span> |
| 186 | `POINTCAMPREFS2`<span class="ty">int?</span> | Puan kampanyası referansı 2<span class="en">Point campaign reference 2</span> |
| 187 | `POINTCAMPREFS3`<span class="ty">int?</span> | Puan kampanyası referansı 3<span class="en">Point campaign reference 3</span> |
| 188 | `POINTCAMPREFS4`<span class="ty">int?</span> | Puan kampanyası referansı 4<span class="en">Point campaign reference 4</span> |
| 189 | `CAMPPOINTS1`<span class="ty">float?</span> | Kampanya puanı 1<span class="en">Campaign points 1</span> |
| 190 | `CAMPPOINTS2`<span class="ty">float?</span> | Kampanya puanı 2<span class="en">Campaign points 2</span> |
| 191 | `CAMPPOINTS3`<span class="ty">float?</span> | Kampanya puanı 3<span class="en">Campaign points 3</span> |
| 192 | `CAMPPOINTS4`<span class="ty">float?</span> | Kampanya puanı 4<span class="en">Campaign points 4</span> |
| 193 | `CMPGLINEREFS1`<span class="ty">int?</span> | Ek kampanya satırı referansı 1<span class="en">Additional campaign line reference 1</span> |
| 194 | `CMPGLINEREFS2`<span class="ty">int?</span> | Ek kampanya satırı referansı 2<span class="en">Additional campaign line reference 2</span> |
| 195 | `CMPGLINEREFS3`<span class="ty">int?</span> | Ek kampanya satırı referansı 3<span class="en">Additional campaign line reference 3</span> |
| 196 | `CMPGLINEREFS4`<span class="ty">int?</span> | Ek kampanya satırı referansı 4<span class="en">Additional campaign line reference 4</span> |
| 197 | `PRCLISTREF`<span class="ty">int?</span> | Fiyat kartı referansı<span class="en">Price card reference</span> |
| 198 | `PORDSYMOUTLN`<span class="ty">smallint?</span> |  |
| 199 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 200 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 201 | `EXADDTAXRATE`<span class="ty">float?</span> |  |
| 202 | `EXADDTAXCONVF`<span class="ty">float?</span> |  |
| 203 | `EXADDTAXAREF`<span class="ty">int?</span> |  |
| 204 | `EXADDTAXCREF`<span class="ty">int?</span> |  |
| 205 | `OTHRADDTAXAREF`<span class="ty">int?</span> |  |
| 206 | `OTHRADDTAXCREF`<span class="ty">int?</span> |  |
| 207 | `EXADDTAXAMNT`<span class="ty">float?</span> |  |
| 208 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 209 | `ALTPROMFLAG`<span class="ty">smallint?</span> |  |
| 210 | `EIDISTFLNNR`<span class="ty">smallint?</span> |  |
| 211 | `EXIMTYPE`<span class="ty">smallint?</span> |  |
| 212 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 213 | `CANDEDUCT`<span class="ty">smallint?</span> | Tevkifat uygulanabilir<span class="en">Withholding applicable</span> |
| 214 | `OUTREMAMNT`<span class="ty">float?</span> |  |
| 215 | `OUTREMCOST`<span class="ty">float?</span> |  |
| 216 | `OUTREMCOSTCURR`<span class="ty">float?</span> |  |
| 217 | `REFLVATACCREF`<span class="ty">int?</span> |  |
| 218 | `REFLVATOTHACCREF`<span class="ty">int?</span> |  |
| 219 | `PARENTLNREF`<span class="ty">int?</span> | Üst satır referansı<span class="en">Parent line reference</span> |
| 220 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 221 | `INEFFECTIVECOST`<span class="ty">smallint?</span> |  |
| 222 | `ADDTAXVATMATRAH`<span class="ty">float?</span> | Ek vergi KDV matrahı<span class="en">Additional tax VAT base</span> |
| 223 | `REFLACCREF`<span class="ty">int?</span> |  |
| 224 | `REFLOTHACCREF`<span class="ty">int?</span> |  |
| 225 | `CAMPPAYDEFREF`<span class="ty">int?</span> |  |
| 226 | `FAREGBINDDATE`<span class="ty">datetime?</span> |  |
| 227 | `RELTRANSLNREF`<span class="ty">int?</span> | İlişkili satır referansı<span class="en">Related line reference</span> |
| 228 | `FROMTRANSFER`<span class="ty">smallint?</span> |  |
| 229 | `COSTDISTPRICE`<span class="ty">float?</span> | Dağıtılan maliyet tutarı<span class="en">Distributed cost amount</span> |
| 230 | `COSTDISTREPPRICE`<span class="ty">float?</span> | Dağıtılan maliyet tutarı (raporlama dövizi)<span class="en">Distributed cost amount (reporting currency)</span> |
| 231 | `DIFFPRICEUFRS`<span class="ty">float?</span> | Fiyat farkı toplamı (UFRS)<span class="en">Price difference total (IFRS)</span> |
| 232 | `DIFFREPPRICEUFRS`<span class="ty">float?</span> | Toplam fiyat farkı (raporlama dövizi, UFRS)<span class="en">Total price difference in reporting currency (IFRS)</span> |
| 233 | `OUTCOSTUFRS`<span class="ty">float?</span> | Çıkış maliyeti (UFRS)<span class="en">Output cost (IFRS)</span> |
| 234 | `OUTCOSTCURRUFRS`<span class="ty">float?</span> | Dövizli çıkış maliyeti (UFRS)<span class="en">Output cost in foreign currency (IFRS)</span> |
| 235 | `DIFFPRCOSTUFRS`<span class="ty">float?</span> | Fiyat farkı maliyeti (UFRS)<span class="en">Cost due to price difference (IFRS)</span> |
| 236 | `DIFFPRCRCOSTUFRS`<span class="ty">float?</span> | Fiyat farkıyla oluşan maliyet (raporlama dövizi, UFRS)<span class="en">Reporting currency cost due to price difference (IFRS)</span> |
| 237 | `RETCOSTUFRS`<span class="ty">float?</span> | İade fişi için iade maliyeti (UFRS)<span class="en">Return cost for return slip (IFRS)</span> |
| 238 | `RETCOSTCURRUFRS`<span class="ty">float?</span> | İade fişi için dövizli iade maliyeti (UFRS)<span class="en">Return cost in currency for return slip (IFRS)</span> |
| 239 | `OUTREMCOSTUFRS`<span class="ty">float?</span> |  |
| 240 | `OUTREMCOSTCURRUFRS`<span class="ty">float?</span> |  |
| 241 | `INFIDXUFRS`<span class="ty">float?</span> | UFRS enflasyon endeksi<span class="en">IFRS inflation index</span> |
| 242 | `ADJPRICEUFRS`<span class="ty">float?</span> |  |
| 243 | `ADJREPPRICEUFRS`<span class="ty">float?</span> |  |
| 244 | `ADJPRCOSTUFRS`<span class="ty">float?</span> |  |
| 245 | `ADJPRCRCOSTUFRS`<span class="ty">float?</span> |  |
| 246 | `COSTDISTPRICEUFRS`<span class="ty">float?</span> | Dağıtılan maliyet tutarı (UFRS)<span class="en">Distributed cost amount (IFRS)</span> |
| 247 | `COSTDISTREPPRICEUFRS`<span class="ty">float?</span> | Dağıtılan maliyet tutarı (raporlama dövizi, UFRS)<span class="en">Distributed cost amount (reporting currency, IFRS)</span> |
| 248 | `PURCHACCREFUFRS`<span class="ty">int?</span> | Satınalma muhasebe hesabı referansı (UFRS)<span class="en">Purchase GL account reference (IFRS)</span> |
| 249 | `PURCHCENTREFUFRS`<span class="ty">int?</span> | Satınalma masraf merkezi referansı (UFRS)<span class="en">Purchase cost center reference (IFRS)</span> |
| 250 | `COSACCREFUFRS`<span class="ty">int?</span> | Satış maliyeti muhasebe hesabı referansı (UFRS)<span class="en">Cost of sales GL account reference (IFRS)</span> |
| 251 | `COSCNTREFUFRS`<span class="ty">int?</span> | Satış maliyeti masraf merkezi referansı (UFRS)<span class="en">Cost of sales cost center reference (IFRS)</span> |
| 252 | `PROUTCOSTUFRSDIFF`<span class="ty">float?</span> |  |
| 253 | `PROUTCOSTCRUFRSDIFF`<span class="ty">float?</span> |  |
| 254 | `UNDERDEDUCTLIMIT`<span class="ty">smallint?</span> | Tevkifat limitinin altında<span class="en">Below withholding limit</span> |
| 255 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 256 | `DEDUCTIONPART1`<span class="ty">smallint?</span> | Tevkifat oranı (pay)<span class="en">Withholding rate (numerator)</span> |
| 257 | `DEDUCTIONPART2`<span class="ty">smallint?</span> | Tevkifat oranı (payda)<span class="en">Withholding rate (denominator)</span> |
| 258 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 259 | `SPECODE2`<span class="ty">varchar(41)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 260 | `OFFERREF`<span class="ty">int?</span> | Teklif referansı<span class="en">Offer reference</span> |
| 261 | `OFFTRANSREF`<span class="ty">int?</span> | Teklif satırı referansı<span class="en">Offer line reference</span> |
| 262 | `VATEXCEPTREASON`<span class="ty">varchar(201)?</span> | KDV istisna sebebi<span class="en">VAT exemption reason</span> |
| 263 | `PLNDEFSERILOTNO`<span class="ty">varchar(101)?</span> |  |
| 264 | `PLNUNRSRVAMOUNT`<span class="ty">float?</span> |  |
| 265 | `PORDCLSPLNUNRSRVAMNT`<span class="ty">float?</span> |  |
| 266 | `LPRODRSRVSTAT`<span class="ty">smallint?</span> |  |
| 267 | `FALINKTYPE`<span class="ty">smallint?</span> |  |
| 268 | `DEDUCTCODE`<span class="ty">varchar(11)?</span> | Tevkifat kodu<span class="en">Withholding code</span> |
| 269 | `UPDTHISLINE`<span class="ty">smallint?</span> |  |
| 270 | `VATEXCEPTCODE`<span class="ty">varchar(11)?</span> | KDV istisna kodu<span class="en">VAT exemption code</span> |
| 271 | `PORDERFICHENO`<span class="ty">varchar(17)?</span> | Üretim emri fiş numarası<span class="en">Production order number</span> |
| 272 | `QPRODFCREF`<span class="ty">int?</span> |  |
| 273 | `RELTRANSFCREF`<span class="ty">int?</span> | İlişkili fiş referansı<span class="en">Related slip reference</span> |
| 274 | `ATAXEXCEPTREASON`<span class="ty">varchar(201)?</span> | Ek vergi istisna nedeni<span class="en">Additional tax exemption reason</span> |
| 275 | `ATAXEXCEPTCODE`<span class="ty">varchar(11)?</span> | Ek vergi istisna kodu<span class="en">Additional tax exemption code</span> |
| 276 | `PRODORDERTYP`<span class="ty">smallint?</span> |  |
| 277 | `SUBCONTORDERREF`<span class="ty">int?</span> | Fason sipariş referansı<span class="en">Subcontracting order reference</span> |
| 278 | `QPRODFCTYP`<span class="ty">smallint?</span> |  |
| 279 | `PRDORDSLPLNRESERVE`<span class="ty">smallint?</span> |  |
| 280 | `INFDATE`<span class="ty">datetime?</span> |  |
| 281 | `DESTSTATUS`<span class="ty">smallint?</span> |  |
| 282 | `REGTYPREF`<span class="ty">int?</span> |  |
| 283 | `FAPROFITACCREF`<span class="ty">int?</span> | Sabit kıymet kâr hesabı referansı<span class="en">Fixed asset profit account reference</span> |
| 284 | `FAPROFITCENTREF`<span class="ty">int?</span> | Sabit kıymet kâr masraf merkezi referansı<span class="en">Fixed asset profit cost center reference</span> |
| 285 | `FALOSSACCREF`<span class="ty">int?</span> | Sabit kıymet zarar hesabı referansı<span class="en">Fixed asset loss account reference</span> |
| 286 | `FALOSSCENTREF`<span class="ty">int?</span> | Sabit kıymet zarar masraf merkezi referansı<span class="en">Fixed asset loss cost center reference</span> |
| 287 | `CPACODE`<span class="ty">varchar(25)?</span> | CPA kodu<span class="en">CPA code</span> |
| 288 | `GTIPCODE`<span class="ty">varchar(25)?</span> | GTİP kodu<span class="en">Customs tariff (GTIP) code</span> |
| 289 | `PUBLICCOUNTRYREF`<span class="ty">int?</span> |  |
| 290 | `QPRODITEMTYPE`<span class="ty">smallint?</span> |  |
| 291 | `FUTMONTHCNT`<span class="ty">smallint?</span> | Gelecek ay sayısı<span class="en">Number of future months</span> |
| 292 | `FUTMONTHBEGDATE`<span class="ty">int?</span> | Gelecek aylar başlangıç tarihi<span class="en">Future months start date</span> |
| 293 | `QCTRANSFERREF`<span class="ty">int?</span> |  |
| 294 | `QCTRANSFERAMNT`<span class="ty">float?</span> |  |
| 295 | `FUTMONTHENDDATE`<span class="ty">datetime?</span> | Gelecek aylar bitiş tarihi<span class="en">Future months end date</span> |
| 296 | `KKEGACCREF`<span class="ty">int?</span> | KKEG muhasebe hesabı referansı<span class="en">Non-deductible expense GL account reference</span> |
| 297 | `KKEGCENTREF`<span class="ty">int?</span> | KKEG masraf merkezi referansı<span class="en">Non-deductible expense cost center reference</span> |
| 298 | `MNTORDERFREF`<span class="ty">int?</span> | Bakım iş emri referansı<span class="en">Maintenance order reference</span> |
| 299 | `FAKKEGAMOUNT`<span class="ty">float?</span> | Sabit kıymet kanunen kabul edilmeyen gider tutarı<span class="en">Fixed asset non-deductible expense amount</span> |
| 300 | `MIDDLEMANEXPTYP`<span class="ty">smallint?</span> |  |
| 301 | `EXPRACCREF`<span class="ty">int?</span> |  |
| 302 | `EXPRCNTRREF`<span class="ty">int?</span> |  |
| 303 | `KKEGVATACCREF`<span class="ty">int?</span> | KKEG KDV muhasebe hesabı referansı<span class="en">Non-deductible expense VAT GL account reference</span> |
| 304 | `KKEGVATCENTREF`<span class="ty">int?</span> | KKEG KDV masraf merkezi referansı<span class="en">Non-deductible expense VAT cost center reference</span> |
| 305 | `MARKINGTAGNO`<span class="ty">varchar(21)?</span> |  |
| 306 | `OWNER`<span class="ty">varchar(201)?</span> |  |
| 307 | `TCKTAXNR`<span class="ty">varchar(16)?</span> |  |
| 308 | `FUTMONTHBEGDATE_`<span class="ty">datetime?</span> | Gelecek aylar başlangıç tarihi<span class="en">Future months start date</span> |
| 309 | `ADDTAXVATACCREF`<span class="ty">int?</span> | Ek vergi KDV muhasebe hesabı referansı<span class="en">Additional tax VAT GL account reference</span> |
| 310 | `ADDTAXVATCENREF`<span class="ty">int?</span> | Ek vergi KDV masraf merkezi referansı<span class="en">Additional tax VAT cost center reference</span> |
| 311 | `EXPDAYS`<span class="ty">smallint?</span> |  |
| 312 | `CANCELLEDINVREF1`<span class="ty">int?</span> |  |
| 313 | `CANCELLEDINVREF2`<span class="ty">int?</span> |  |
| 314 | `CANCELLEDINVREF3`<span class="ty">int?</span> |  |
| 315 | `CANCELLEDINVREF4`<span class="ty">int?</span> |  |
| 316 | `FROMINTEGTYPE`<span class="ty">smallint?</span> |  |
| 317 | `FROMINTEGREF`<span class="ty">int?</span> |  |
| 318 | `TAXFREEACCREF`<span class="ty">int?</span> |  |
| 319 | `TAXFREECNTRREF`<span class="ty">int?</span> |  |
| 320 | `EISRVDSTADDTAXINC`<span class="ty">smallint?</span> |  |
| 321 | `QCTRANSFERREF2`<span class="ty">int?</span> |  |
| 322 | `QCTRANSFERAMNT2`<span class="ty">float?</span> |  |
| 323 | `ITMDISC`<span class="ty">smallint?</span> |  |
| 324 | `ADDTAXREF`<span class="ty">int?</span> | Ek vergi referansı<span class="en">Additional tax reference</span> |
| 325 | `ADDTAXEFFECTKDV`<span class="ty">smallint?</span> | Ek vergi KDV matrahını etkiler<span class="en">Additional tax affects VAT base</span> |
| 326 | `ADDTAXINLINENET`<span class="ty">smallint?</span> | Ek vergi satır net tutarına dahil<span class="en">Additional tax included in line net amount</span> |
| 327 | `ORDFICHECMREF`<span class="ty">int?</span> |  |
| 328 | `PROUTCOSTINFLDIFF`<span class="ty">float?</span> |  |
| 329 | `PROUTCOSTCRINFLDIFF`<span class="ty">float?</span> |  |
| 330 | `ORGPRICE`<span class="ty">float?</span> |  |
| 331 | `COSCNTREFINFL`<span class="ty">int?</span> | Satış maliyeti masraf merkezi referansı (enflasyon muhasebesi)<span class="en">Cost of sales cost center reference (inflation accounting)</span> |
| 332 | `PURCHACCREFINFL`<span class="ty">int?</span> | Satınalma muhasebe hesabı referansı (enflasyon muhasebesi)<span class="en">Purchase GL account reference (inflation accounting)</span> |
| 333 | `PURCHCENTREFINFL`<span class="ty">int?</span> | Satınalma masraf merkezi referansı (enflasyon muhasebesi)<span class="en">Purchase cost center reference (inflation accounting)</span> |
| 334 | `COSACCREFINFL`<span class="ty">int?</span> | Satış maliyeti muhasebe hesabı referansı (enflasyon muhasebesi)<span class="en">Cost of sales GL account reference (inflation accounting)</span> |
| 335 | `DIIBLINECODE`<span class="ty">varchar(12)?</span> | DİİB satır kodu<span class="en">Inward processing license line code</span> |
| 336 | `RETSOURCELINK`<span class="ty">int?</span> |  |
| 337 | `IDISTAGNO`<span class="ty">varchar(251)?</span> |  |
| 338 | `SOURCEINVNO`<span class="ty">varchar(17)?</span> | Kaynak fatura numarası<span class="en">Source invoice number</span> |
| 339 | `SOURCEINVDATE`<span class="ty">datetime?</span> | Kaynak fatura tarihi<span class="en">Source invoice date</span> |
| 340 | `ORDTRANSREF2`<span class="ty">int?</span> |  |
| 341 | `ORDFICHEREF2`<span class="ty">int?</span> |  |
| 342 | `SELLDIIBLINECODE`<span class="ty">varchar(12)?</span> |  |

## Kod değerleri

### LINETYPE

*Satır türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#stline-linetype).*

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

### TRCODE

*Malzeme hareketi türü (satırın bağlı olduğu fişin türü). İrsaliyeli satırlarda STFICHE.TRCODE, irsaliyesiz fatura satırlarında INVOICE.TRCODE ile aynıdır. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#stline-trcode).*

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

### IOCODE

*Satır giriş/çıkış yönü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#stline-iocode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Stok etkisi yok (indirim<span class="en">masraf</span> |
| 1 | Giriş<span class="en">Inbound</span> |
| 2 | Ambar transferinde giriş<span class="en">Inbound leg of a warehouse transfer</span> |
| 3 | Ambar transferinde çıkış<span class="en">Outbound leg of a warehouse transfer</span> |
| 4 | Çıkış<span class="en">Outbound</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` | LINETYPE = 0, 1, 8 |
| `STOCKREF` | [SRVCARD](LG_XXX_SRVCARD.md) | `LOGICALREF` | LINETYPE = 4 |
| `PREVLINEREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PRODORDERREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |
| `SOURCEWSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `SOURCEPOLNREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `DESTWSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `DESTPOLNREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `STFICHEREF` | [STFICHE](LG_XXX_YY_STFICHE.md) | `LOGICALREF` |  |
| `INVOICEREF` | [INVOICE](LG_XXX_YY_INVOICE.md) | `LOGICALREF` |  |
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `ORDTRANSREF` | [ORFLINE](LG_XXX_YY_ORFLINE.md) | `LOGICALREF` |  |
| `ORDFICHEREF` | [ORFICHE](LG_XXX_YY_ORFICHE.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `VATACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `VATCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PRACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `PRCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PRVATACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `PRVATCENREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PROMREF` | [PRCARDS](LG_XXX_PRCARDS.md) | `LOGICALREF` |  |
| `PAYDEFREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `USREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |
| `FAREGREF` | [FAREGIST](LG_XXX_FAREGIST.md) | `LOGICALREF` |  |
| `FAREGREF` | [FAREGIST](LG_XXX_FAREGIST.md) | `LOGICALREF` | LINETYPE = 8 |
| `FADACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `FADCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `FARACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `FARCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `SALESMANREF` | L_SLSMAN | `LOGICALREF` |  |
| `FAPLACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `FAPLCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `DREF` | [DISTTEMP](LG_XXX_DISTTEMP.md) | `LOGICALREF` |  |
| `POLINEREF` | [POLINE](LG_XXX_POLINE.md) | `LOGICALREF` |  |
| `PLNSTTRANSREF` | [STLINE](LG_XXX_YY_STLINE.md) | `LOGICALREF` |  |
| `CONDITIONREF` | [ASCOND](LG_XXX_ASCOND.md) | `LOGICALREF` |  |
| `CONDITIONREF` | [ASCOND](LG_XXX_ASCOND.md) | `LOGICALREF` |  |
| `DISTORDERREF` | [DISTORD](LG_XXX_YY_DISTORD.md) | `LOGICALREF` | LINETYPE = 2, 3 |
| `DISTORDERREF` | [DISTORD](LG_XXX_YY_DISTORD.md) | `LOGICALREF` |  |
| `DISTORDLINEREF` | [DISTORDLINE](LG_XXX_YY_DISTORDLINE.md) | `LOGICALREF` | LINETYPE = 4, 11 |
| `DISTORDLINEREF` | [DISTORDLINE](LG_XXX_YY_DISTORDLINE.md) | `LOGICALREF` |  |
| `CAMPAIGNREFS1` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `CAMPAIGNREFS2` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `CAMPAIGNREFS3` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `CAMPAIGNREFS4` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `CAMPAIGNREFS5` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `POINTCAMPREF` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `PROMCLASITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `CMPGLINEREF` | [CMPGNLINE](LG_XXX_CMPGNLINE.md) | `LOGICALREF` |  |
| `COSTOFSALEACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `PURCHACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `COSTOFSALECNTREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PURCHCENTREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `ADDTAXACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_STLINE_I1 | evet | `LOGICALREF` |
| I021_06_STLINE_I10 |  | `UOMREF` |
| I021_06_STLINE_I11 |  | `LINETYPE`, `STFICHEREF`, `PREVLINEREF`, `PREVLINENO` |
| I021_06_STLINE_I17 |  | `ORGLOGICREF`, `SITEID` |
| I021_06_STLINE_I18 | evet | `FAREGREF`, `DATE_`, `LOGICALREF` |
| I021_06_STLINE_I19 |  | `DATE_`, `FTIME`, `TRCODE`, `IOCODE` |
| I021_06_STLINE_I2 |  | `STOCKREF`, `VARIANTREF`, `DATE_`, `FTIME`, `IOCODE`, `SOURCEINDEX`, `TRCODE`, `LINETYPE` |
| I021_06_STLINE_I21 |  | `PRCLISTREF` |
| I021_06_STLINE_I22 |  | `EXIMWHFCREF`, `DESTINDEX`, `EXIMPROCNR` |
| I021_06_STLINE_I23 |  | `EXIMFCTYPE`, `EXIMFILEREF`, `EXIMPROCNR` |
| I021_06_STLINE_I24 |  | `VARIANTREF`, `TRCODE` |
| I021_06_STLINE_I25 |  | `ORDFICHEREF` |
| I021_06_STLINE_I26 |  | `DETLINE`, `INVOICEREF` |
| I021_06_STLINE_I27 |  | `EXIMWHLNREF`, `DETLINE`, `INVOICEREF` |
| I021_06_STLINE_I28 |  | `STFICHEREF`, `LINETYPE`, `FAREGREF` |
| I021_06_STLINE_I29 |  | `GLOBALID` |
| I021_06_STLINE_I3 |  | `ORDTRANSREF` |
| I021_06_STLINE_I30 |  | `GUID` |
| I021_06_STLINE_I4 |  | `STFICHEREF`, `STFICHELNNO` |
| I021_06_STLINE_I5 |  | `INVOICEREF`, `INVOICELNNO` |
| I021_06_STLINE_I6 |  | `CLIENTREF`, `DATE_`, `FTIME` |
| I021_06_STLINE_I7 |  | `SOURCELINK` |
| I021_06_STLINE_I8 |  | `CLIENTREF`, `STOCKREF`, `VARIANTREF`, `DATE_`, `FTIME` |
| I021_06_STLINE_I9 |  | `SALESMANREF`, `STOCKREF`, `VARIANTREF`, `DATE_`, `FTIME` |
| I021_06_STLINE_I98 |  | `STOCKREF`, `SOURCEINDEX`, `CANCELLED`, `LINETYPE`, `TRCODE`, `DATE_` · INCLUDE `VARIANTREF`, `STFICHEREF`, `INVOICEREF` |
| I021_06_STLINE_I99 | evet | `DETLINE`, `CANCELLED`, `OFFTRANSREF`, `TRCODE`, `LOGICALREF` · INCLUDE `UINFO2`, `AMOUNT`, `UINFO1` |
