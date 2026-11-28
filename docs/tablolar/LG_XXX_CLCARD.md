---
hide:
  - navigation
---

# CLCARD

<p class="lede">Cari hesap kartları<span class="en">Customer/vendor account cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_CLCARD</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>392</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 3 | [`CARDTYPE`](#cardtype)<span class="ty">smallint?</span> | Cari hesap kart türü<span class="en">Account receivable / payable card type</span> |
| 4 | `CODE`<span class="ty">varchar(17)?</span> | Cari hesap kodu<span class="en">Account receivable / payable code</span> |
| 5 | `DEFINITION_`<span class="ty">varchar(201)?</span> | Cari hesap unvanı<span class="en">Account title</span> |
| 6 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 7 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 8 | `ADDR1`<span class="ty">varchar(201)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 9 | `ADDR2`<span class="ty">varchar(201)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 10 | `CITY`<span class="ty">varchar(21)?</span> | Şehir açıklaması<span class="en">City description</span> |
| 11 | `COUNTRY`<span class="ty">varchar(41)?</span> | Ülke açıklaması<span class="en">Country description</span> |
| 12 | `POSTCODE`<span class="ty">varchar(11)?</span> | Posta kodu<span class="en">Zip code</span> |
| 13 | `TELNRS1`<span class="ty">varchar(51)?</span> | Telefon numarası 1<span class="en">Phone number 1</span> |
| 14 | `TELNRS2`<span class="ty">varchar(51)?</span> | Telefon numarası 2<span class="en">Phone number 2</span> |
| 15 | `FAXNR`<span class="ty">varchar(51)?</span> | Faks numarası<span class="en">Fax number</span> |
| 16 | `TAXNR`<span class="ty">varchar(16)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 17 | `TAXOFFICE`<span class="ty">varchar(31)?</span> | Vergi dairesi<span class="en">Tax office</span> |
| 18 | `INCHARGE`<span class="ty">varchar(41)?</span> | İlgili kişi<span class="en">Contact person</span> |
| 19 | `DISCRATE`<span class="ty">float?</span> | İndirim oranı<span class="en">Discount rate</span> |
| 20 | `EXTENREF`<span class="ty">int?</span> |  |
| 21 | `PAYMENTREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 22 | `EMAILADDR`<span class="ty">varchar(251)?</span> | E-Posta adresi<span class="en">E-Mail address</span> |
| 23 | `WEBADDR`<span class="ty">varchar(101)?</span> | WEB adresi<span class="en">WEB address</span> |
| 24 | `WARNMETHOD`<span class="ty">smallint?</span> | İhtar metodu<span class="en">Reminder method</span> |
| 25 | `WARNEMAILADDR`<span class="ty">varchar(251)?</span> | E-posta adresi (ihtar)<span class="en">E-mail address for reminders</span> |
| 26 | `WARNFAXNR`<span class="ty">varchar(16)?</span> | Faks numarası (ihtar)<span class="en">Fax number for reminders</span> |
| 27 | `CLANGUAGE`<span class="ty">smallint?</span> | Dil<span class="en">Language</span> |
| 28 | `VATNR`<span class="ty">varchar(33)?</span> | KDV numarası<span class="en">VAT number</span> |
| 29 | `BLOCKED`<span class="ty">smallint?</span> | Engellenmiş<span class="en">Blocked</span> |
| 30 | `BANKBRANCHS1`<span class="ty">varchar(17)?</span> | Banka şubesi numarası 1<span class="en">Bank branch number 1</span> |
| 31 | `BANKBRANCHS2`<span class="ty">varchar(17)?</span> | Banka şubesi numarası 2<span class="en">Bank branch number 2</span> |
| 32 | `BANKBRANCHS3`<span class="ty">varchar(17)?</span> | Banka şubesi numarası 3<span class="en">Bank branch number 3</span> |
| 33 | `BANKBRANCHS4`<span class="ty">varchar(17)?</span> | Banka şubesi numarası 4<span class="en">Bank branch number 4</span> |
| 34 | `BANKBRANCHS5`<span class="ty">varchar(17)?</span> | Banka şubesi numarası 5<span class="en">Bank branch number 5</span> |
| 35 | `BANKBRANCHS6`<span class="ty">varchar(17)?</span> | Banka şubesi numarası 6<span class="en">Bank branch number 6</span> |
| 36 | `BANKBRANCHS7`<span class="ty">varchar(17)?</span> | Banka şubesi numarası 7<span class="en">Bank branch number 7</span> |
| 37 | `BANKACCOUNTS1`<span class="ty">varchar(51)?</span> | Banka hesabı numarası 1<span class="en">Bank account number 1</span> |
| 38 | `BANKACCOUNTS2`<span class="ty">varchar(51)?</span> | Banka hesabı numarası 2<span class="en">Bank account number 2</span> |
| 39 | `BANKACCOUNTS3`<span class="ty">varchar(51)?</span> | Banka hesabı numarası 3<span class="en">Bank account number 3</span> |
| 40 | `BANKACCOUNTS4`<span class="ty">varchar(51)?</span> | Banka hesabı numarası 4<span class="en">Bank account number 4</span> |
| 41 | `BANKACCOUNTS5`<span class="ty">varchar(51)?</span> | Banka hesabı numarası 5<span class="en">Bank account number 5</span> |
| 42 | `BANKACCOUNTS6`<span class="ty">varchar(51)?</span> | Banka hesabı numarası 6<span class="en">Bank account number 6</span> |
| 43 | `BANKACCOUNTS7`<span class="ty">varchar(51)?</span> | Banka hesabı numarası 7<span class="en">Bank account number 7</span> |
| 44 | `DELIVERYMETHOD`<span class="ty">varchar(13)?</span> | Teslimat şekli<span class="en">Delivery type</span> |
| 45 | `DELIVERYFIRM`<span class="ty">varchar(13)?</span> | Taşıyıcı<span class="en">Shipment agent</span> |
| 46 | `CCURRENCY`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 47 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 48 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 49 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 50 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 51 | `EDINO`<span class="ty">varchar(25)?</span> | Veri aktarım no<span class="en">Data interchange ID</span> |
| 52 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 53 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 54 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 55 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 56 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 57 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 58 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 59 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 60 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 61 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 62 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 63 | `PAYMENTPROC`<span class="ty">smallint?</span> | Borç izleme yöntemi<span class="en">Debit tracking method</span> |
| 64 | `CRATEDIFFPROC`<span class="ty">smallint?</span> |  |
| 65 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 66 | `PPGROUPCODE`<span class="ty">varchar(17)?</span> | Ödeme planı grup kodu<span class="en">Payment plan group code</span> |
| 67 | `PPGROUPREF`<span class="ty">int?</span> | Ödeme planı grup referansı<span class="en">Payment plan group reference</span> |
| 68 | `TAXOFFCODE`<span class="ty">varchar(31)?</span> | Vergi dairesi kodu<span class="en">Tax office code</span> |
| 69 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 70 | `TOWN`<span class="ty">varchar(51)?</span> | İlçe açıklaması<span class="en">Town description</span> |
| 71 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 72 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt açıklaması<span class="en">District description</span> |
| 73 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 74 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 75 | `ORDSENDMETHOD`<span class="ty">smallint?</span> | Sipariş formu gönderim metodu<span class="en">Order form sending method</span> |
| 76 | `ORDSENDEMAILADDR`<span class="ty">varchar(251)?</span> | Sipariş formu gönderimi (e-mail adresi)<span class="en">Order form sending E-Mail address</span> |
| 77 | `ORDSENDFAXNR`<span class="ty">varchar(16)?</span> | Sipariş formu gönderimi (faks numarası)<span class="en">Order form sending fax number</span> |
| 78 | `DSPSENDMETHOD`<span class="ty">smallint?</span> | İrsaliye form gönderimi metodu<span class="en">Receipt/Dispatch form sending method</span> |
| 79 | `DSPSENDEMAILADDR`<span class="ty">varchar(251)?</span> | İrsaliye form gönderimi (e-mail adresi)<span class="en">Receipt/Dispatch form sending E-Mail address</span> |
| 80 | `DSPSENDFAXNR`<span class="ty">varchar(16)?</span> | İrsaliye formu gönderim faks numarası<span class="en">Fax number for sending dispatch note forms</span> |
| 81 | `INVSENDMETHOD`<span class="ty">smallint?</span> | Fatura gönderim metodu<span class="en">Invoice form sending method</span> |
| 82 | `INVSENDEMAILADDR`<span class="ty">varchar(251)?</span> | Fatura formu gönderimi (e-posta adresi)<span class="en">Invoice form sending e-mail address</span> |
| 83 | `INVSENDFAXNR`<span class="ty">varchar(16)?</span> | Fatura formu gönderimi (faks numarası)<span class="en">Invoice form sending fax number</span> |
| 84 | `SUBSCRIBERSTAT`<span class="ty">smallint?</span> | Abone durumu<span class="en">Subscriber status</span> |
| 85 | `SUBSCRIBEREXT`<span class="ty">varchar(17)?</span> | Abone ek bilgi<span class="en">Subscriber additional info</span> |
| 86 | `AUTOPAIDBANK`<span class="ty">varchar(25)?</span> | Otomatik ödeme banka kodu<span class="en">Autopayment bank code</span> |
| 87 | `PAYMENTTYPE`<span class="ty">smallint?</span> | Ödeme türü<span class="en">Payment type</span> |
| 88 | `LASTSENDREMLEV`<span class="ty">int?</span> | Son gönderilen ihtar seviyesi<span class="en">Last sent reminder level</span> |
| 89 | `EXTACCESSFLAGS`<span class="ty">int?</span> | Dış ortam erişim seçenekleri (e-iş, satış noktası)<span class="en">External access options (e-business, point of sale)</span> |
| 90 | `ORDSENDFORMAT`<span class="ty">smallint?</span> | Sipariş formu gönderim formatı<span class="en">Order form sending format</span> |
| 91 | `DSPSENDFORMAT`<span class="ty">smallint?</span> | İrsaliye formu gönderim formatı<span class="en">Dispatch form sending format</span> |
| 92 | `INVSENDFORMAT`<span class="ty">smallint?</span> | Fatura gönderim formatı<span class="en">Invoice form sending format</span> |
| 93 | `REMSENDFORMAT`<span class="ty">smallint?</span> | İhtar formu gönderim formatı<span class="en">Reminder form sending format</span> |
| 94 | `STORECREDITCARDNO`<span class="ty">varchar(17)?</span> | Mağaza kredi kartı numarası<span class="en">Store credit card number</span> |
| 95 | `CLORDFREQ`<span class="ty">smallint?</span> | Sipariş sıklığı (gün)<span class="en">Order frequency (day)</span> |
| 96 | `ORDDAY`<span class="ty">smallint?</span> | Sipariş günleri<span class="en">Days of orders</span> |
| 97 | `LOGOID`<span class="ty">varchar(25)?</span> | Logo ID |
| 98 | `LIDCONFIRMED`<span class="ty">smallint?</span> | Logo ID onaylı<span class="en">Logo ID confirmed</span> |
| 99 | `EXPREGNO`<span class="ty">varchar(25)?</span> | İhracatçı birliği kayıt numarası<span class="en">Exporters' association registration number</span> |
| 100 | `EXPDOCNO`<span class="ty">varchar(33)?</span> | İhracat belge numarası<span class="en">Export document number</span> |
| 101 | `EXPBUSTYPREF`<span class="ty">int?</span> | İhracat liman izni<span class="en">Permition port reference</span> |
| 102 | `INVPRINTCNT`<span class="ty">smallint?</span> | Fatura basım sayısı<span class="en">Invoice printing count</span> |
| 103 | `PIECEORDINFLICT`<span class="ty">smallint?</span> | Parçalı sipariş teslimatı<span class="en">Partial order delivery</span> |
| 104 | `COLLECTINVOICING`<span class="ty">smallint?</span> | Toplu faturalama<span class="en">Batch billing</span> |
| 105 | `EBUSDATASENDTYPE`<span class="ty">smallint?</span> | E-iş veri gönderim türü<span class="en">E-business data sending type</span> |
| 106 | `INISTATUSFLAGS`<span class="ty">int?</span> | Banka fişi ve satış faturaları için öndeğer<span class="en">Default for bank slip and sales invoices</span> |
| 107 | `SLSORDERSTATUS`<span class="ty">smallint?</span> | LDX ile gelen satış siparişlerinin aktarılacağı statü<span class="en">Status assigned to sales orders imported via LDX</span> |
| 108 | `SLSORDERPRICE`<span class="ty">smallint?</span> |  |
| 109 | `LTRSENDMETHOD`<span class="ty">smallint?</span> | Mektup gönderim metodu<span class="en">Letter sending method</span> |
| 110 | `LTRSENDEMAILADDR`<span class="ty">varchar(251)?</span> | Mektup gönderimi (e-posta adresi)<span class="en">Letter sending e-mail address</span> |
| 111 | `LTRSENDFAXNR`<span class="ty">varchar(16)?</span> | Mektup gönderimi (faks numarası)<span class="en">Letter sending fax number</span> |
| 112 | `LTRSENDFORMAT`<span class="ty">smallint?</span> | Mektup gönderim formatı<span class="en">Letter sending format</span> |
| 113 | `IMAGEINC`<span class="ty">smallint?</span> | Resim eklenmiş<span class="en">Has picture</span> |
| 114 | `CELLPHONE`<span class="ty">varchar(18)?</span> | Cep telefonu<span class="en">Mobile phone</span> |
| 115 | `SAMEITEMCODEUSE`<span class="ty">smallint?</span> | Aynı malzeme kodları kullanılacak<span class="en">Use same material codes</span> |
| 116 | `STATECODE`<span class="ty">varchar(13)?</span> | Eyalet kodu<span class="en">State code</span> |
| 117 | `STATENAME`<span class="ty">varchar(41)?</span> | Eyalet adı<span class="en">State name</span> |
| 118 | `WFLOWCRDREF`<span class="ty">int?</span> | İş akış kartı referansı<span class="en">Workflow card reference</span> |
| 119 | `PARENTCLREF`<span class="ty">int?</span> | Ana cari hesap referansı<span class="en">Parent account reference</span> |
| 120 | `LOWLEVELCODES1`<span class="ty">int?</span> |  |
| 121 | `LOWLEVELCODES2`<span class="ty">int?</span> |  |
| 122 | `LOWLEVELCODES3`<span class="ty">int?</span> |  |
| 123 | `LOWLEVELCODES4`<span class="ty">int?</span> |  |
| 124 | `LOWLEVELCODES5`<span class="ty">int?</span> |  |
| 125 | `LOWLEVELCODES6`<span class="ty">int?</span> |  |
| 126 | `LOWLEVELCODES7`<span class="ty">int?</span> |  |
| 127 | `LOWLEVELCODES8`<span class="ty">int?</span> |  |
| 128 | `LOWLEVELCODES9`<span class="ty">int?</span> |  |
| 129 | `LOWLEVELCODES10`<span class="ty">int?</span> |  |
| 130 | `TELCODES1`<span class="ty">varchar(9)?</span> | Telefon alan kodu 1<span class="en">Phone area code 1</span> |
| 131 | `TELCODES2`<span class="ty">varchar(9)?</span> | Telefon alan kodu 2<span class="en">Phone area code 2</span> |
| 132 | `FAXCODE`<span class="ty">varchar(9)?</span> | Faks alan kodu<span class="en">Fax area code</span> |
| 133 | `PURCHBRWS`<span class="ty">smallint?</span> | Satınalmada kullanılır<span class="en">Used in purchasing</span> |
| 134 | `SALESBRWS`<span class="ty">smallint?</span> | Satış ve dağıtımda kullanılır<span class="en">Used in sales and distribution</span> |
| 135 | `IMPBRWS`<span class="ty">smallint?</span> | İthalatta kullanılır<span class="en">Used in import</span> |
| 136 | `EXPBRWS`<span class="ty">smallint?</span> | İhracatta kullanılır<span class="en">Used in export</span> |
| 137 | `FINBRWS`<span class="ty">smallint?</span> | Finansta kullanılır<span class="en">Used in finance</span> |
| 138 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 139 | `ADDTOREFLIST`<span class="ty">smallint?</span> |  |
| 140 | `TEXTREFTR`<span class="ty">smallint?</span> |  |
| 141 | `TEXTREFEN`<span class="ty">smallint?</span> |  |
| 142 | `ARPQUOTEINC`<span class="ty">smallint?</span> |  |
| 143 | `CLCRM`<span class="ty">smallint?</span> |  |
| 144 | `GRPFIRMNR`<span class="ty">smallint?</span> | Grup şirketi firma numarası<span class="en">Group company firm number</span> |
| 145 | `CONSCODEREF`<span class="ty">int?</span> |  |
| 146 | `SPECODE2`<span class="ty">varchar(100)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 147 | `SPECODE3`<span class="ty">varchar(100)?</span> | Özel kod 3<span class="en">Special code 3</span> |
| 148 | `SPECODE4`<span class="ty">varchar(11)?</span> | Özel kod 4<span class="en">Special code 4</span> |
| 149 | `SPECODE5`<span class="ty">varchar(11)?</span> | Özel kod 5<span class="en">Special code 5</span> |
| 150 | `OFFSENDMETHOD`<span class="ty">smallint?</span> | Teklif formu gönderim yöntemi<span class="en">Offer form sending method</span> |
| 151 | `OFFSENDEMAILADDR`<span class="ty">varchar(251)?</span> | Teklif formu gönderimi e-posta adresi<span class="en">Offer form sending e-mail address</span> |
| 152 | `OFFSENDFAXNR`<span class="ty">varchar(16)?</span> | Teklif formu gönderimi faks numarası<span class="en">Offer form sending fax number</span> |
| 153 | `OFFSENDFORMAT`<span class="ty">smallint?</span> | Teklif formu gönderim formatı<span class="en">Offer form sending format</span> |
| 154 | `EBANKNO`<span class="ty">smallint?</span> |  |
| 155 | `LOANGRPCTRL`<span class="ty">smallint?</span> |  |
| 156 | `BANKNAMES1`<span class="ty">varchar(51)?</span> | Banka adı 1<span class="en">Bank name 1</span> |
| 157 | `BANKNAMES2`<span class="ty">varchar(51)?</span> | Banka adı 2<span class="en">Bank name 2</span> |
| 158 | `BANKNAMES3`<span class="ty">varchar(51)?</span> | Banka adı 3<span class="en">Bank name 3</span> |
| 159 | `BANKNAMES4`<span class="ty">varchar(51)?</span> | Banka adı 4<span class="en">Bank name 4</span> |
| 160 | `BANKNAMES5`<span class="ty">varchar(51)?</span> | Banka adı 5<span class="en">Bank name 5</span> |
| 161 | `BANKNAMES6`<span class="ty">varchar(51)?</span> | Banka adı 6<span class="en">Bank name 6</span> |
| 162 | `BANKNAMES7`<span class="ty">varchar(51)?</span> | Banka adı 7<span class="en">Bank name 7</span> |
| 163 | `LDXFIRMNR`<span class="ty">smallint?</span> |  |
| 164 | `MAPID`<span class="ty">varchar(33)?</span> |  |
| 165 | `LONGITUDE`<span class="ty">varchar(41)?</span> | Boylam<span class="en">Longitude</span> |
| 166 | `LATITUTE`<span class="ty">varchar(41)?</span> | Enlem<span class="en">Latitude</span> |
| 167 | `CITYID`<span class="ty">varchar(9)?</span> |  |
| 168 | `TOWNID`<span class="ty">varchar(18)?</span> |  |
| 169 | `BANKIBANS1`<span class="ty">varchar(51)?</span> | Banka hesabı IBAN numarası 1<span class="en">Bank account IBAN 1</span> |
| 170 | `BANKIBANS2`<span class="ty">varchar(51)?</span> | Banka hesabı IBAN numarası 2<span class="en">Bank account IBAN 2</span> |
| 171 | `BANKIBANS3`<span class="ty">varchar(51)?</span> | Banka hesabı IBAN numarası 3<span class="en">Bank account IBAN 3</span> |
| 172 | `BANKIBANS4`<span class="ty">varchar(51)?</span> | Banka hesabı IBAN numarası 4<span class="en">Bank account IBAN 4</span> |
| 173 | `BANKIBANS5`<span class="ty">varchar(51)?</span> | Banka hesabı IBAN numarası 5<span class="en">Bank account IBAN 5</span> |
| 174 | `BANKIBANS6`<span class="ty">varchar(51)?</span> | Banka hesabı IBAN numarası 6<span class="en">Bank account IBAN 6</span> |
| 175 | `BANKIBANS7`<span class="ty">varchar(51)?</span> | Banka hesabı IBAN numarası 7<span class="en">Bank account IBAN 7</span> |
| 176 | `TCKNO`<span class="ty">varchar(16)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |
| 177 | `ISPERSCOMP`<span class="ty">smallint?</span> | Şahıs şirketi<span class="en">Sole proprietorship</span> |
| 178 | `EXTSENDMETHOD`<span class="ty">smallint?</span> | Ekstre form gönderimi metodu<span class="en">Account statement form sending method</span> |
| 179 | `EXTSENDEMAILADDR`<span class="ty">varchar(251)?</span> | Ekstre form gönderimi (e-posta adresi)<span class="en">Account statement form sending e-mail address</span> |
| 180 | `EXTSENDFAXNR`<span class="ty">varchar(16)?</span> | Ekstre form gönderimi (faks numarası)<span class="en">Account statement form sending fax number</span> |
| 181 | `EXTSENDFORMAT`<span class="ty">smallint?</span> | Ekstre formu gönderim formatı<span class="en">Account statement form sending format</span> |
| 182 | `BANKBICS1`<span class="ty">varchar(25)?</span> | Banka BIC kodu 1<span class="en">Bank BIC code 1</span> |
| 183 | `BANKBICS2`<span class="ty">varchar(25)?</span> | Banka BIC kodu 2<span class="en">Bank BIC code 2</span> |
| 184 | `BANKBICS3`<span class="ty">varchar(25)?</span> | Banka BIC kodu 3<span class="en">Bank BIC code 3</span> |
| 185 | `BANKBICS4`<span class="ty">varchar(25)?</span> | Banka BIC kodu 4<span class="en">Bank BIC code 4</span> |
| 186 | `BANKBICS5`<span class="ty">varchar(25)?</span> | Banka BIC kodu 5<span class="en">Bank BIC code 5</span> |
| 187 | `BANKBICS6`<span class="ty">varchar(25)?</span> | Banka BIC kodu 6<span class="en">Bank BIC code 6</span> |
| 188 | `BANKBICS7`<span class="ty">varchar(25)?</span> | Banka BIC kodu 7<span class="en">Bank BIC code 7</span> |
| 189 | `CASHREF`<span class="ty">int?</span> |  |
| 190 | `USEDINPERIODS`<span class="ty">smallint?</span> |  |
| 191 | `INCHARGE2`<span class="ty">varchar(41)?</span> | İlgili kişi 2<span class="en">Contact person 2</span> |
| 192 | `INCHARGE3`<span class="ty">varchar(41)?</span> | İlgili kişi 3<span class="en">Contact person 3</span> |
| 193 | `EMAILADDR2`<span class="ty">varchar(251)?</span> | E-posta adresi 2<span class="en">E-mail address 2</span> |
| 194 | `EMAILADDR3`<span class="ty">varchar(251)?</span> | E-posta adresi 3<span class="en">E-mail address 3</span> |
| 195 | `RSKLIMCR`<span class="ty">smallint?</span> |  |
| 196 | `RSKDUEDATECR`<span class="ty">smallint?</span> |  |
| 197 | `RSKAGINGCR`<span class="ty">smallint?</span> |  |
| 198 | `RSKAGINGDAY`<span class="ty">smallint?</span> |  |
| 199 | `ACCEPTEINV`<span class="ty">smallint?</span> | E-Fatura kullanıcısı<span class="en">E-Invoice user</span> |
| 200 | `EINVOICEID`<span class="ty">varchar(41)?</span> |  |
| 201 | `PROFILEID`<span class="ty">smallint?</span> | E-Fatura profili<span class="en">E-Invoice profile</span> |
| 202 | `BANKBCURRENCY1`<span class="ty">varchar(4)?</span> | Banka hesabı döviz türü 1<span class="en">Bank account currency 1</span> |
| 203 | `BANKBCURRENCY2`<span class="ty">varchar(4)?</span> | Banka hesabı döviz türü 2<span class="en">Bank account currency 2</span> |
| 204 | `BANKBCURRENCY3`<span class="ty">varchar(4)?</span> | Banka hesabı döviz türü 3<span class="en">Bank account currency 3</span> |
| 205 | `BANKBCURRENCY4`<span class="ty">varchar(4)?</span> | Banka hesabı döviz türü 4<span class="en">Bank account currency 4</span> |
| 206 | `BANKBCURRENCY5`<span class="ty">varchar(4)?</span> | Banka hesabı döviz türü 5<span class="en">Bank account currency 5</span> |
| 207 | `BANKBCURRENCY6`<span class="ty">varchar(4)?</span> | Banka hesabı döviz türü 6<span class="en">Bank account currency 6</span> |
| 208 | `BANKBCURRENCY7`<span class="ty">varchar(4)?</span> | Banka hesabı döviz türü 7<span class="en">Bank account currency 7</span> |
| 209 | `PURCORDERSTATUS`<span class="ty">smallint?</span> |  |
| 210 | `PURCORDERPRICE`<span class="ty">smallint?</span> |  |
| 211 | `ISFOREIGN`<span class="ty">smallint?</span> |  |
| 212 | `SHIPBEGTIME1`<span class="ty">int?</span> | Sevkiyat başlangıç saati 1<span class="en">Shipment start time 1</span> |
| 213 | `SHIPBEGTIME2`<span class="ty">int?</span> | Sevkiyat başlangıç saati 2<span class="en">Shipment start time 2</span> |
| 214 | `SHIPBEGTIME3`<span class="ty">int?</span> | Sevkiyat başlangıç saati 3<span class="en">Shipment start time 3</span> |
| 215 | `SHIPENDTIME1`<span class="ty">int?</span> | Sevkiyat bitiş saati 1<span class="en">Shipment end time 1</span> |
| 216 | `SHIPENDTIME2`<span class="ty">int?</span> | Sevkiyat bitiş saati 2<span class="en">Shipment end time 2</span> |
| 217 | `SHIPENDTIME3`<span class="ty">int?</span> | Sevkiyat bitiş saati 3<span class="en">Shipment end time 3</span> |
| 218 | `DBSLIMIT1`<span class="ty">float?</span> | DBS limiti 1<span class="en">DBS (direct debit) limit 1</span> |
| 219 | `DBSLIMIT2`<span class="ty">float?</span> | DBS limiti 2<span class="en">DBS (direct debit) limit 2</span> |
| 220 | `DBSLIMIT3`<span class="ty">float?</span> | DBS limiti 3<span class="en">DBS (direct debit) limit 3</span> |
| 221 | `DBSLIMIT4`<span class="ty">float?</span> | DBS limiti 4<span class="en">DBS (direct debit) limit 4</span> |
| 222 | `DBSLIMIT5`<span class="ty">float?</span> | DBS limiti 5<span class="en">DBS (direct debit) limit 5</span> |
| 223 | `DBSLIMIT6`<span class="ty">float?</span> | DBS limiti 6<span class="en">DBS (direct debit) limit 6</span> |
| 224 | `DBSLIMIT7`<span class="ty">float?</span> | DBS limiti 7<span class="en">DBS (direct debit) limit 7</span> |
| 225 | `DBSTOTAL1`<span class="ty">float?</span> | DBS toplamı 1<span class="en">DBS (direct debit) total 1</span> |
| 226 | `DBSTOTAL2`<span class="ty">float?</span> | DBS toplamı 2<span class="en">DBS (direct debit) total 2</span> |
| 227 | `DBSTOTAL3`<span class="ty">float?</span> | DBS toplamı 3<span class="en">DBS (direct debit) total 3</span> |
| 228 | `DBSTOTAL4`<span class="ty">float?</span> | DBS toplamı 4<span class="en">DBS (direct debit) total 4</span> |
| 229 | `DBSTOTAL5`<span class="ty">float?</span> | DBS toplamı 5<span class="en">DBS (direct debit) total 5</span> |
| 230 | `DBSTOTAL6`<span class="ty">float?</span> | DBS toplamı 6<span class="en">DBS (direct debit) total 6</span> |
| 231 | `DBSTOTAL7`<span class="ty">float?</span> | DBS toplamı 7<span class="en">DBS (direct debit) total 7</span> |
| 232 | `DBSBANKNO1`<span class="ty">smallint?</span> | DBS banka numarası 1<span class="en">DBS (direct debit) bank number 1</span> |
| 233 | `DBSBANKNO2`<span class="ty">smallint?</span> | DBS banka numarası 2<span class="en">DBS (direct debit) bank number 2</span> |
| 234 | `DBSBANKNO3`<span class="ty">smallint?</span> | DBS banka numarası 3<span class="en">DBS (direct debit) bank number 3</span> |
| 235 | `DBSBANKNO4`<span class="ty">smallint?</span> | DBS banka numarası 4<span class="en">DBS (direct debit) bank number 4</span> |
| 236 | `DBSBANKNO5`<span class="ty">smallint?</span> | DBS banka numarası 5<span class="en">DBS (direct debit) bank number 5</span> |
| 237 | `DBSBANKNO6`<span class="ty">smallint?</span> | DBS banka numarası 6<span class="en">DBS (direct debit) bank number 6</span> |
| 238 | `DBSBANKNO7`<span class="ty">smallint?</span> | DBS banka numarası 7<span class="en">DBS (direct debit) bank number 7</span> |
| 239 | `DBSRISKCNTRL1`<span class="ty">smallint?</span> | DBS risk kontrolü 1<span class="en">DBS (direct debit) risk control 1</span> |
| 240 | `DBSRISKCNTRL2`<span class="ty">smallint?</span> | DBS risk kontrolü 2<span class="en">DBS (direct debit) risk control 2</span> |
| 241 | `DBSRISKCNTRL3`<span class="ty">smallint?</span> | DBS risk kontrolü 3<span class="en">DBS (direct debit) risk control 3</span> |
| 242 | `DBSRISKCNTRL4`<span class="ty">smallint?</span> | DBS risk kontrolü 4<span class="en">DBS (direct debit) risk control 4</span> |
| 243 | `DBSRISKCNTRL5`<span class="ty">smallint?</span> | DBS risk kontrolü 5<span class="en">DBS (direct debit) risk control 5</span> |
| 244 | `DBSRISKCNTRL6`<span class="ty">smallint?</span> | DBS risk kontrolü 6<span class="en">DBS (direct debit) risk control 6</span> |
| 245 | `DBSRISKCNTRL7`<span class="ty">smallint?</span> | DBS risk kontrolü 7<span class="en">DBS (direct debit) risk control 7</span> |
| 246 | `DBSBANKCURRENCY1`<span class="ty">smallint?</span> | DBS döviz türü 1<span class="en">DBS (direct debit) currency type 1</span> |
| 247 | `DBSBANKCURRENCY2`<span class="ty">smallint?</span> | DBS döviz türü 2<span class="en">DBS (direct debit) currency type 2</span> |
| 248 | `DBSBANKCURRENCY3`<span class="ty">smallint?</span> | DBS döviz türü 3<span class="en">DBS (direct debit) currency type 3</span> |
| 249 | `DBSBANKCURRENCY4`<span class="ty">smallint?</span> | DBS döviz türü 4<span class="en">DBS (direct debit) currency type 4</span> |
| 250 | `DBSBANKCURRENCY5`<span class="ty">smallint?</span> | DBS döviz türü 5<span class="en">DBS (direct debit) currency type 5</span> |
| 251 | `DBSBANKCURRENCY6`<span class="ty">smallint?</span> | DBS döviz türü 6<span class="en">DBS (direct debit) currency type 6</span> |
| 252 | `DBSBANKCURRENCY7`<span class="ty">smallint?</span> | DBS döviz türü 7<span class="en">DBS (direct debit) currency type 7</span> |
| 253 | `BANKCORRPACC1`<span class="ty">varchar(51)?</span> | Banka muhabir hesabı 1<span class="en">Bank correspondent account 1</span> |
| 254 | `BANKCORRPACC2`<span class="ty">varchar(51)?</span> | Banka muhabir hesabı 2<span class="en">Bank correspondent account 2</span> |
| 255 | `BANKCORRPACC3`<span class="ty">varchar(51)?</span> | Banka muhabir hesabı 3<span class="en">Bank correspondent account 3</span> |
| 256 | `BANKCORRPACC4`<span class="ty">varchar(51)?</span> | Banka muhabir hesabı 4<span class="en">Bank correspondent account 4</span> |
| 257 | `BANKCORRPACC5`<span class="ty">varchar(51)?</span> | Banka muhabir hesabı 5<span class="en">Bank correspondent account 5</span> |
| 258 | `BANKCORRPACC6`<span class="ty">varchar(51)?</span> | Banka muhabir hesabı 6<span class="en">Bank correspondent account 6</span> |
| 259 | `BANKCORRPACC7`<span class="ty">varchar(51)?</span> | Banka muhabir hesabı 7<span class="en">Bank correspondent account 7</span> |
| 260 | `BANKVOEN1`<span class="ty">varchar(51)?</span> | Banka VÖEN numarası 1<span class="en">Bank VOEN (tax ID) 1</span> |
| 261 | `BANKVOEN2`<span class="ty">varchar(51)?</span> | Banka VÖEN numarası 2<span class="en">Bank VOEN (tax ID) 2</span> |
| 262 | `BANKVOEN3`<span class="ty">varchar(51)?</span> | Banka VÖEN numarası 3<span class="en">Bank VOEN (tax ID) 3</span> |
| 263 | `BANKVOEN4`<span class="ty">varchar(51)?</span> | Banka VÖEN numarası 4<span class="en">Bank VOEN (tax ID) 4</span> |
| 264 | `BANKVOEN5`<span class="ty">varchar(51)?</span> | Banka VÖEN numarası 5<span class="en">Bank VOEN (tax ID) 5</span> |
| 265 | `BANKVOEN6`<span class="ty">varchar(51)?</span> | Banka VÖEN numarası 6<span class="en">Bank VOEN (tax ID) 6</span> |
| 266 | `BANKVOEN7`<span class="ty">varchar(51)?</span> | Banka VÖEN numarası 7<span class="en">Bank VOEN (tax ID) 7</span> |
| 267 | `EINVOICETYPE`<span class="ty">smallint?</span> |  |
| 268 | `DEFINITION2`<span class="ty">varchar(201)?</span> | Cari hesap unvanı 2<span class="en">Account title 2</span> |
| 269 | `TELEXTNUMS1`<span class="ty">varchar(9)?</span> | Telefon dahili numarası 1<span class="en">Phone extension 1</span> |
| 270 | `TELEXTNUMS2`<span class="ty">varchar(9)?</span> | Telefon dahili numarası 2<span class="en">Phone extension 2</span> |
| 271 | `FAXEXTNUM`<span class="ty">varchar(9)?</span> | Faks dahili numarası<span class="en">Fax extension number</span> |
| 272 | `FACEBOOKURL`<span class="ty">varchar(121)?</span> | Facebook adresi<span class="en">Facebook URL</span> |
| 273 | `TWITTERURL`<span class="ty">varchar(121)?</span> | Twitter adresi<span class="en">Twitter URL</span> |
| 274 | `APPLEID`<span class="ty">varchar(121)?</span> | Apple kimliği<span class="en">Apple ID</span> |
| 275 | `SKYPEID`<span class="ty">varchar(121)?</span> | Skype kimliği<span class="en">Skype ID</span> |
| 276 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 277 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 278 | `DUEDATECOUNT`<span class="ty">smallint?</span> |  |
| 279 | `DUEDATELIMIT`<span class="ty">float?</span> |  |
| 280 | `DUEDATETRACK`<span class="ty">smallint?</span> |  |
| 281 | `DUEDATECONTROL1`<span class="ty">smallint?</span> |  |
| 282 | `DUEDATECONTROL2`<span class="ty">smallint?</span> |  |
| 283 | `DUEDATECONTROL3`<span class="ty">smallint?</span> |  |
| 284 | `DUEDATECONTROL4`<span class="ty">smallint?</span> |  |
| 285 | `DUEDATECONTROL5`<span class="ty">smallint?</span> |  |
| 286 | `DUEDATECONTROL6`<span class="ty">smallint?</span> |  |
| 287 | `DUEDATECONTROL7`<span class="ty">smallint?</span> |  |
| 288 | `DUEDATECONTROL8`<span class="ty">smallint?</span> |  |
| 289 | `DUEDATECONTROL9`<span class="ty">smallint?</span> |  |
| 290 | `DUEDATECONTROL10`<span class="ty">smallint?</span> |  |
| 291 | `DUEDATECONTROL11`<span class="ty">smallint?</span> |  |
| 292 | `DUEDATECONTROL12`<span class="ty">smallint?</span> |  |
| 293 | `DUEDATECONTROL13`<span class="ty">smallint?</span> |  |
| 294 | `DUEDATECONTROL14`<span class="ty">smallint?</span> |  |
| 295 | `DUEDATECONTROL15`<span class="ty">smallint?</span> |  |
| 296 | `ADRESSNO`<span class="ty">varchar(11)?</span> |  |
| 297 | `POSTLABELCODE`<span class="ty">varchar(101)?</span> | E-Fatura posta kutusu etiketi<span class="en">E-Invoice mailbox (post box) label</span> |
| 298 | `SENDERLABELCODE`<span class="ty">varchar(101)?</span> | E-Fatura gönderici birim etiketi<span class="en">E-Invoice sender unit label</span> |
| 299 | `CLOSEDATECOUNT`<span class="ty">smallint?</span> |  |
| 300 | `CLOSEDATETRACK`<span class="ty">smallint?</span> |  |
| 301 | `DEGACTIVE`<span class="ty">smallint?</span> |  |
| 302 | `DEGCURR`<span class="ty">smallint?</span> |  |
| 303 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 304 | `SURNAME`<span class="ty">varchar(51)?</span> | Soyadı<span class="en">Surname</span> |
| 305 | `LABELINFO`<span class="ty">smallint?</span> |  |
| 306 | `DEFBNACCREF`<span class="ty">int?</span> | Varsayılan banka hesabı referansı<span class="en">Default bank account reference</span> |
| 307 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 308 | `DISCTYPE`<span class="ty">smallint?</span> |  |
| 309 | `SENDMOD`<span class="ty">smallint?</span> | Gönderim şekli<span class="en">Sending method</span> |
| 310 | `ISPERCURR`<span class="ty">smallint?</span> |  |
| 311 | `CURRATETYPE`<span class="ty">smallint?</span> | Kur türü<span class="en">Exchange rate type</span> |
| 312 | `INSTEADOFDESP`<span class="ty">smallint?</span> | İrsaliye yerine geçer<span class="en">Replaces dispatch note</span> |
| 313 | `EINVOICETYP`<span class="ty">smallint?</span> |  |
| 314 | `FBSSENDMETHOD`<span class="ty">smallint?</span> | BS formu gönderimi metodu<span class="en">BS form sending method</span> |
| 315 | `FBSSENDEMAILADDR`<span class="ty">varchar(251)?</span> | BS formu gönderimi (e-posta adresi)<span class="en">BS form sending e-mail address</span> |
| 316 | `FBSSENDFORMAT`<span class="ty">smallint?</span> | BS formu gönderim formatı<span class="en">BS form sending format</span> |
| 317 | `FBSSENDFAXNR`<span class="ty">varchar(16)?</span> | BS formu gönderimi (faks numarası)<span class="en">BS form sending fax number</span> |
| 318 | `FBASENDMETHOD`<span class="ty">smallint?</span> | BA formu gönderimi metodu<span class="en">BA form sending method</span> |
| 319 | `FBASENDEMAILADDR`<span class="ty">varchar(251)?</span> | BA formu gönderimi (e-posta adresi)<span class="en">BA form sending e-mail address</span> |
| 320 | `FBASENDFORMAT`<span class="ty">smallint?</span> | BA formu gönderim formatı<span class="en">BA form sending format</span> |
| 321 | `FBASENDFAXNR`<span class="ty">varchar(16)?</span> | BA formu gönderimi (faks numarası)<span class="en">BA form sending fax number</span> |
| 322 | `SECTORMAINREF`<span class="ty">int?</span> | Ana sektör referansı<span class="en">Main sector reference</span> |
| 323 | `SECTORSUBREF`<span class="ty">int?</span> | Alt sektör referansı<span class="en">Sub-sector reference</span> |
| 324 | `PERSONELCOSTS`<span class="ty">smallint?</span> |  |
| 325 | `EARCEMAILADDR1`<span class="ty">varchar(251)?</span> | E-Arşiv e-posta adresi 1<span class="en">E-Archive e-mail address 1</span> |
| 326 | `EARCEMAILADDR2`<span class="ty">varchar(251)?</span> | E-Arşiv e-posta adresi 2<span class="en">E-Archive e-mail address 2</span> |
| 327 | `EARCEMAILADDR3`<span class="ty">varchar(251)?</span> | E-Arşiv e-posta adresi 3<span class="en">E-Archive e-mail address 3</span> |
| 328 | `FACTORYDIVNR`<span class="ty">smallint?</span> | Fabrika işyeri numarası<span class="en">Factory division number</span> |
| 329 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 330 | `ININVENNR`<span class="ty">smallint?</span> |  |
| 331 | `OUTINVENNR`<span class="ty">smallint?</span> |  |
| 332 | `QTYDEPDURATION`<span class="ty">float?</span> |  |
| 333 | `QTYINDEPDURATION`<span class="ty">float?</span> |  |
| 334 | `OVERLAPTYPE`<span class="ty">smallint?</span> |  |
| 335 | `OVERLAPAMNT`<span class="ty">float?</span> |  |
| 336 | `OVERLAPPERC`<span class="ty">float?</span> |  |
| 337 | `BROKERCOMP`<span class="ty">smallint?</span> |  |
| 338 | `CREATEWHFICHE`<span class="ty">smallint?</span> |  |
| 339 | `EINVCUSTOM`<span class="ty">smallint?</span> |  |
| 340 | `SUBCONT`<span class="ty">smallint?</span> |  |
| 341 | `ORDPRIORITY`<span class="ty">smallint?</span> |  |
| 342 | `ACCEPTEDESP`<span class="ty">smallint?</span> | E-İrsaliye kullanıcısı<span class="en">E-Dispatch user</span> |
| 343 | `PROFILEIDDESP`<span class="ty">smallint?</span> | E-İrsaliye profili<span class="en">E-Dispatch profile</span> |
| 344 | `LABELINFODESP`<span class="ty">smallint?</span> |  |
| 345 | `POSTLABELCODEDESP`<span class="ty">varchar(101)?</span> | E-İrsaliye posta kutusu etiketi<span class="en">E-Dispatch mailbox (post box) label</span> |
| 346 | `SENDERLABELCODEDESP`<span class="ty">varchar(101)?</span> | E-İrsaliye gönderici birim etiketi<span class="en">E-Dispatch sender unit label</span> |
| 347 | `ACCEPTEINVPUBLIC`<span class="ty">smallint?</span> |  |
| 348 | `PUBLICBNACCREF`<span class="ty">int?</span> |  |
| 349 | `PAYMENTPROCBRANCH`<span class="ty">smallint?</span> |  |
| 350 | `EXIMSENDEMAILADDR`<span class="ty">varchar(251)?</span> | İthalat/ihracat form gönderimi (e-posta adresi)<span class="en">Import/export form sending e-mail address</span> |
| 351 | `EXIMSENDMETHOD`<span class="ty">smallint?</span> | İthalat/ihracat form gönderimi metodu<span class="en">Import/export form sending method</span> |
| 352 | `EXIMSENDFAXNR`<span class="ty">varchar(16)?</span> | İthalat/ihracat form gönderimi (faks numarası)<span class="en">Import/export form sending fax number</span> |
| 353 | `EXIMSENDFORMAT`<span class="ty">smallint?</span> | İthalat/ihracat formu gönderim formatı<span class="en">Import/export form sending format</span> |
| 354 | `KVKKANONYDATE`<span class="ty">datetime?</span> | KVKK anonimleştirme tarihi<span class="en">Personal data protection (KVKK) anonymization date</span> |
| 355 | `KVKKBEGDATE`<span class="ty">datetime?</span> | KVKK izin başlangıç tarihi<span class="en">Personal data protection (KVKK) consent start date</span> |
| 356 | `KVKKPERMSTATUS`<span class="ty">smallint?</span> | KVKK izin durumu<span class="en">Personal data protection (KVKK) consent status</span> |
| 357 | `KVKKENDDATE`<span class="ty">datetime?</span> | KVKK izin bitiş tarihi<span class="en">Personal data protection (KVKK) consent end date</span> |
| 358 | `KVKKANONYSTATUS`<span class="ty">smallint?</span> | KVKK anonimleştirme durumu<span class="en">Personal data protection (KVKK) anonymization status</span> |
| 359 | `KVKKCANCELDATE`<span class="ty">datetime?</span> | KVKK izin iptal tarihi<span class="en">Personal data protection (KVKK) consent cancellation date</span> |
| 360 | `EXIMPAYTYPREF`<span class="ty">int?</span> | Dış ticaret ödeme şekli referansı<span class="en">Foreign trade payment type reference</span> |
| 361 | `EXIMBRBANKREF`<span class="ty">int?</span> |  |
| 362 | `EXIMCUSTOMREF`<span class="ty">int?</span> | Gümrük referansı<span class="en">Customs office reference</span> |
| 363 | `EXCNTRYREF`<span class="ty">int?</span> |  |
| 364 | `IMCNTRYTYP`<span class="ty">smallint?</span> |  |
| 365 | `IMCNTRYREF`<span class="ty">int?</span> |  |
| 366 | `EXIMFRGHTCLREF`<span class="ty">int?</span> | Nakliyeci cari hesap referansı<span class="en">Freight forwarder account reference</span> |
| 367 | `DISPPRINTCNT`<span class="ty">smallint?</span> | İrsaliye basım sayısı<span class="en">Dispatch note print count</span> |
| 368 | `ORDPRINTCNT`<span class="ty">smallint?</span> | Sipariş basım sayısı<span class="en">Order print count</span> |
| 369 | `EXIMREGTYPREF`<span class="ty">int?</span> | Rejim türü referansı<span class="en">Customs regime type reference</span> |
| 370 | `EXIMNTFYCLREF`<span class="ty">int?</span> | İhbar edilecek (notify) cari hesap referansı<span class="en">Notify party account reference</span> |
| 371 | `EXIMCNSLTCLREF`<span class="ty">int?</span> | Gümrük müşaviri cari hesap referansı<span class="en">Customs consultant account reference</span> |
| 372 | `INCHTELCODES2`<span class="ty">varchar(9)?</span> | 2. ilgili kişi telefon alan kodu<span class="en">Contact person 2 phone area code</span> |
| 373 | `INCHTELCODES3`<span class="ty">varchar(9)?</span> | 3. ilgili kişi telefon alan kodu<span class="en">Contact person 3 phone area code</span> |
| 374 | `INCHTELNRS1`<span class="ty">varchar(51)?</span> | 1. ilgili kişi telefon numarası<span class="en">Contact person 1 phone number</span> |
| 375 | `CLCCANDEDUCT`<span class="ty">smallint?</span> |  |
| 376 | `DRIVERREF`<span class="ty">int?</span> |  |
| 377 | `INCHTELCODES1`<span class="ty">varchar(9)?</span> | 1. ilgili kişi telefon alan kodu<span class="en">Contact person 1 phone area code</span> |
| 378 | `INCHTELNRS2`<span class="ty">varchar(51)?</span> | 2. ilgili kişi telefon numarası<span class="en">Contact person 2 phone number</span> |
| 379 | `INCHTELEXTNUMS3`<span class="ty">varchar(9)?</span> | 3. ilgili kişi dahili telefon numarası<span class="en">Contact person 3 phone extension</span> |
| 380 | `NOTIFYCRDREF`<span class="ty">int?</span> |  |
| 381 | `EXCNTRYTYP`<span class="ty">smallint?</span> |  |
| 382 | `INCHTELNRS3`<span class="ty">varchar(51)?</span> | 3. ilgili kişi telefon numarası<span class="en">Contact person 3 phone number</span> |
| 383 | `INCHTELEXTNUMS1`<span class="ty">varchar(9)?</span> | 1. ilgili kişi dahili telefon numarası<span class="en">Contact person 1 phone extension</span> |
| 384 | `INCHTELEXTNUMS2`<span class="ty">varchar(9)?</span> | 2. ilgili kişi dahili telefon numarası<span class="en">Contact person 2 phone extension</span> |
| 385 | `INSTAGRAMURL`<span class="ty">varchar(121)?</span> | Instagram adresi<span class="en">Instagram URL</span> |
| 386 | `LINKEDINURL`<span class="ty">varchar(121)?</span> | LinkedIn adresi<span class="en">LinkedIn URL</span> |
| 387 | `WHATSAPPID`<span class="ty">varchar(121)?</span> | WhatsApp kimliği<span class="en">WhatsApp ID</span> |
| 388 | `COMMRECORDNO`<span class="ty">varchar(33)?</span> | Ticaret sicil numarası<span class="en">Trade registry number</span> |
| 389 | `CLPTYPEFORPPAYDT`<span class="ty">smallint?</span> |  |
| 390 | `CLSTYPEFORPPAYDT`<span class="ty">smallint?</span> |  |
| 391 | `MERSISNO`<span class="ty">varchar(17)?</span> | MERSİS numarası<span class="en">MERSIS (central registry) number</span> |
| 392 | `ESCHEMA`<span class="ty">smallint?</span> |  |

## Kod değerleri

### CARDTYPE

*Cari hesap kartı türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#clcard-cardtype).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Alıcı<span class="en">Customer</span> |
| 2 | Satıcı<span class="en">Vendor</span> |
| 3 | Alıcı + satıcı<span class="en">Customer and vendor</span> |
| 4 | Grup şirketi<span class="en">Group company</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PAYMENTREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `PPGROUPREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `PPGROUPREF` |  |
| `EXPBUSTYPREF` | L_PERMFILE | `LOGICALREF` |  |
| `WFLOWCRDREF` | [WFTASK](LG_XXX_WFTASK.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| DLG_021_CLCARD_IDX1 |  | `LOGICALREF`, `CODE`, `DEFINITION_`, `ISPERSCOMP`, `TAXNR`, `TCKNO`, `POSTLABELCODE`, `SENDERLABELCODE`, `ACCEPTEINV`, `PROFILEID` |
| I021_CLCARD_I1 | evet | `LOGICALREF` |
| I021_CLCARD_I10 | evet | `PURCHBRWS`, `ACTIVE`, `CODE` |
| I021_CLCARD_I11 | evet | `SALESBRWS`, `ACTIVE`, `CODE` |
| I021_CLCARD_I12 | evet | `IMPBRWS`, `ACTIVE`, `CODE` |
| I021_CLCARD_I13 | evet | `EXPBRWS`, `ACTIVE`, `CODE` |
| I021_CLCARD_I14 | evet | `FINBRWS`, `ACTIVE`, `CODE` |
| I021_CLCARD_I15 |  | `PURCHBRWS`, `ACTIVE`, `DEFINITION_` |
| I021_CLCARD_I16 |  | `SALESBRWS`, `ACTIVE`, `DEFINITION_` |
| I021_CLCARD_I17 |  | `IMPBRWS`, `ACTIVE`, `DEFINITION_` |
| I021_CLCARD_I18 |  | `EXPBRWS`, `ACTIVE`, `DEFINITION_` |
| I021_CLCARD_I19 |  | `FINBRWS`, `ACTIVE`, `DEFINITION_` |
| I021_CLCARD_I2 | evet | `CODE` |
| I021_CLCARD_I20 |  | `ACTIVE`, `CARDTYPE`, `RECSTATUS`, `STORECREDITCARDNO` |
| I021_CLCARD_I21 |  | `TAXNR` |
| I021_CLCARD_I22 |  | `GLOBALID` |
| I021_CLCARD_I23 |  | `GUID` |
| I021_CLCARD_I3 |  | `DEFINITION_` |
| I021_CLCARD_I4 | evet | `ACTIVE`, `CODE` · INCLUDE `COUNTRY`, `SPECODE5`, `CCURRENCY`, `DEFINITION_` |
| I021_CLCARD_I5 |  | `ACTIVE`, `DEFINITION_` |
| I021_CLCARD_I6 |  | `LOGOID` |
| I021_CLCARD_I7 |  | `CARDTYPE`, `PARENTCLREF` |
| I021_CLCARD_I8 |  | `ACTIVE`, `CARDTYPE` |
| I021_CLCARD_I9 | evet | `LOWLEVELCODES1`, `LOWLEVELCODES2`, `LOWLEVELCODES3`, `LOWLEVELCODES4`, `LOWLEVELCODES5`, `LOWLEVELCODES6`, `LOWLEVELCODES7`, `LOGICALREF` |
| IX_CITYCODE |  | `CITYCODE` |
| IX_LG_021_CLCARD_CODE |  | `CODE` |
