---
hide:
  - navigation
---

# L_CAPIWHOUSE

<p class="lede">Ambar tanımları<span class="en">Warehouse definitions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIWHOUSE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>34</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `NR`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 4 | `NAME`<span class="ty">varchar(51)?</span> | Ambar adı<span class="en">Warehouse name</span> |
| 5 | `DIVISNR`<span class="ty">smallint?</span> | Bağlı olduğu işyeri numarası<span class="en">Number of the division it belongs to</span> |
| 6 | `FACTNR`<span class="ty">smallint?</span> | Bağlı olduğu fabrika numarası<span class="en">Number of the factory it belongs to</span> |
| 7 | `COSTGRP`<span class="ty">smallint?</span> | Maliyet grubu<span class="en">Cost group</span> |
| 8 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 9 | `USEREXT`<span class="ty">int?</span> |  |
| 10 | `MODDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 11 | `MODTIME`<span class="ty">int?</span> | Son değişiklik zamanı<span class="en">Last modification time</span> |
| 12 | `VIRTUALINVEN`<span class="ty">smallint?</span> |  |
| 13 | `LONGITUDE`<span class="ty">varchar(41)?</span> | Boylam<span class="en">Longitude</span> |
| 14 | `LATITUTE`<span class="ty">varchar(41)?</span> | Enlem<span class="en">Latitude</span> |
| 15 | `TELCODES2`<span class="ty">varchar(9)?</span> | Telefon alan kodu 2<span class="en">Phone area code 2</span> |
| 16 | `TELNRS1`<span class="ty">varchar(51)?</span> | Telefon numarası 1<span class="en">Phone number 1</span> |
| 17 | `COUNTRY`<span class="ty">varchar(21)?</span> | Ülke<span class="en">Country</span> |
| 18 | `TELCODES1`<span class="ty">varchar(9)?</span> | Telefon alan kodu 1<span class="en">Phone area code 1</span> |
| 19 | `TELEXTNUMS2`<span class="ty">varchar(9)?</span> | Telefon dahili numarası 2<span class="en">Phone extension 2</span> |
| 20 | `EMAILADDR`<span class="ty">varchar(251)?</span> | E-posta adresi<span class="en">E-mail address</span> |
| 21 | `TELNRS2`<span class="ty">varchar(51)?</span> | Telefon numarası 2<span class="en">Phone number 2</span> |
| 22 | `TELEXTNUMS1`<span class="ty">varchar(9)?</span> | Telefon dahili numarası 1<span class="en">Phone extension 1</span> |
| 23 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 24 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 25 | `TOWN`<span class="ty">varchar(51)?</span> | İlçe<span class="en">Town</span> |
| 26 | `ADDR1`<span class="ty">varchar(201)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 27 | `ADDR2`<span class="ty">varchar(201)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 28 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 29 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 30 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 31 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt<span class="en">District</span> |
| 32 | `SHPAGNCOD`<span class="ty">varchar(13)?</span> | Taşıyıcı kodu<span class="en">Shipping agent code</span> |
| 33 | `POSTCODE`<span class="ty">varchar(11)?</span> | Posta kodu<span class="en">Postal code</span> |
| 34 | `AREACODE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIWHOUSE_I1 | evet | `LOGICALREF` |
| CAPIWHOUSE_I2 | evet | `FIRMNR`, `NR` · INCLUDE `VIRTUALINVEN`, `COSTGRP` |
| CAPIWHOUSE_I3 |  | `FIRMNR`, `NAME` |
| CAPIWHOUSE_I4 |  | `VIRTUALINVEN`, `NR` |
