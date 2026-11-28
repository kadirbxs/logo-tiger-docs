---
hide:
  - navigation
---

# ITEMS

<p class="lede">Malzeme kartları<span class="en">Item cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ITEMS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>234</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACTIVE`<span class="ty">smallint?</span> | Malzeme kartı durumu<span class="en">Item card status</span> |
| 3 | [`CARDTYPE`](#cardtype)<span class="ty">smallint?</span> | Malzeme kartı türü<span class="en">Item card type</span> |
| 4 | `CODE`<span class="ty">varchar(100)?</span> | Malzeme kartı kodu<span class="en">Item card code</span> |
| 5 | `NAME`<span class="ty">varchar(500)?</span> | Malzeme açıklaması<span class="en">Item description</span> |
| 6 | `STGRPCODE`<span class="ty">varchar(100)?</span> | Malzeme grup kodu<span class="en">Item group code</span> |
| 7 | `PRODUCERCODE`<span class="ty">varchar(101)?</span> | Üretici kodu<span class="en">Producer code</span> |
| 8 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 9 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 10 | `CLASSTYPE`<span class="ty">smallint?</span> | Sınıf türü<span class="en">Class type</span> |
| 11 | `PURCHBRWS`<span class="ty">smallint?</span> | Satınalmada kullanılır<span class="en">Used in purchasing</span> |
| 12 | `SALESBRWS`<span class="ty">smallint?</span> | Satış ve dağıtımda kullanılır<span class="en">Used in sales and distribution</span> |
| 13 | `MTRLBRWS`<span class="ty">smallint?</span> | Malzeme yönetiminde kullanılır<span class="en">Used in material management</span> |
| 14 | `VAT`<span class="ty">float?</span> | Alış KDV oranı<span class="en">Purchase VAT rate</span> |
| 15 | `PAYMENTREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 16 | `TRACKTYPE`<span class="ty">smallint?</span> | İzleme yöntemi<span class="en">Tracking method</span> |
| 17 | `LOCTRACKING`<span class="ty">smallint?</span> | Stok yeri takibi<span class="en">Location tracking</span> |
| 18 | `TOOL`<span class="ty">smallint?</span> | Araç<span class="en">Tool</span> |
| 19 | `AUTOINCSL`<span class="ty">smallint?</span> | Otomatik Lot/Seri numarası artırımı<span class="en">Automatic increase lot / serial number</span> |
| 20 | `DIVLOTSIZE`<span class="ty">smallint?</span> | Bölünebilir lot büyüklüğü<span class="en">Dividable lot size</span> |
| 21 | `SHELFLIFE`<span class="ty">float?</span> | Raf ömrü<span class="en">Shelf life</span> |
| 22 | `SHELFDATE`<span class="ty">smallint?</span> | Raf ömrü birimi<span class="en">Shelf life unit</span> |
| 23 | `DOMINANTREFS1`<span class="ty">int?</span> | Üst malzeme sınıfı referansı (genel bilgiler)<span class="en">Parent material class reference (general information)</span> |
| 24 | `DOMINANTREFS2`<span class="ty">int?</span> | Üst malzeme sınıfı referansı (ambar parametreleri)<span class="en">Parent material class reference (warehouse parameters)</span> |
| 25 | `DOMINANTREFS3`<span class="ty">int?</span> | Üst malzeme sınıfı referansı (fabrika parametreleri)<span class="en">Parent material class reference (factory parameters)</span> |
| 26 | `DOMINANTREFS4`<span class="ty">int?</span> | Üst malzeme sınıfı referansı (iş istasyonu parametreleri)<span class="en">Parent material class reference (workstation parameters)</span> |
| 27 | `DOMINANTREFS5`<span class="ty">int?</span> | Üst malzeme sınıfı referansı (birimler)<span class="en">Parent material class reference (units)</span> |
| 28 | `DOMINANTREFS6`<span class="ty">int?</span> | Üst malzeme sınıfı referansı (fiyatlar)<span class="en">Parent material class reference (prices)</span> |
| 29 | `DOMINANTREFS7`<span class="ty">int?</span> | Tablolu malzeme sınıfı referansı<span class="en">Material class reference with table</span> |
| 30 | `DOMINANTREFS8`<span class="ty">int?</span> | Üst malzeme sınıfı referansı (müşteri/tedarikçi bağlantıları)<span class="en">Parent material class reference (customer/supplier links)</span> |
| 31 | `DOMINANTREFS9`<span class="ty">int?</span> | Üst malzeme sınıfı referansı (muhasebe hesapları)<span class="en">Parent material class reference (GL accounts)</span> |
| 32 | `DOMINANTREFS10`<span class="ty">int?</span> | Üst malzeme sınıfı referansı (kalite kontrol kriter setleri)<span class="en">Parent material class reference (inspection criteria sets)</span> |
| 33 | `DOMINANTREFS11`<span class="ty">int?</span> | Üst malzeme sınıfı referansı (reçete bağlantıları)<span class="en">Parent material class reference (bill of materials links)</span> |
| 34 | `DOMINANTREFS12`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 35 | `IMAGEINC`<span class="ty">smallint?</span> | Resim içeriyor<span class="en">Contains image</span> |
| 36 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 37 | `DEPRTYPE`<span class="ty">smallint?</span> | Amortisman türü<span class="en">Depreciation type</span> |
| 38 | `DEPRRATE`<span class="ty">float?</span> | Amortisman oranı<span class="en">Depreciation rate</span> |
| 39 | `DEPRDUR`<span class="ty">smallint?</span> | Amortisman süresi<span class="en">Depreciation duration</span> |
| 40 | `SALVAGEVAL`<span class="ty">float?</span> | Hurda değeri<span class="en">Salvage value</span> |
| 41 | `REVALFLAG`<span class="ty">smallint?</span> | Yeniden değerleme<span class="en">Revaluation</span> |
| 42 | `REVDEPRFLAG`<span class="ty">smallint?</span> | Değerleme amortismanı<span class="en">Revaluation depreciations</span> |
| 43 | `PARTDEP`<span class="ty">smallint?</span> | Parçalı amortisman<span class="en">Partial depreciation</span> |
| 44 | `DEPRTYPE2`<span class="ty">smallint?</span> | Ulusal amortisman türü<span class="en">National depreciation type</span> |
| 45 | `DEPRRATE2`<span class="ty">float?</span> | Ulusal amortisman oranı<span class="en">National depreciation rate</span> |
| 46 | `DEPRDUR2`<span class="ty">smallint?</span> | Ulusal amortisman süresi<span class="en">National depreciation duration</span> |
| 47 | `REVALFLAG2`<span class="ty">smallint?</span> | Ulusal yeniden değerleme<span class="en">National revaluation</span> |
| 48 | `REVDEPRFLAG2`<span class="ty">smallint?</span> | Ulusal değerleme amortismanı<span class="en">National revaluation depreciations</span> |
| 49 | `PARTDEP2`<span class="ty">smallint?</span> | Ulusal parçalı amortisman<span class="en">National partial depreciation</span> |
| 50 | `APPROVED`<span class="ty">smallint?</span> | Onaylama bilgisi<span class="en">Approval information</span> |
| 51 | `UNITSETREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 52 | `QCCSETREF`<span class="ty">int?</span> | Kalite kontrol kriter seti referansı<span class="en">Inspection criteria set reference</span> |
| 53 | `DISTAMOUNT`<span class="ty">float?</span> | Tablolu malzeme sınıfı dağıtım miktarı<span class="en">Material class with table distribution amount</span> |
| 54 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 55 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 56 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 57 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 58 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 59 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 60 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 61 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 62 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 63 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 64 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 65 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 66 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 67 | `UNIVID`<span class="ty">varchar(25)?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 68 | `DISTLOTUNITS`<span class="ty">smallint?</span> | Lot birimleri dağıtılabilir<span class="en">Lot units can be distributed</span> |
| 69 | `COMBLOTUNITS`<span class="ty">smallint?</span> | Lot birimleri birleştirilebilir<span class="en">Lot units can be combined</span> |
| 70 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 71 | `DISTPOINT`<span class="ty">float?</span> | Dağıtım noktası<span class="en">Distribution point</span> |
| 72 | `CAMPPOINT`<span class="ty">float?</span> | Kampanya puanı<span class="en">Campaign points</span> |
| 73 | `CANUSEINTRNS`<span class="ty">smallint?</span> | Hareketlerde kullanılabilir<span class="en">This can be used in transactions</span> |
| 74 | `ISONR`<span class="ty">varchar(11)?</span> | Malzeme ISO numarası<span class="en">Item ISO number</span> |
| 75 | `GROUPNR`<span class="ty">varchar(9)?</span> | Intrastat numarası<span class="en">Intrastat number</span> |
| 76 | `PRODCOUNTRY`<span class="ty">varchar(13)?</span> | Üretildiği ülke<span class="en">Country of production</span> |
| 77 | `ADDTAXREF`<span class="ty">int?</span> | Ek vergi referansı<span class="en">Additional tax reference</span> |
| 78 | `QPRODAMNT`<span class="ty">float?</span> | Hızlı üretim miktarı<span class="en">Fast production quantity</span> |
| 79 | `QPRODUOM`<span class="ty">int?</span> | Hızlı üretim birimi<span class="en">Fast production unit</span> |
| 80 | `QPRODSRCINDEX`<span class="ty">smallint?</span> | Hızlı üretim ambarı<span class="en">Fast production warehouse</span> |
| 81 | `EXTACCESSFLAGS`<span class="ty">int?</span> | Dış ortam erişim seçenekleri (e-iş, satış noktası)<span class="en">External access options (e-business, point of sale)</span> |
| 82 | `PACKET`<span class="ty">smallint?</span> | Paket<span class="en">Package</span> |
| 83 | `SALVAGEVAL2`<span class="ty">float?</span> | Uluslararası hurda değeri<span class="en">International salvage value</span> |
| 84 | `SELLVAT`<span class="ty">float?</span> | Satış KDV oranı<span class="en">Sales VAT rate</span> |
| 85 | `RETURNVAT`<span class="ty">float?</span> | İade KDV oranı<span class="en">Return VAT rate</span> |
| 86 | `LOGOID`<span class="ty">varchar(25)?</span> | Logo ID |
| 87 | `LIDCONFIRMED`<span class="ty">smallint?</span> | Logo ID onaylı<span class="en">Logo ID confirmed</span> |
| 88 | `GTIPCODE`<span class="ty">varchar(25)?</span> | GTİP kodu<span class="en">Customs tariff (GTIP) code</span> |
| 89 | `EXPCTGNO`<span class="ty">varchar(25)?</span> | İhracat kategori numarası<span class="en">Export category number</span> |
| 90 | `B2CCODE`<span class="ty">varchar(25)?</span> | E-Mağaza kodu<span class="en">E-Store code</span> |
| 91 | `MARKREF`<span class="ty">int?</span> | Marka referansı<span class="en">Brand reference</span> |
| 92 | `IMAGE2INC`<span class="ty">smallint?</span> | İkinci resim var<span class="en">Has second image</span> |
| 93 | `AVRWHDURATION`<span class="ty">float?</span> | Stokta kalma süresi<span class="en">Average warehouse duration</span> |
| 94 | `EXTCARDFLAGS`<span class="ty">int?</span> | Firma ilişkisi<span class="en">Company relation</span> |
| 95 | `MINORDAMOUNT`<span class="ty">float?</span> | Asgari sipariş miktarı<span class="en">Minimum order quantity</span> |
| 96 | `FREIGHTPLACE`<span class="ty">varchar(51)?</span> | Sevkiyat çıkış yeri<span class="en">Delivery output point</span> |
| 97 | `FREIGHTTYPCODE1`<span class="ty">varchar(13)?</span> | Nakliye türü kodu 1<span class="en">Freight type code 1</span> |
| 98 | `FREIGHTTYPCODE2`<span class="ty">varchar(13)?</span> | Nakliye türü kodu 2<span class="en">Freight type code 2</span> |
| 99 | `FREIGHTTYPCODE3`<span class="ty">varchar(13)?</span> | Nakliye türü kodu 3<span class="en">Freight type code 3</span> |
| 100 | `FREIGHTTYPCODE4`<span class="ty">varchar(13)?</span> | Nakliye türü kodu 4<span class="en">Freight type code 4</span> |
| 101 | `FREIGHTTYPCODE5`<span class="ty">varchar(13)?</span> | Nakliye türü kodu 5<span class="en">Freight type code 5</span> |
| 102 | `FREIGHTTYPCODE6`<span class="ty">varchar(13)?</span> | Nakliye türü kodu 6<span class="en">Freight type code 6</span> |
| 103 | `FREIGHTTYPCODE7`<span class="ty">varchar(13)?</span> | Nakliye türü kodu 7<span class="en">Freight type code 7</span> |
| 104 | `FREIGHTTYPCODE8`<span class="ty">varchar(13)?</span> | Nakliye türü kodu 8<span class="en">Freight type code 8</span> |
| 105 | `FREIGHTTYPCODE9`<span class="ty">varchar(13)?</span> | Nakliye türü kodu 9<span class="en">Freight type code 9</span> |
| 106 | `FREIGHTTYPCODE10`<span class="ty">varchar(13)?</span> | Nakliye türü kodu 10<span class="en">Freight type code 10</span> |
| 107 | `STATECODE`<span class="ty">varchar(13)?</span> | Eyalet kodu<span class="en">State code</span> |
| 108 | `STATENAME`<span class="ty">varchar(41)?</span> | Eyalet ismi<span class="en">State name</span> |
| 109 | `EXPCATEGORY`<span class="ty">varchar(25)?</span> | İhraç kategorisi<span class="en">Export category</span> |
| 110 | `LOSTFACTOR`<span class="ty">float?</span> | Fire faktörü<span class="en">Scrap rate</span> |
| 111 | `TEXTINCENG`<span class="ty">smallint?</span> | İngilizce ek açıklama (metin) var<span class="en">Has attached english text</span> |
| 112 | `EANBARCODE`<span class="ty">varchar(25)?</span> | Ürün barkodu (EAN)<span class="en">Product barcode (EAN)</span> |
| 113 | `DEPRCLASSTYPE`<span class="ty">varchar(31)?</span> |  |
| 114 | `WFLOWCRDREF`<span class="ty">int?</span> | İş akış kartı referansı<span class="en">Workflow card reference</span> |
| 115 | `SELLPRVAT`<span class="ty">float?</span> | Perakende satış KDV oranı<span class="en">Retail sales VAT rate</span> |
| 116 | `RETURNPRVAT`<span class="ty">float?</span> | Perakende iade KDV oranı<span class="en">Retail return VAT rate</span> |
| 117 | `LOWLEVELCODES1`<span class="ty">int?</span> |  |
| 118 | `LOWLEVELCODES2`<span class="ty">int?</span> |  |
| 119 | `LOWLEVELCODES3`<span class="ty">int?</span> |  |
| 120 | `LOWLEVELCODES4`<span class="ty">int?</span> |  |
| 121 | `LOWLEVELCODES5`<span class="ty">int?</span> |  |
| 122 | `LOWLEVELCODES6`<span class="ty">int?</span> |  |
| 123 | `LOWLEVELCODES7`<span class="ty">int?</span> |  |
| 124 | `LOWLEVELCODES8`<span class="ty">int?</span> |  |
| 125 | `LOWLEVELCODES9`<span class="ty">int?</span> |  |
| 126 | `LOWLEVELCODES10`<span class="ty">int?</span> |  |
| 127 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 128 | `QPRODDEPART`<span class="ty">smallint?</span> | Hızlı üretim bölümü<span class="en">Quick production department</span> |
| 129 | `CANCONFIGURE`<span class="ty">smallint?</span> |  |
| 130 | `CHARSETREF`<span class="ty">int?</span> | Özellik seti referansı<span class="en">Characteristic set reference</span> |
| 131 | `CANDEDUCT`<span class="ty">smallint?</span> | Tevkifat uygulanabilir<span class="en">Withholding applicable</span> |
| 132 | `CONSCODEREF`<span class="ty">int?</span> |  |
| 133 | `SPECODE2`<span class="ty">varchar(11)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 134 | `SPECODE3`<span class="ty">varchar(11)?</span> | Özel kod 3<span class="en">Special code 3</span> |
| 135 | `SPECODE4`<span class="ty">varchar(11)?</span> | Özel kod 4<span class="en">Special code 4</span> |
| 136 | `SPECODE5`<span class="ty">varchar(11)?</span> | Özel kod 5<span class="en">Special code 5</span> |
| 137 | `EXPENSE`<span class="ty">smallint?</span> |  |
| 138 | `ORIGIN`<span class="ty">varchar(25)?</span> | Menşei<span class="en">Origin</span> |
| 139 | `NAME2`<span class="ty">varchar(51)?</span> | Malzeme açıklaması 2<span class="en">Item description 2</span> |
| 140 | `COMPKDVUSE`<span class="ty">smallint?</span> |  |
| 141 | `USEDINPERIODS`<span class="ty">smallint?</span> |  |
| 142 | `EXIMTAX1`<span class="ty">float?</span> |  |
| 143 | `EXIMTAX2`<span class="ty">float?</span> |  |
| 144 | `EXIMTAX3`<span class="ty">float?</span> |  |
| 145 | `EXIMTAX4`<span class="ty">float?</span> |  |
| 146 | `EXIMTAX5`<span class="ty">float?</span> |  |
| 147 | `PRODUCTLEVEL`<span class="ty">smallint?</span> |  |
| 148 | `APPSPEVATMATRAH`<span class="ty">smallint?</span> |  |
| 149 | `NAME3`<span class="ty">varchar(500)?</span> | Malzeme açıklaması 3<span class="en">Item description 3</span> |
| 150 | `FACOSTKEYS`<span class="ty">smallint?</span> |  |
| 151 | `KKLINESDISABLE`<span class="ty">smallint?</span> |  |
| 152 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 153 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 154 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 155 | `SALEDEDUCTPART1`<span class="ty">smallint?</span> | Satış tevkifat oranı (pay)<span class="en">Sales withholding rate (numerator)</span> |
| 156 | `SALEDEDUCTPART2`<span class="ty">smallint?</span> | Satış tevkifat oranı (payda)<span class="en">Sales withholding rate (denominator)</span> |
| 157 | `PURCDEDUCTPART1`<span class="ty">smallint?</span> | Alış tevkifat oranı (pay)<span class="en">Purchase withholding rate (numerator)</span> |
| 158 | `PURCDEDUCTPART2`<span class="ty">smallint?</span> | Alış tevkifat oranı (payda)<span class="en">Purchase withholding rate (denominator)</span> |
| 159 | `CATEGORYID`<span class="ty">varchar(51)?</span> |  |
| 160 | `CATEGORYNAME`<span class="ty">varchar(256)?</span> |  |
| 161 | `KEYWORD1`<span class="ty">varchar(121)?</span> | Anahtar kelime 1<span class="en">Keyword 1</span> |
| 162 | `KEYWORD2`<span class="ty">varchar(121)?</span> | Anahtar kelime 2<span class="en">Keyword 2</span> |
| 163 | `KEYWORD3`<span class="ty">varchar(121)?</span> | Anahtar kelime 3<span class="en">Keyword 3</span> |
| 164 | `KEYWORD4`<span class="ty">varchar(121)?</span> | Anahtar kelime 4<span class="en">Keyword 4</span> |
| 165 | `KEYWORD5`<span class="ty">varchar(121)?</span> | Anahtar kelime 5<span class="en">Keyword 5</span> |
| 166 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 167 | `DEMANDMEETSORTFLD1`<span class="ty">varchar(51)?</span> | Talep karşılama sıralama alanı 1<span class="en">Demand fulfillment sort field 1</span> |
| 168 | `DEMANDMEETSORTFLD2`<span class="ty">varchar(51)?</span> | Talep karşılama sıralama alanı 2<span class="en">Demand fulfillment sort field 2</span> |
| 169 | `DEMANDMEETSORTFLD3`<span class="ty">varchar(51)?</span> | Talep karşılama sıralama alanı 3<span class="en">Demand fulfillment sort field 3</span> |
| 170 | `DEMANDMEETSORTFLD4`<span class="ty">varchar(51)?</span> | Talep karşılama sıralama alanı 4<span class="en">Demand fulfillment sort field 4</span> |
| 171 | `DEMANDMEETSORTFLD5`<span class="ty">varchar(51)?</span> | Talep karşılama sıralama alanı 5<span class="en">Demand fulfillment sort field 5</span> |
| 172 | `DEDUCTCODE`<span class="ty">varchar(11)?</span> | Tevkifat kodu<span class="en">Withholding code</span> |
| 173 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 174 | `NAME4`<span class="ty">varchar(500)?</span> | Malzeme açıklaması 4<span class="en">Item description 4</span> |
| 175 | `QPRODSUBAMNT`<span class="ty">float?</span> |  |
| 176 | `QPRODSUBUOM`<span class="ty">int?</span> |  |
| 177 | `QPRODSUBSRCINDEX`<span class="ty">smallint?</span> |  |
| 178 | `QPRODSUBDEPART`<span class="ty">smallint?</span> |  |
| 179 | `PORDAMNTTOLERANCE`<span class="ty">float?</span> | Satınalma siparişi miktar toleransı<span class="en">Purchase order quantity tolerance</span> |
| 180 | `SORDAMNTTOLERANCE`<span class="ty">float?</span> | Satış siparişi miktar toleransı<span class="en">Sales order quantity tolerance</span> |
| 181 | `MULTIADDTAX`<span class="ty">smallint?</span> | Çoklu ek vergi<span class="en">Multiple additional taxes</span> |
| 182 | `CPACODE`<span class="ty">varchar(25)?</span> | CPA kodu<span class="en">CPA code</span> |
| 183 | `PUBLICCOUNTRYREF`<span class="ty">int?</span> |  |
| 184 | `FAUSEFULLIFECODE`<span class="ty">varchar(11)?</span> | Faydalı ömür kodu<span class="en">Useful life code</span> |
| 185 | `FAUSEFULLIFECODE2`<span class="ty">varchar(11)?</span> | Faydalı ömür kodu 2<span class="en">Useful life code 2</span> |
| 186 | `MOLDMAINTBEGDATE`<span class="ty">datetime?</span> | Kalıp bakım başlangıç tarihi<span class="en">Mold maintenance start date</span> |
| 187 | `MOLDMAINTTYPE`<span class="ty">smallint?</span> |  |
| 188 | `MOLDLIFEASRATIO`<span class="ty">smallint?</span> |  |
| 189 | `MOLDMAINTPERIOD`<span class="ty">float?</span> | Kalıp bakım periyodu<span class="en">Mold maintenance period</span> |
| 190 | `GAINTYPE`<span class="ty">smallint?</span> |  |
| 191 | `OBTAINTYPE`<span class="ty">smallint?</span> |  |
| 192 | `MOLDMAINTPERUNIT`<span class="ty">smallint?</span> | Kalıp bakım periyodu birimi<span class="en">Mold maintenance period unit</span> |
| 193 | `MOLDUSAGELIFE`<span class="ty">float?</span> | Kalıp kullanım ömrü<span class="en">Mold usage life</span> |
| 194 | `MOLDLIFETRACKTYPE`<span class="ty">smallint?</span> |  |
| 195 | `MOLD`<span class="ty">smallint?</span> | Kalıp<span class="en">Mold</span> |
| 196 | `MOLDFACTOR`<span class="ty">smallint?</span> |  |
| 197 | `MOLDMAINTLIFE`<span class="ty">float?</span> |  |
| 198 | `MOLDMAINTLIFETYPE`<span class="ty">smallint?</span> |  |
| 199 | `MOLDMAINTNUMBER`<span class="ty">int?</span> |  |
| 200 | `LEVELCONTROL`<span class="ty">smallint?</span> |  |
| 201 | `NOTIFYCRDREF`<span class="ty">int?</span> |  |
| 202 | `NODISCOUNT`<span class="ty">smallint?</span> | İndirim uygulanmaz<span class="en">No discount applied</span> |
| 203 | `FORECASTCODE`<span class="ty">varchar(25)?</span> |  |
| 204 | `SALESLIMITQUANTITY`<span class="ty">float?</span> |  |
| 205 | `EXIMREGTYPREF`<span class="ty">int?</span> | Rejim türü referansı<span class="en">Customs regime type reference</span> |
| 206 | `PROFITMARGINRATE`<span class="ty">float?</span> | Kâr marjı oranı<span class="en">Profit margin rate</span> |
| 207 | `ORDCMPRICETYPECODE`<span class="ty">varchar(21)?</span> |  |
| 208 | `PAYERID`<span class="ty">varchar(37)?</span> |  |
| 209 | `PAYERACTIVE`<span class="ty">smallint?</span> |  |
| 210 | `PURCHDEDUCTCODE`<span class="ty">varchar(11)?</span> | Alış tevkifat kodu<span class="en">Purchase withholding code</span> |
| 211 | `ADDTAXSALESBRWS`<span class="ty">smallint?</span> |  |
| 212 | `DRAFTOFFERBRWS`<span class="ty">smallint?</span> |  |
| 213 | `PRODCLREF`<span class="ty">int?</span> |  |
| 214 | `PURCHDISPRATETOT`<span class="ty">float?</span> |  |
| 215 | `SALESDISPRATETOT`<span class="ty">float?</span> |  |
| 216 | `ADDTAXPURCHBRWS`<span class="ty">smallint?</span> |  |
| 217 | `PAYERSALESPRICE`<span class="ty">float?</span> |  |
| 218 | `UETDSTRANSPORTMODE`<span class="ty">smallint?</span> |  |
| 219 | `UETDSUNCODE`<span class="ty">varchar(9)?</span> | U-ETDS UN numarası (tehlikeli madde)<span class="en">U-ETDS UN number (dangerous goods)</span> |
| 220 | `UETDSUNDEF`<span class="ty">varchar(256)?</span> | U-ETDS UN numarası açıklaması (tehlikeli madde)<span class="en">U-ETDS UN number description (dangerous goods)</span> |
| 221 | `UETDSTRANSPORTTYPE`<span class="ty">smallint?</span> |  |
| 222 | `UETDSLOADTYPE`<span class="ty">varchar(5)?</span> | U-ETDS yük türü kodu<span class="en">U-ETDS load type code</span> |
| 223 | `UETDSLOADTYPEDEF`<span class="ty">varchar(256)?</span> | U-ETDS yük türü açıklaması<span class="en">U-ETDS load type description</span> |
| 224 | `PAYERSUBTITLE`<span class="ty">varchar(256)?</span> |  |
| 225 | `PAYERBARCODE`<span class="ty">varchar(256)?</span> |  |
| 226 | `PAYERPURCHPRICE`<span class="ty">float?</span> |  |
| 227 | `UETDSLOADUNIT`<span class="ty">varchar(5)?</span> | U-ETDS yük birimi<span class="en">U-ETDS load unit</span> |
| 228 | `TSENR`<span class="ty">varchar(41)?</span> | TSE numarası<span class="en">TSE (turkish standards institution) number</span> |
| 229 | `PAYERNAME`<span class="ty">varchar(256)?</span> |  |
| 230 | `TIBBICIHAZ`<span class="ty">smallint?</span> | Tıbbi cihaz<span class="en">Medical device</span> |
| 231 | `GTIN_UNO`<span class="ty">varchar(101)?</span> |  |
| 232 | `MATERIALTYPE`<span class="ty">smallint?</span> |  |
| 233 | `CLASSIFICATION_`<span class="ty">smallint?</span> |  |
| 234 | `LOCALTYRATE`<span class="ty">float?</span> |  |

## Kod değerleri

### CARDTYPE

*Malzeme kartı türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#items-cardtype).*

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

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PAYMENTREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `DOMINANTREFS1` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `DOMINANTREFS2` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `DOMINANTREFS3` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `DOMINANTREFS4` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `DOMINANTREFS5` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `DOMINANTREFS6` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `DOMINANTREFS8` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `DOMINANTREFS9` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `DOMINANTREFS10` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `DOMINANTREFS11` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UNITSETREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |
| `QCCSETREF` | [QCSET](LG_XXX_QCSET.md) | `LOGICALREF` |  |
| `ADDTAXREF` | [ADDTAX](LG_XXX_ADDTAX.md) | `LOGICALREF` |  |
| `WFLOWCRDREF` | [WFTASK](LG_XXX_WFTASK.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ITEMS_I1 | evet | `LOGICALREF` |
| I021_ITEMS_I10 |  | `MTRLBRWS`, `CLASSTYPE`, `ACTIVE`, `CODE` |
| I021_ITEMS_I11 |  | `UNITSETREF` |
| I021_ITEMS_I12 |  | `PURCHBRWS`, `CLASSTYPE`, `ACTIVE`, `NAME` |
| I021_ITEMS_I13 |  | `SALESBRWS`, `CLASSTYPE`, `ACTIVE`, `NAME` |
| I021_ITEMS_I14 |  | `MTRLBRWS`, `CLASSTYPE`, `ACTIVE`, `NAME` |
| I021_ITEMS_I15 |  | `LOGOID` |
| I021_ITEMS_I16 |  | `ACTIVE`, `CODE` |
| I021_ITEMS_I17 |  | `ACTIVE`, `NAME` |
| I021_ITEMS_I18 |  | `DOMINANTREFS5` |
| I021_ITEMS_I19 |  | `CARDTYPE`, `DOMINANTREFS5` |
| I021_ITEMS_I2 | evet | `CODE` |
| I021_ITEMS_I20 |  | `ACTIVE`, `CARDTYPE` |
| I021_ITEMS_I21 | evet | `CLASSTYPE`, `DOMINANTREFS5`, `LOGICALREF` |
| I021_ITEMS_I22 | evet | `LOWLEVELCODES1`, `LOWLEVELCODES2`, `LOWLEVELCODES3`, `LOWLEVELCODES4`, `LOWLEVELCODES5`, `LOWLEVELCODES6`, `LOWLEVELCODES7`, `LOGICALREF` |
| I021_ITEMS_I23 |  | `GLOBALID` |
| I021_ITEMS_I24 |  | `GUID` |
| I021_ITEMS_I25 |  | `CODE`, `MARKREF` |
| I021_ITEMS_I3 |  | `NAME` |
| I021_ITEMS_I4 |  | `PRODUCERCODE` |
| I021_ITEMS_I5 |  | `STGRPCODE` |
| I021_ITEMS_I6 |  | `CLASSTYPE`, `ACTIVE`, `CODE` |
| I021_ITEMS_I7 |  | `CLASSTYPE`, `ACTIVE`, `NAME` |
| I021_ITEMS_I8 |  | `PURCHBRWS`, `CLASSTYPE`, `ACTIVE`, `CODE` |
| I021_ITEMS_I9 |  | `SALESBRWS`, `CLASSTYPE`, `ACTIVE`, `CODE` |
| IX_ACTIVE |  | `ACTIVE` · INCLUDE `SPECODE5`, `SPECODE4`, `SPECODE`, `NAME2`, `PRODUCERCODE`, `NAME3`, `NAME`, `CODE`, `STGRPCODE`, `PRODCOUNTRY`, `NAME4` |
| IX_LG_021_ITEMS_CODE_ACTIVE |  | `CODE`, `ACTIVE` |
| IX_LG_021_ITEMS_LOGICALREF |  | `LOGICALREF` |
