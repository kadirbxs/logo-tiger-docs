---
hide:
  - navigation
---

# EARCHIVEDET

<p class="lede">e-Arşiv fatura detayları<span class="en">e-Archive invoice details</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EARCHIVEDET</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>75</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INVOICEREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoice reference</span> |
| 3 | `INSTALLMENTNUMBER`<span class="ty">varchar(51)?</span> | Taksit sayısı<span class="en">Number of installments</span> |
| 4 | `EARCHIVESTATUS`<span class="ty">smallint?</span> | E-Arşiv durumu<span class="en">E-Archive status</span> |
| 5 | `SENDMOD`<span class="ty">smallint?</span> | Gönderim şekli<span class="en">Sending method</span> |
| 6 | `INTSALESADDR`<span class="ty">varchar(101)?</span> | İnternet satışı web adresi<span class="en">Internet sale web address</span> |
| 7 | `INTPAYMENTDESC`<span class="ty">varchar(51)?</span> | İnternet satışı ödeme açıklaması<span class="en">Internet sale payment description</span> |
| 8 | `INTPAYMENTTYPE`<span class="ty">smallint?</span> | İnternet satışı ödeme şekli<span class="en">Internet sale payment method</span> |
| 9 | `INTPAYMENTAGENT`<span class="ty">varchar(51)?</span> | İnternet satışı ödeme aracısı<span class="en">Internet sale payment agent</span> |
| 10 | `INTPAYMENTDATE`<span class="ty">int?</span> | İnternet satışı ödeme tarihi<span class="en">Internet sale payment date</span> |
| 11 | `OCKSERIALNUMBER`<span class="ty">varchar(51)?</span> | ÖKC seri (sicil) numarası<span class="en">Cash register (ÖKC) serial number</span> |
| 12 | `OCKZNUMBER`<span class="ty">varchar(51)?</span> | ÖKC Z raporu numarası<span class="en">Cash register (ÖKC) Z report number</span> |
| 13 | `OCKFICHENUMBER`<span class="ty">varchar(51)?</span> | ÖKC fiş numarası<span class="en">Cash register (ÖKC) receipt number</span> |
| 14 | `OCKFICHEDATE`<span class="ty">int?</span> | ÖKC fiş tarihi<span class="en">Cash register (ÖKC) receipt date</span> |
| 15 | `STFREF`<span class="ty">int?</span> | Malzeme fişi referansı<span class="en">Item slip reference</span> |
| 16 | `ISCOMP`<span class="ty">smallint?</span> |  |
| 17 | `TAXNR`<span class="ty">varchar(16)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 18 | `TCKNO`<span class="ty">varchar(16)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |
| 19 | `NAME`<span class="ty">varchar(31)?</span> | Adı<span class="en">Name</span> |
| 20 | `SURNAME`<span class="ty">varchar(31)?</span> | Soyadı<span class="en">Surname</span> |
| 21 | `DEFINITION_`<span class="ty">varchar(201)?</span> | Unvan<span class="en">Title</span> |
| 22 | `ADDR1`<span class="ty">varchar(201)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 23 | `ADDR2`<span class="ty">varchar(201)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 24 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 25 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 26 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 27 | `COUNTRY`<span class="ty">varchar(41)?</span> | Ülke<span class="en">Country</span> |
| 28 | `POSTCODE`<span class="ty">varchar(11)?</span> | Posta kodu<span class="en">Postal code</span> |
| 29 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 30 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt<span class="en">District</span> |
| 31 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 32 | `TOWN`<span class="ty">varchar(51)?</span> | İlçe<span class="en">Town</span> |
| 33 | `EMAILADDR`<span class="ty">varchar(251)?</span> | E-posta adresi<span class="en">E-mail address</span> |
| 34 | `ISPERCURR`<span class="ty">smallint?</span> |  |
| 35 | `INSTEADOFDESP`<span class="ty">smallint?</span> | İrsaliye yerine geçer<span class="en">Replaces dispatch note</span> |
| 36 | `TAXOFFICE`<span class="ty">varchar(31)?</span> | Vergi dairesi<span class="en">Tax office</span> |
| 37 | `TELCODES1`<span class="ty">varchar(9)?</span> | Telefon alan kodu 1<span class="en">Phone area code 1</span> |
| 38 | `TELCODES2`<span class="ty">varchar(9)?</span> | Telefon alan kodu 2<span class="en">Phone area code 2</span> |
| 39 | `TELNRS1`<span class="ty">varchar(51)?</span> | Telefon numarası 1<span class="en">Phone number 1</span> |
| 40 | `TELNRS2`<span class="ty">varchar(51)?</span> | Telefon numarası 2<span class="en">Phone number 2</span> |
| 41 | `OLDEARCHIVESTATUS`<span class="ty">smallint?</span> | Önceki e-Arşiv durumu<span class="en">Previous e-Archive status</span> |
| 42 | `DRIVERNAME1`<span class="ty">varchar(31)?</span> | Sürücü adı 1<span class="en">Driver first name 1</span> |
| 43 | `DRIVERNAME2`<span class="ty">varchar(31)?</span> | Sürücü adı 2<span class="en">Driver first name 2</span> |
| 44 | `DRIVERNAME3`<span class="ty">varchar(31)?</span> | Sürücü adı 3<span class="en">Driver first name 3</span> |
| 45 | `DRIVERSURNAME1`<span class="ty">varchar(31)?</span> | Sürücü soyadı 1<span class="en">Driver surname 1</span> |
| 46 | `DRIVERSURNAME2`<span class="ty">varchar(31)?</span> | Sürücü soyadı 2<span class="en">Driver surname 2</span> |
| 47 | `DRIVERSURNAME3`<span class="ty">varchar(31)?</span> | Sürücü soyadı 3<span class="en">Driver surname 3</span> |
| 48 | `DRIVERTCKNO1`<span class="ty">varchar(16)?</span> | Sürücü T.C. kimlik numarası 1<span class="en">Driver turkish ID number 1</span> |
| 49 | `DRIVERTCKNO2`<span class="ty">varchar(16)?</span> | Sürücü T.C. kimlik numarası 2<span class="en">Driver turkish ID number 2</span> |
| 50 | `DRIVERTCKNO3`<span class="ty">varchar(16)?</span> | Sürücü T.C. kimlik numarası 3<span class="en">Driver turkish ID number 3</span> |
| 51 | `PLATENUM1`<span class="ty">varchar(31)?</span> | Plaka 1<span class="en">Plate number 1</span> |
| 52 | `PLATENUM2`<span class="ty">varchar(31)?</span> | Plaka 2<span class="en">Plate number 2</span> |
| 53 | `PLATENUM3`<span class="ty">varchar(31)?</span> | Plaka 3<span class="en">Plate number 3</span> |
| 54 | `CHASSISNUM1`<span class="ty">varchar(51)?</span> | Şasi numarası 1<span class="en">Chassis number 1</span> |
| 55 | `CHASSISNUM2`<span class="ty">varchar(51)?</span> | Şasi numarası 2<span class="en">Chassis number 2</span> |
| 56 | `CHASSISNUM3`<span class="ty">varchar(51)?</span> | Şasi numarası 3<span class="en">Chassis number 3</span> |
| 57 | `RESPONSECODE`<span class="ty">smallint?</span> | Yanıt kodu<span class="en">Response code</span> |
| 58 | `RESPONSESTATUS`<span class="ty">smallint?</span> | Yanıt durumu<span class="en">Response status</span> |
| 59 | `STATUSDESC`<span class="ty">varchar(256)?</span> | Durum açıklaması<span class="en">Status description</span> |
| 60 | `ORDFCREF`<span class="ty">int?</span> |  |
| 61 | `CHAINDELIVERY`<span class="ty">smallint?</span> |  |
| 62 | `SELLERCLIENTREF`<span class="ty">int?</span> |  |
| 63 | `RESPONSECODEDESP`<span class="ty">smallint?</span> | E-İrsaliye yanıt kodu<span class="en">E-Dispatch response code</span> |
| 64 | `RESPONSESTATUSDESP`<span class="ty">smallint?</span> | E-İrsaliye yanıt durumu<span class="en">E-Dispatch response status</span> |
| 65 | `STATUSDESCDESP`<span class="ty">varchar(256)?</span> | E-İrsaliye durum açıklaması<span class="en">E-Dispatch status description</span> |
| 66 | `ENRGPLATENUM`<span class="ty">varchar(31)?</span> | Şarj hizmeti araç plaka numarası<span class="en">Charged vehicle plate number</span> |
| 67 | `ENRGCARID`<span class="ty">varchar(18)?</span> | Şarj hizmeti araç kimlik numarası<span class="en">Charged vehicle identification number</span> |
| 68 | `CHRGBEGDATE`<span class="ty">datetime?</span> | Şarj başlangıç tarihi<span class="en">Charging start date</span> |
| 69 | `CHRGBEGTIME`<span class="ty">int?</span> | Şarj başlangıç saati<span class="en">Charging start time</span> |
| 70 | `CHRGENDDATE`<span class="ty">datetime?</span> | Şarj bitiş tarihi<span class="en">Charging end date</span> |
| 71 | `CHRGENDTIME`<span class="ty">int?</span> | Şarj bitiş saati<span class="en">Charging end time</span> |
| 72 | `ESURAPORID`<span class="ty">varchar(37)?</span> |  |
| 73 | `ESURAPORIDDATE`<span class="ty">datetime?</span> |  |
| 74 | `BUYERCLIENTREF`<span class="ty">int?</span> | Alıcı cari hesap referansı<span class="en">Buyer account reference</span> |
| 75 | `ISFOREIGNPLATE`<span class="ty">smallint?</span> | Yabancı plaka<span class="en">Foreign plate</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EARCHIVEDET_I1 | evet | `LOGICALREF` |
| I021_06_EARCHIVEDET_I2 |  | `INVOICEREF` |
| I021_06_EARCHIVEDET_I3 |  | `STFREF` |
| I021_06_EARCHIVEDET_I4 |  | `ORDFCREF` |
