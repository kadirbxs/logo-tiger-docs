---
hide:
  - navigation
---

# EINVOICEDET

<p class="lede">e-Fatura detayları<span class="en">e-Invoice details</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EINVOICEDET</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>90</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INVOICEREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoice reference</span> |
| 3 | `STFREF`<span class="ty">int?</span> | Malzeme fişi referansı<span class="en">Item slip reference</span> |
| 4 | `EINVOICETYP`<span class="ty">smallint?</span> | E-Fatura tipi<span class="en">E-Invoice type</span> |
| 5 | `PROFILEID`<span class="ty">smallint?</span> |  |
| 6 | `ESTATUS`<span class="ty">smallint?</span> | E-Belge durumu<span class="en">E-Document status</span> |
| 7 | `ESTARTDATE`<span class="ty">datetime?</span> | Fatura dönemi başlangıç tarihi<span class="en">Invoice period start date</span> |
| 8 | `EENDDATE`<span class="ty">datetime?</span> | Fatura dönemi bitiş tarihi<span class="en">Invoice period end date</span> |
| 9 | `EDESCRIPTION`<span class="ty">varchar(51)?</span> | Fatura dönemi açıklaması<span class="en">Invoice period description</span> |
| 10 | `EDURATION`<span class="ty">float?</span> | Fatura dönemi süresi<span class="en">Invoice period duration</span> |
| 11 | `EDURATIONTYPE`<span class="ty">smallint?</span> | Fatura dönemi süre birimi<span class="en">Invoice period duration unit</span> |
| 12 | `TAXTYPE`<span class="ty">smallint?</span> | Vergi türü<span class="en">Tax type</span> |
| 13 | `TUNAME`<span class="ty">varchar(31)?</span> | Turist adı<span class="en">Tourist first name</span> |
| 14 | `TUSURNAME`<span class="ty">varchar(31)?</span> | Turist soyadı<span class="en">Tourist last name</span> |
| 15 | `TUPASSPORTNO`<span class="ty">varchar(51)?</span> | Turist pasaport numarası<span class="en">Tourist passport number</span> |
| 16 | `TUPASSPORTDATE`<span class="ty">datetime?</span> | Turist pasaport veriliş tarihi<span class="en">Tourist passport issue date</span> |
| 17 | `TUNATIONALITY`<span class="ty">varchar(13)?</span> | Turist uyruk kodu<span class="en">Tourist nationality code</span> |
| 18 | `TUNATIONALITYNAME`<span class="ty">varchar(21)?</span> | Turist uyruğu<span class="en">Tourist nationality</span> |
| 19 | `TUBANKNAME`<span class="ty">varchar(51)?</span> | Turist banka adı<span class="en">Tourist bank name</span> |
| 20 | `TUBNACCOUNTNO`<span class="ty">varchar(51)?</span> | Turist banka hesap numarası<span class="en">Tourist bank account number</span> |
| 21 | `TUBNBRANCH`<span class="ty">varchar(21)?</span> | Turist banka şubesi<span class="en">Tourist bank branch</span> |
| 22 | `TUPAYMENTNOTE`<span class="ty">varchar(251)?</span> | Turist ödeme notu<span class="en">Tourist payment note</span> |
| 23 | `TUBNCURR`<span class="ty">varchar(21)?</span> | Turist banka hesabı döviz türü<span class="en">Tourist bank account currency</span> |
| 24 | `ADDR1`<span class="ty">varchar(201)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 25 | `ADDR2`<span class="ty">varchar(201)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 26 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 27 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 28 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 29 | `COUNTRY`<span class="ty">varchar(41)?</span> | Ülke<span class="en">Country</span> |
| 30 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 31 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt<span class="en">District</span> |
| 32 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 33 | `TOWN`<span class="ty">varchar(51)?</span> | İlçe<span class="en">Town</span> |
| 34 | `EXITTOWN`<span class="ty">varchar(51)?</span> |  |
| 35 | `EXITGATECODE`<span class="ty">varchar(13)?</span> | Çıkış gümrük kapısı kodu<span class="en">Exit customs gate code</span> |
| 36 | `EXITGATE`<span class="ty">varchar(51)?</span> | Çıkış gümrük kapısı<span class="en">Exit customs gate</span> |
| 37 | `AGENCYCODE`<span class="ty">varchar(13)?</span> |  |
| 38 | `AGENCY`<span class="ty">varchar(51)?</span> |  |
| 39 | `EXITCOUNTRYCODE`<span class="ty">varchar(13)?</span> | Çıkış ülkesi kodu<span class="en">Exit country code</span> |
| 40 | `EXITCOUNTRY`<span class="ty">varchar(21)?</span> | Çıkış ülkesi<span class="en">Exit country</span> |
| 41 | `TRANSPORTTYP`<span class="ty">smallint?</span> | Taşıma şekli<span class="en">Transport mode</span> |
| 42 | `TRANSPORTTYPCODE`<span class="ty">varchar(13)?</span> | Taşıma şekli kodu<span class="en">Transport mode code</span> |
| 43 | `TRANSPORTTYPNAME`<span class="ty">varchar(51)?</span> | Taşıma şekli adı<span class="en">Transport mode name</span> |
| 44 | `EXITDATE`<span class="ty">datetime?</span> | Çıkış tarihi<span class="en">Exit date</span> |
| 45 | `EXITTIME`<span class="ty">int?</span> | Çıkış saati<span class="en">Exit time</span> |
| 46 | `FLIGHTNUMBER`<span class="ty">varchar(51)?</span> | Uçuş numarası<span class="en">Flight number</span> |
| 47 | `GUIDE`<span class="ty">varchar(51)?</span> |  |
| 48 | `TURETPRICE`<span class="ty">float?</span> |  |
| 49 | `SENDEINVCUSTOM`<span class="ty">smallint?</span> |  |
| 50 | `EINVOICETYPSGK`<span class="ty">smallint?</span> | SGK fatura tipi<span class="en">Social security (SGK) invoice type</span> |
| 51 | `TAXPAYERCODE`<span class="ty">varchar(101)?</span> |  |
| 52 | `TAXPAYERNAME`<span class="ty">varchar(101)?</span> |  |
| 53 | `DOCUMENTNOSGK`<span class="ty">varchar(51)?</span> | SGK belge numarası<span class="en">Social security (SGK) document number</span> |
| 54 | `DRIVERNAME1`<span class="ty">varchar(31)?</span> | Sürücü adı 1<span class="en">Driver first name 1</span> |
| 55 | `DRIVERNAME2`<span class="ty">varchar(31)?</span> | Sürücü adı 2<span class="en">Driver first name 2</span> |
| 56 | `DRIVERNAME3`<span class="ty">varchar(31)?</span> | Sürücü adı 3<span class="en">Driver first name 3</span> |
| 57 | `DRIVERSURNAME1`<span class="ty">varchar(31)?</span> | Sürücü soyadı 1<span class="en">Driver surname 1</span> |
| 58 | `DRIVERSURNAME2`<span class="ty">varchar(31)?</span> | Sürücü soyadı 2<span class="en">Driver surname 2</span> |
| 59 | `DRIVERSURNAME3`<span class="ty">varchar(31)?</span> | Sürücü soyadı 3<span class="en">Driver surname 3</span> |
| 60 | `DRIVERTCKNO1`<span class="ty">varchar(16)?</span> | Sürücü T.C. kimlik numarası 1<span class="en">Driver turkish ID number 1</span> |
| 61 | `DRIVERTCKNO2`<span class="ty">varchar(16)?</span> | Sürücü T.C. kimlik numarası 2<span class="en">Driver turkish ID number 2</span> |
| 62 | `DRIVERTCKNO3`<span class="ty">varchar(16)?</span> | Sürücü T.C. kimlik numarası 3<span class="en">Driver turkish ID number 3</span> |
| 63 | `PLATENUM1`<span class="ty">varchar(31)?</span> | Plaka 1<span class="en">Plate number 1</span> |
| 64 | `PLATENUM2`<span class="ty">varchar(31)?</span> | Plaka 2<span class="en">Plate number 2</span> |
| 65 | `PLATENUM3`<span class="ty">varchar(31)?</span> | Plaka 3<span class="en">Plate number 3</span> |
| 66 | `CHASSISNUM1`<span class="ty">varchar(51)?</span> | Şasi numarası 1<span class="en">Chassis number 1</span> |
| 67 | `CHASSISNUM2`<span class="ty">varchar(51)?</span> | Şasi numarası 2<span class="en">Chassis number 2</span> |
| 68 | `CHASSISNUM3`<span class="ty">varchar(51)?</span> | Şasi numarası 3<span class="en">Chassis number 3</span> |
| 69 | `RESPONSECODE`<span class="ty">smallint?</span> | Yanıt kodu<span class="en">Response code</span> |
| 70 | `RESPONSESTATUS`<span class="ty">smallint?</span> | Yanıt durumu<span class="en">Response status</span> |
| 71 | `STATUSDESC`<span class="ty">varchar(256)?</span> | Durum açıklaması<span class="en">Status description</span> |
| 72 | `RESPONSECODEDESP`<span class="ty">smallint?</span> | E-İrsaliye yanıt kodu<span class="en">E-Dispatch response code</span> |
| 73 | `RESPONSESTATUSDESP`<span class="ty">smallint?</span> | E-İrsaliye yanıt durumu<span class="en">E-Dispatch response status</span> |
| 74 | `STATUSDESCDESP`<span class="ty">varchar(256)?</span> | E-İrsaliye durum açıklaması<span class="en">E-Dispatch status description</span> |
| 75 | `ORDFCREF`<span class="ty">int?</span> |  |
| 76 | `CHAINDELIVERY`<span class="ty">smallint?</span> |  |
| 77 | `SELLERCLIENTREF`<span class="ty">int?</span> |  |
| 78 | `TAXNRTOPAY`<span class="ty">varchar(16)?</span> |  |
| 79 | `TELCODE`<span class="ty">varchar(9)?</span> | Telefon alan kodu<span class="en">Phone area code</span> |
| 80 | `TELNR`<span class="ty">varchar(51)?</span> | Telefon numarası<span class="en">Phone number</span> |
| 81 | `ENRGPLATENUM`<span class="ty">varchar(31)?</span> | Şarj hizmeti araç plaka numarası<span class="en">Charged vehicle plate number</span> |
| 82 | `ENRGCARID`<span class="ty">varchar(18)?</span> | Şarj hizmeti araç kimlik numarası<span class="en">Charged vehicle identification number</span> |
| 83 | `CHRGBEGDATE`<span class="ty">datetime?</span> | Şarj başlangıç tarihi<span class="en">Charging start date</span> |
| 84 | `CHRGBEGTIME`<span class="ty">int?</span> | Şarj başlangıç saati<span class="en">Charging start time</span> |
| 85 | `CHRGENDDATE`<span class="ty">datetime?</span> | Şarj bitiş tarihi<span class="en">Charging end date</span> |
| 86 | `CHRGENDTIME`<span class="ty">int?</span> | Şarj bitiş saati<span class="en">Charging end time</span> |
| 87 | `ESURAPORID`<span class="ty">varchar(37)?</span> |  |
| 88 | `ESURAPORIDDATE`<span class="ty">datetime?</span> |  |
| 89 | `BUYERCLIENTREF`<span class="ty">int?</span> | Alıcı cari hesap referansı<span class="en">Buyer account reference</span> |
| 90 | `ISFOREIGNPLATE`<span class="ty">smallint?</span> | Yabancı plaka<span class="en">Foreign plate</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EINVOICEDET_I1 | evet | `LOGICALREF` |
| I021_06_EINVOICEDET_I2 |  | `INVOICEREF` |
| I021_06_EINVOICEDET_I3 |  | `STFREF` |
| I021_06_EINVOICEDET_I4 |  | `ORDFCREF` |
