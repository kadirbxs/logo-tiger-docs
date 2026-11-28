---
hide:
  - navigation
---

# SHIPINFO

<p class="lede">Sevkiyat adresleri<span class="en">Shipping addresses</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SHIPINFO</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>65</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Customer/vendor account reference</span> |
| 3 | `CODE`<span class="ty">varchar(25)?</span> | Sevkiyat adresi kodu<span class="en">Shipping address code</span> |
| 4 | `NAME`<span class="ty">varchar(201)?</span> | Sevkiyat adresi açıklaması<span class="en">Shipping address description</span> |
| 5 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 6 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 7 | `ADDR1`<span class="ty">varchar(201)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 8 | `ADDR2`<span class="ty">varchar(201)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 9 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 10 | `COUNTRY`<span class="ty">varchar(41)?</span> | Ülke<span class="en">Country</span> |
| 11 | `POSTCODE`<span class="ty">varchar(11)?</span> | Posta kodu<span class="en">Zip code</span> |
| 12 | `TELNRS1`<span class="ty">varchar(16)?</span> | Telefon numarası 1<span class="en">Phone number 1</span> |
| 13 | `TELNRS2`<span class="ty">varchar(16)?</span> | Telefon numarası 2<span class="en">Phone number 2</span> |
| 14 | `FAXNR`<span class="ty">varchar(16)?</span> | Faks numarası<span class="en">Fax number</span> |
| 15 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 16 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 17 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 18 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 19 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 20 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 21 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 22 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 23 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 24 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 25 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 26 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 27 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 28 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 29 | `VATNR`<span class="ty">varchar(33)?</span> | KDV numarası<span class="en">VAT number</span> |
| 30 | `TAXNR`<span class="ty">varchar(16)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 31 | `TAXOFFICE`<span class="ty">varchar(16)?</span> | Vergi dairesi<span class="en">Tax office</span> |
| 32 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 33 | `TOWN`<span class="ty">varchar(51)?</span> | İlçe<span class="en">Town</span> |
| 34 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 35 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt<span class="en">District</span> |
| 36 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 37 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 38 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 39 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 40 | `EMAILADDR`<span class="ty">varchar(251)?</span> | E-posta adresi<span class="en">E-mail address</span> |
| 41 | `INCHANGE`<span class="ty">varchar(51)?</span> | İlgili kişi<span class="en">Contact person</span> |
| 42 | `TELCODES1`<span class="ty">varchar(9)?</span> | Telefon alan kodu 1<span class="en">Phone area code 1</span> |
| 43 | `TELCODES2`<span class="ty">varchar(9)?</span> | Telefon alan kodu 2<span class="en">Phone area code 2</span> |
| 44 | `FAXCODE`<span class="ty">varchar(9)?</span> | Faks alan kodu<span class="en">Fax area code</span> |
| 45 | `LONGITUDE`<span class="ty">varchar(41)?</span> | Boylam<span class="en">Longitude</span> |
| 46 | `LATITUTE`<span class="ty">varchar(41)?</span> | Enlem<span class="en">Latitude</span> |
| 47 | `CITYID`<span class="ty">varchar(9)?</span> |  |
| 48 | `TOWNID`<span class="ty">varchar(18)?</span> |  |
| 49 | `SHIPBEGTIME1`<span class="ty">int?</span> | Sevkiyat başlangıç saati 1<span class="en">Shipment start time 1</span> |
| 50 | `SHIPBEGTIME2`<span class="ty">int?</span> | Sevkiyat başlangıç saati 2<span class="en">Shipment start time 2</span> |
| 51 | `SHIPBEGTIME3`<span class="ty">int?</span> | Sevkiyat başlangıç saati 3<span class="en">Shipment start time 3</span> |
| 52 | `SHIPENDTIME1`<span class="ty">int?</span> | Sevkiyat bitiş saati 1<span class="en">Shipment end time 1</span> |
| 53 | `SHIPENDTIME2`<span class="ty">int?</span> | Sevkiyat bitiş saati 2<span class="en">Shipment end time 2</span> |
| 54 | `SHIPENDTIME3`<span class="ty">int?</span> | Sevkiyat bitiş saati 3<span class="en">Shipment end time 3</span> |
| 55 | `POSTLABELCODE`<span class="ty">varchar(101)?</span> | Posta kutusu etiketi<span class="en">Mailbox label</span> |
| 56 | `SENDERLABELCODE`<span class="ty">varchar(101)?</span> | Gönderici birim etiketi<span class="en">Sender unit label</span> |
| 57 | `TITLE`<span class="ty">varchar(201)?</span> | Unvan<span class="en">Title</span> |
| 58 | `DEFAULTFLG`<span class="ty">smallint?</span> | Varsayılan<span class="en">Default</span> |
| 59 | `TCKNO`<span class="ty">varchar(16)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |
| 60 | `SNAME`<span class="ty">varchar(31)?</span> | Ad (şahıs)<span class="en">First name (individual)</span> |
| 61 | `SSURNAME`<span class="ty">varchar(31)?</span> | Soyad (şahıs)<span class="en">Last name (individual)</span> |
| 62 | `POSTCODELEDESP`<span class="ty">varchar(101)?</span> | E-İrsaliye posta kutusu etiketi<span class="en">E-Despatch mailbox label</span> |
| 63 | `SENDERCODELEDESP`<span class="ty">varchar(101)?</span> | E-İrsaliye gönderici birim etiketi<span class="en">E-Despatch sender unit label</span> |
| 64 | `ISPERSCOMP`<span class="ty">smallint?</span> | Şahıs şirketi<span class="en">Sole proprietorship</span> |
| 65 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SHIPINFO_I1 | evet | `LOGICALREF` |
| I021_SHIPINFO_I2 | evet | `CLIENTREF`, `CODE` |
| I021_SHIPINFO_I3 |  | `CLIENTREF`, `NAME` |
| I021_SHIPINFO_I4 | evet | `CLIENTREF`, `ACTIVE`, `CODE` |
| I021_SHIPINFO_I5 |  | `CLIENTREF`, `ACTIVE`, `NAME` |
