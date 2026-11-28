---
hide:
  - navigation
---

# PURCHOFFERLN

<p class="lede">Satınalma teklif satırları<span class="en">Purchase quotation lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PURCHOFFERLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>188</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STOCKREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 3 | `ORDFICHEREF`<span class="ty">int?</span> | Sipariş fişi referansı<span class="en">Order reference</span> |
| 4 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 5 | `LINETYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 6 | `PREVLINEREF`<span class="ty">int?</span> | Üst satır referansı<span class="en">Parent line reference</span> |
| 7 | `PREVLINENO`<span class="ty">smallint?</span> | Üst satır numarası<span class="en">Parent line number</span> |
| 8 | `DETLINE`<span class="ty">smallint?</span> | Detay satırı<span class="en">Detail line</span> |
| 9 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 10 | `TRCODE`<span class="ty">smallint?</span> |  |
| 11 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 12 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 13 | `GLOBTRANS`<span class="ty">smallint?</span> | Fiş geneline uygulanan (indirim, masraf, promosyon satırları)<span class="en">Applied to voucher total (discount, surcharge, promotion lines)</span> |
| 14 | `CALCTYPE`<span class="ty">smallint?</span> | Hesaplama türü (indirim, masraf, promosyon satırları için)<span class="en">Calculation type (for discount, surcharge and promotion lines)</span> |
| 15 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 16 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 17 | `VATACCREF`<span class="ty">int?</span> | KDV muhasebe hesabı referansı<span class="en">VAT GL account reference</span> |
| 18 | `VATCENTERREF`<span class="ty">int?</span> | KDV masraf merkezi referansı<span class="en">VAT cost center reference</span> |
| 19 | `PRACCREF`<span class="ty">int?</span> | Promosyon muhasebe hesabı referansı<span class="en">Promotion account reference</span> |
| 20 | `PRCENTERREF`<span class="ty">int?</span> | Promosyon masraf merkezi referansı<span class="en">Promotion cost center reference</span> |
| 21 | `PRVATACCREF`<span class="ty">int?</span> | Promosyon KDV muhasebe hesabı referansı<span class="en">Promotion VAT GL account reference</span> |
| 22 | `PRVATCENREF`<span class="ty">int?</span> | Promosyon KDV masraf merkezi referansı<span class="en">Promotion VAT cost center reference</span> |
| 23 | `PROMREF`<span class="ty">int?</span> | Promosyon kartı referansı<span class="en">Promotion card reference</span> |
| 24 | `SPECODE`<span class="ty">varchar(17)?</span> | Özel kod<span class="en">Special code</span> |
| 25 | `DELVRYCODE`<span class="ty">varchar(11)?</span> | Teslimat kodu<span class="en">Delivery code</span> |
| 26 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 27 | `PRICE`<span class="ty">float?</span> | Birim fiyat<span class="en">Unit price</span> |
| 28 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 29 | `SHIPPEDAMOUNT`<span class="ty">float?</span> | Sevk edilen miktar<span class="en">Shipped quantity</span> |
| 30 | `DISCPER`<span class="ty">float?</span> | İndirim yüzdesi<span class="en">Discount percentage</span> |
| 31 | `DISTCOST`<span class="ty">float?</span> | Satıra dağıtılan maliyet<span class="en">Cost distributed to line</span> |
| 32 | `DISTDISC`<span class="ty">float?</span> | Satıra dağıtılan indirim<span class="en">Discount distributed to line</span> |
| 33 | `DISTEXP`<span class="ty">float?</span> | Satıra dağıtılan masraf<span class="en">Expense distributed to line</span> |
| 34 | `DISTPROM`<span class="ty">float?</span> | Satıra dağıtılan promosyon<span class="en">Promotion distributed to line</span> |
| 35 | `VAT`<span class="ty">float?</span> | KDV oranı<span class="en">VAT rate</span> |
| 36 | `VATAMNT`<span class="ty">float?</span> | KDV tutarı<span class="en">VAT amount</span> |
| 37 | `VATMATRAH`<span class="ty">float?</span> | KDV matrahı<span class="en">VAT base amount</span> |
| 38 | `LINEEXP`<span class="ty">varchar(251)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 39 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 40 | `USREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 41 | `UINFO1`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 42 | `UINFO2`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 43 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 44 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 45 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 46 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 47 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 48 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 49 | `VATINC`<span class="ty">smallint?</span> | KDV dahil / hariç<span class="en">VAT included / excluded</span> |
| 50 | `CLOSED`<span class="ty">smallint?</span> | Satır kapandı<span class="en">Line closed</span> |
| 51 | `DORESERVE`<span class="ty">smallint?</span> | Malzeme rezerve edilecek<span class="en">Item to be reserved</span> |
| 52 | `INUSE`<span class="ty">smallint?</span> | Kullanımda<span class="en">In use</span> |
| 53 | `DUEDATE`<span class="ty">datetime?</span> | Teslim tarihi<span class="en">Delivery date</span> |
| 54 | `PRCURR`<span class="ty">smallint?</span> | Fiyatlandırma dövizi türü<span class="en">Pricing currency</span> |
| 55 | `PRPRICE`<span class="ty">float?</span> | Fiyat (fiyatlandırma dövizi)<span class="en">Price in pricing currency</span> |
| 56 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 57 | `BILLEDITEM`<span class="ty">int?</span> | Faturalanacak malzeme<span class="en">Item to be invoiced</span> |
| 58 | `PAYDEFREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 59 | `EXTENREF`<span class="ty">int?</span> |  |
| 60 | `CPSTFLAG`<span class="ty">smallint?</span> | Karma koli satırı<span class="en">Mixed case line</span> |
| 61 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 62 | `SOURCECOSTGRP`<span class="ty">smallint?</span> | Ambar maliyet grubu<span class="en">Warehouse cost group</span> |
| 63 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 64 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 65 | `LINENET`<span class="ty">float?</span> | Net satır toplamı<span class="en">Net line total</span> |
| 66 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 67 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 68 | `DREF`<span class="ty">int?</span> | Dağıtım şablonu referansı<span class="en">Distribution template reference</span> |
| 69 | `TRGFLAG`<span class="ty">smallint?</span> | Trigger işareti<span class="en">Trigger flag</span> |
| 70 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 71 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 72 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 73 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 74 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 75 | `NETDISCFLAG`<span class="ty">smallint?</span> | Net indirim satırı ve tutar işareti<span class="en">Net discount line and amount flag</span> |
| 76 | `NETDISCPERC`<span class="ty">float?</span> | Net indirim oranı (%)<span class="en">Net discount rate (%)</span> |
| 77 | `NETDISCAMNT`<span class="ty">float?</span> | Net indirim tutarı<span class="en">Net discount amount</span> |
| 78 | `CONDITIONREF`<span class="ty">int?</span> | Satınalma/satış koşulu referansı<span class="en">Purchase/sales condition reference</span> |
| 79 | `DISTRESERVED`<span class="ty">float?</span> | Dağıtım rezerve miktarı<span class="en">Reserved distribution quantity</span> |
| 80 | `ONVEHICLE`<span class="ty">float?</span> | Dağıtımda<span class="en">In distribution</span> |
| 81 | `CAMPAIGNREFS1`<span class="ty">int?</span> | Kampanya kartı referansı 1<span class="en">Campaign card reference 1</span> |
| 82 | `CAMPAIGNREFS2`<span class="ty">int?</span> | Kampanya kartı referansı 2<span class="en">Campaign card reference 2</span> |
| 83 | `CAMPAIGNREFS3`<span class="ty">int?</span> | Kampanya kartı referansı 3<span class="en">Campaign card reference 3</span> |
| 84 | `CAMPAIGNREFS4`<span class="ty">int?</span> | Kampanya kartı referansı 4<span class="en">Campaign card reference 4</span> |
| 85 | `CAMPAIGNREFS5`<span class="ty">int?</span> | Kampanya kartı referansı 5<span class="en">Campaign card reference 5</span> |
| 86 | `POINTCAMPREF`<span class="ty">int?</span> | Puan kampanyası referansı<span class="en">Point campaign reference</span> |
| 87 | `CAMPPOINT`<span class="ty">float?</span> | Kampanya puanı<span class="en">Campaign points</span> |
| 88 | `PROMCLASITEMREF`<span class="ty">int?</span> | Promosyon sınıfı referansı (kampanyadan)<span class="en">Promotion class reference (from campaign)</span> |
| 89 | `REASONFORNOTSHP`<span class="ty">smallint?</span> | Sevk edilememe nedeni<span class="en">Reason for non-shipment</span> |
| 90 | `CMPGLINEREF`<span class="ty">int?</span> | Kampanya satırı referansı<span class="en">Campaign line reference</span> |
| 91 | `PRRATE`<span class="ty">float?</span> | Fiyatlandırma dövizi kuru<span class="en">Pricing currency rate</span> |
| 92 | `GROSSUINFO1`<span class="ty">float?</span> | Brüt çevrim katsayısı 1<span class="en">Gross conversion factor 1</span> |
| 93 | `GROSSUINFO2`<span class="ty">float?</span> | Brüt çevrim katsayısı 2<span class="en">Gross conversion factor 2</span> |
| 94 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 95 | `DEMPEGGEDAMNT`<span class="ty">float?</span> | Talep karşılamada kullanılan miktar<span class="en">Quantity used in demand fulfillment</span> |
| 96 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 97 | `OFFERREF`<span class="ty">int?</span> | Teklif referansı<span class="en">Offer reference</span> |
| 98 | `ORDERPARAM`<span class="ty">smallint?</span> |  |
| 99 | `ITEMASGREF`<span class="ty">int?</span> |  |
| 100 | `EXIMAMOUNT`<span class="ty">float?</span> | İthalat/ihracat miktarı<span class="en">Import/export quantity</span> |
| 101 | `OFFTRANSREF`<span class="ty">int?</span> | Teklif satırı referansı<span class="en">Offer line reference</span> |
| 102 | `ORDEREDAMOUNT`<span class="ty">float?</span> | Sipariş miktarı<span class="en">Ordered quantity</span> |
| 103 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 104 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 105 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 106 | `WITHPAYTRANS`<span class="ty">smallint?</span> | Ödemeli / ödemesiz<span class="en">With payment / without payment</span> |
| 107 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 108 | `POINTCAMPREFS1`<span class="ty">int?</span> | Puan kampanyası referansı 1<span class="en">Point campaign reference 1</span> |
| 109 | `POINTCAMPREFS2`<span class="ty">int?</span> | Puan kampanyası referansı 2<span class="en">Point campaign reference 2</span> |
| 110 | `POINTCAMPREFS3`<span class="ty">int?</span> | Puan kampanyası referansı 3<span class="en">Point campaign reference 3</span> |
| 111 | `POINTCAMPREFS4`<span class="ty">int?</span> | Puan kampanyası referansı 4<span class="en">Point campaign reference 4</span> |
| 112 | `CAMPPOINTS1`<span class="ty">float?</span> | Kampanya puanı 1<span class="en">Campaign points 1</span> |
| 113 | `CAMPPOINTS2`<span class="ty">float?</span> | Kampanya puanı 2<span class="en">Campaign points 2</span> |
| 114 | `CAMPPOINTS3`<span class="ty">float?</span> | Kampanya puanı 3<span class="en">Campaign points 3</span> |
| 115 | `CAMPPOINTS4`<span class="ty">float?</span> | Kampanya puanı 4<span class="en">Campaign points 4</span> |
| 116 | `CMPGLINEREFS1`<span class="ty">int?</span> | Ek kampanya satırı referansı 1<span class="en">Additional campaign line reference 1</span> |
| 117 | `CMPGLINEREFS2`<span class="ty">int?</span> | Ek kampanya satırı referansı 2<span class="en">Additional campaign line reference 2</span> |
| 118 | `CMPGLINEREFS3`<span class="ty">int?</span> | Ek kampanya satırı referansı 3<span class="en">Additional campaign line reference 3</span> |
| 119 | `CMPGLINEREFS4`<span class="ty">int?</span> | Ek kampanya satırı referansı 4<span class="en">Additional campaign line reference 4</span> |
| 120 | `PRCLISTREF`<span class="ty">int?</span> | Fiyat kartı referansı<span class="en">Price card reference</span> |
| 121 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 122 | `FCTYP`<span class="ty">smallint?</span> |  |
| 123 | `PURCHOFFNR`<span class="ty">smallint?</span> |  |
| 124 | `DEMFICHEREF`<span class="ty">int?</span> | Talep fişi referansı<span class="en">Demand slip reference</span> |
| 125 | `DEMTRANSREF`<span class="ty">int?</span> | Talep satırı referansı<span class="en">Demand line reference</span> |
| 126 | `ALTPROMFLAG`<span class="ty">smallint?</span> |  |
| 127 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 128 | `REFLVATACCREF`<span class="ty">int?</span> |  |
| 129 | `REFLVATOTHACCREF`<span class="ty">int?</span> |  |
| 130 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 131 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 132 | `BOMREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of materials reference</span> |
| 133 | `BOMREVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |
| 134 | `ROUTINGREF`<span class="ty">int?</span> | Üretim rotası referansı<span class="en">Production routing reference</span> |
| 135 | `OPERATIONREF`<span class="ty">int?</span> | İşlem referansı<span class="en">Operation reference</span> |
| 136 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 137 | `ADDTAXRATE`<span class="ty">float?</span> | Ek vergi oranı<span class="en">Additional tax rate</span> |
| 138 | `ADDTAXCONVFACT`<span class="ty">float?</span> | Ek vergi çevrim katsayısı<span class="en">Additional tax conversion factor</span> |
| 139 | `ADDTAXAMOUNT`<span class="ty">float?</span> | Ek vergi tutarı<span class="en">Additional tax amount</span> |
| 140 | `ADDTAXACCREF`<span class="ty">int?</span> | Ek vergi muhasebe hesabı referansı<span class="en">Additional tax GL account reference</span> |
| 141 | `ADDTAXCENTERREF`<span class="ty">int?</span> | Ek vergi masraf merkezi referansı<span class="en">Additional tax cost center reference</span> |
| 142 | `ADDTAXAMNTISUPD`<span class="ty">smallint?</span> | Ek vergi tutarı elle değiştirildi<span class="en">Additional tax amount manually edited</span> |
| 143 | `ADDTAXDISCAMOUNT`<span class="ty">float?</span> | Ek vergi indirim tutarı<span class="en">Additional tax discount amount</span> |
| 144 | `EXADDTAXRATE`<span class="ty">float?</span> |  |
| 145 | `EXADDTAXCONVF`<span class="ty">float?</span> |  |
| 146 | `EXADDTAXAMNT`<span class="ty">float?</span> |  |
| 147 | `EUVATSTATUS`<span class="ty">int?</span> |  |
| 148 | `ADDTAXVATMATRAH`<span class="ty">float?</span> | Ek vergi KDV matrahı<span class="en">Additional tax VAT base</span> |
| 149 | `CAMPPAYDEFREF`<span class="ty">int?</span> |  |
| 150 | `RPRICE`<span class="ty">float?</span> |  |
| 151 | `ORGDUEDATE`<span class="ty">datetime?</span> |  |
| 152 | `ORGAMOUNT`<span class="ty">float?</span> |  |
| 153 | `ORGPRICE`<span class="ty">float?</span> |  |
| 154 | `SPECODE2`<span class="ty">varchar(41)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 155 | `RESERVEDATE`<span class="ty">datetime?</span> | Rezervasyon tarihi<span class="en">Reservation date</span> |
| 156 | `CANDEDUCT`<span class="ty">smallint?</span> | Tevkifat uygulanabilir<span class="en">Withholding applicable</span> |
| 157 | `UNDERDEDUCTLIMIT`<span class="ty">smallint?</span> | Tevkifat limitinin altında<span class="en">Below withholding limit</span> |
| 158 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 159 | `DEDUCTIONPART1`<span class="ty">smallint?</span> | Tevkifat oranı (pay)<span class="en">Withholding rate (numerator)</span> |
| 160 | `DEDUCTIONPART2`<span class="ty">smallint?</span> | Tevkifat oranı (payda)<span class="en">Withholding rate (denominator)</span> |
| 161 | `PARENTLNREF`<span class="ty">int?</span> | Üst satır referansı<span class="en">Parent line reference</span> |
| 162 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 163 | `DISTEXPVAT`<span class="ty">float?</span> |  |
| 164 | `SHIPPEDAMNTSUGG`<span class="ty">float?</span> |  |
| 165 | `RESERVEAMOUNT`<span class="ty">float?</span> | Rezerve miktarı<span class="en">Reserved quantity</span> |
| 166 | `DEDUCTCODE`<span class="ty">varchar(11)?</span> | Tevkifat kodu<span class="en">Withholding code</span> |
| 167 | `BOMTYPE`<span class="ty">smallint?</span> | Ürün reçetesi türü<span class="en">Bill of materials type</span> |
| 168 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |
| 169 | `FAREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 170 | `VATEXCEPTCODE`<span class="ty">varchar(11)?</span> | KDV istisna kodu<span class="en">VAT exemption code</span> |
| 171 | `VATEXCEPTREASON`<span class="ty">varchar(201)?</span> | KDV istisna sebebi<span class="en">VAT exemption reason</span> |
| 172 | `ATAXEXCEPTCODE`<span class="ty">varchar(11)?</span> | Ek vergi istisna kodu<span class="en">Additional tax exemption code</span> |
| 173 | `ATAXEXCEPTREASON`<span class="ty">varchar(201)?</span> | Ek vergi istisna nedeni<span class="en">Additional tax exemption reason</span> |
| 174 | `CPACODE`<span class="ty">varchar(25)?</span> | CPA kodu<span class="en">CPA code</span> |
| 175 | `GTIPCODE`<span class="ty">varchar(25)?</span> | GTİP kodu<span class="en">Customs tariff (GTIP) code</span> |
| 176 | `PUBLICCOUNTRYREF`<span class="ty">int?</span> |  |
| 177 | `DISTDISCVAT`<span class="ty">float?</span> |  |
| 178 | `DRAFTSTOCKNAME3`<span class="ty">varchar(201)?</span> | Taslak malzeme adı 3<span class="en">Draft item name 3</span> |
| 179 | `DRAFTSTOCKNAME2`<span class="ty">varchar(201)?</span> | Taslak malzeme adı 2<span class="en">Draft item name 2</span> |
| 180 | `PURCHOFFCAPTION`<span class="ty">varchar(51)?</span> |  |
| 181 | `PARENTSTOCKREF`<span class="ty">int?</span> |  |
| 182 | `DRAFTSTOCKNAME`<span class="ty">varchar(51)?</span> | Taslak malzeme adı<span class="en">Draft item name</span> |
| 183 | `ADDTAXREF`<span class="ty">int?</span> | Ek vergi referansı<span class="en">Additional tax reference</span> |
| 184 | `ITMDISC`<span class="ty">smallint?</span> |  |
| 185 | `ADDTAXINLINENET`<span class="ty">smallint?</span> | Ek vergi satır net tutarına dahil<span class="en">Additional tax included in line net amount</span> |
| 186 | `ADDTAXEFFECTKDV`<span class="ty">smallint?</span> | Ek vergi KDV matrahını etkiler<span class="en">Additional tax affects VAT base</span> |
| 187 | `FROMINTEGTYPE`<span class="ty">smallint?</span> |  |
| 188 | `FROMINTEGREF`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PURCHOFFERLN_I1 | evet | `LOGICALREF` |
| I021_PURCHOFFERLN_I2 |  | `ORDFICHEREF`, `PURCHOFFNR`, `LINENO_` |
| I021_PURCHOFFERLN_I3 |  | `ORDFICHEREF`, `PURCHOFFNR`, `PREVLINEREF`, `PREVLINENO` |
| I021_PURCHOFFERLN_I4 |  | `FCTYP`, `ORDFICHEREF`, `PURCHOFFNR`, `DEMTRANSREF` |
| I021_PURCHOFFERLN_I5 |  | `FCTYP`, `ORDFICHEREF`, `PURCHOFFNR`, `OFFTRANSREF` |
