---
hide:
  - navigation
---

# ETRADESMANINVDET

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ETRADESMANINVDET</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>26</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 3 | `ETRADSTATUS`<span class="ty">smallint?</span> |  |
| 4 | `GRPCODE`<span class="ty">smallint?</span> |  |
| 5 | `SENDMOD`<span class="ty">smallint?</span> | Gönderim şekli<span class="en">Sending method</span> |
| 6 | `TAXNR`<span class="ty">varchar(16)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 7 | `TCKNO`<span class="ty">varchar(16)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |
| 8 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 9 | `SURNAME`<span class="ty">varchar(51)?</span> | Soyadı<span class="en">Surname</span> |
| 10 | `DEFINITION_`<span class="ty">varchar(201)?</span> | Unvan<span class="en">Title</span> |
| 11 | `ADDR1`<span class="ty">varchar(201)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 12 | `ADDR2`<span class="ty">varchar(201)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 13 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 14 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 15 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 16 | `COUNTRY`<span class="ty">varchar(41)?</span> | Ülke<span class="en">Country</span> |
| 17 | `POSTCODE`<span class="ty">varchar(11)?</span> | Posta kodu<span class="en">Postal code</span> |
| 18 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 19 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt<span class="en">District</span> |
| 20 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 21 | `TOWN`<span class="ty">varchar(51)?</span> | İlçe<span class="en">Town</span> |
| 22 | `EMAILADDR`<span class="ty">varchar(251)?</span> | E-posta adresi<span class="en">E-mail address</span> |
| 23 | `ISCOMP`<span class="ty">smallint?</span> |  |
| 24 | `RESPONSECODE`<span class="ty">smallint?</span> | Yanıt kodu<span class="en">Response code</span> |
| 25 | `RESPONSESTATUS`<span class="ty">smallint?</span> | Yanıt durumu<span class="en">Response status</span> |
| 26 | `STATUSDESC`<span class="ty">varchar(256)?</span> | Durum açıklaması<span class="en">Status description</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ETRADESMANINVDET_I1 | evet | `LOGICALREF` |
| I021_06_ETRADESMANINVDET_I2 |  | `FICHEREF` |
