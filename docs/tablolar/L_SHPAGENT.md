---
hide:
  - navigation
---

# L_SHPAGENT

<p class="lede">Taşıyıcı firmalar<span class="en">Shipping agents</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_SHPAGENT</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>28</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(13)?</span> | Kod<span class="en">Code</span> |
| 3 | `TITLE`<span class="ty">varchar(51)?</span> | Unvan<span class="en">Title</span> |
| 4 | `EMAIL`<span class="ty">varchar(41)?</span> | E-posta adresi<span class="en">E-mail address</span> |
| 5 | `WEBADDR`<span class="ty">varchar(81)?</span> | Web adresi<span class="en">Web address</span> |
| 6 | `TRACKINGFORM`<span class="ty">varchar(201)?</span> |  |
| 7 | `ADDR1`<span class="ty">varchar(51)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 8 | `ADDR2`<span class="ty">varchar(51)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 9 | `CITY`<span class="ty">varchar(41)?</span> | Şehir<span class="en">City</span> |
| 10 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 11 | `COUNTRY`<span class="ty">varchar(41)?</span> | Ülke<span class="en">Country</span> |
| 12 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 13 | `TOWN`<span class="ty">varchar(51)?</span> | İlçe<span class="en">Town</span> |
| 14 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 15 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt<span class="en">District</span> |
| 16 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 17 | `POSTCODE`<span class="ty">varchar(21)?</span> | Posta kodu<span class="en">Postal code</span> |
| 18 | `TELNRS1`<span class="ty">varchar(16)?</span> | Telefon numarası 1<span class="en">Phone number 1</span> |
| 19 | `TELNRS2`<span class="ty">varchar(16)?</span> | Telefon numarası 2<span class="en">Phone number 2</span> |
| 20 | `FAXNR`<span class="ty">varchar(16)?</span> | Faks numarası<span class="en">Fax number</span> |
| 21 | `INCHARGE`<span class="ty">varchar(21)?</span> | İlgili kişi<span class="en">Contact person</span> |
| 22 | `CLANGUAGE`<span class="ty">smallint?</span> | Dil<span class="en">Language</span> |
| 23 | `FIRMTYPE`<span class="ty">smallint?</span> |  |
| 24 | `TAXNR`<span class="ty">varchar(21)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 25 | `TCNO`<span class="ty">varchar(21)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |
| 26 | `DEFINITION_`<span class="ty">varchar(201)?</span> | Açıklama<span class="en">Description</span> |
| 27 | `NAME`<span class="ty">varchar(31)?</span> | Adı<span class="en">Name</span> |
| 28 | `SURNAME`<span class="ty">varchar(31)?</span> | Soyadı<span class="en">Surname</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| SHPAGENT_I1 | evet | `LOGICALREF` |
| SHPAGENT_I2 | evet | `CODE` |
