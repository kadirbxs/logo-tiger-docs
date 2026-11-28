---
hide:
  - navigation
---

# L_CAPIESHOP

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIESHOP</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>83</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 3 | `FRMNAME`<span class="ty">varchar(61)?</span> | Firma adı<span class="en">Company name</span> |
| 4 | `ESHOPCODE`<span class="ty">varchar(31)?</span> | E-Mağaza kodu<span class="en">E-Shop code</span> |
| 5 | `USERNAME`<span class="ty">varchar(21)?</span> | Kullanıcı adı<span class="en">User name</span> |
| 6 | `PASSWORD`<span class="ty">varchar(32)?</span> | Şifre<span class="en">Password</span> |
| 7 | `FOUNDDATE`<span class="ty">smallint?</span> | Kuruluş tarihi<span class="en">Foundation date</span> |
| 8 | `ADR1`<span class="ty">varchar(251)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 9 | `ADR2`<span class="ty">varchar(251)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 10 | `ZIPCODE`<span class="ty">varchar(11)?</span> | Posta kodu<span class="en">Postal code</span> |
| 11 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 12 | `COUNTRY`<span class="ty">varchar(21)?</span> | Ülke<span class="en">Country</span> |
| 13 | `COUNTRYCODE`<span class="ty">varchar(5)?</span> | Ülke kodu<span class="en">Country code</span> |
| 14 | `PHONE`<span class="ty">varchar(16)?</span> | Telefon<span class="en">Phone</span> |
| 15 | `FAX`<span class="ty">varchar(16)?</span> | Faks numarası<span class="en">Fax number</span> |
| 16 | `WEBADR`<span class="ty">varchar(41)?</span> | Web adresi<span class="en">Web address</span> |
| 17 | `EMAILADR`<span class="ty">varchar(31)?</span> | E-posta adresi<span class="en">E-mail address</span> |
| 18 | `AUTHNAME`<span class="ty">varchar(51)?</span> | Yetkili adı<span class="en">Contact person first name</span> |
| 19 | `AUTHSNAME`<span class="ty">varchar(51)?</span> | Yetkili soyadı<span class="en">Contact person last name</span> |
| 20 | `AUTHPHONE`<span class="ty">varchar(16)?</span> | Yetkili telefon numarası<span class="en">Contact person phone number</span> |
| 21 | `AUTHMPHONE`<span class="ty">varchar(16)?</span> | Yetkili cep telefonu<span class="en">Contact person mobile phone</span> |
| 22 | `MISSION`<span class="ty">varchar(51)?</span> |  |
| 23 | `AUTHEMAIL`<span class="ty">varchar(31)?</span> | Yetkili e-posta adresi<span class="en">Contact person e-mail address</span> |
| 24 | `MARK`<span class="ty">varchar(101)?</span> |  |
| 25 | `WORKERCNT`<span class="ty">int?</span> |  |
| 26 | `CAPACITY`<span class="ty">float?</span> |  |
| 27 | `EXPTOT`<span class="ty">float?</span> |  |
| 28 | `MEXPMARK`<span class="ty">varchar(101)?</span> |  |
| 29 | `QUALITYDOC`<span class="ty">varchar(51)?</span> |  |
| 30 | `SENDSAMPLE`<span class="ty">smallint?</span> |  |
| 31 | `SENDCOLLECT`<span class="ty">smallint?</span> |  |
| 32 | `SECTORS1`<span class="ty">smallint?</span> |  |
| 33 | `SECTORS2`<span class="ty">smallint?</span> |  |
| 34 | `SECTORS3`<span class="ty">smallint?</span> |  |
| 35 | `SECTORS4`<span class="ty">smallint?</span> |  |
| 36 | `SECTORS5`<span class="ty">smallint?</span> |  |
| 37 | `SECTORS6`<span class="ty">smallint?</span> |  |
| 38 | `SECTORS7`<span class="ty">smallint?</span> |  |
| 39 | `SECTORS8`<span class="ty">smallint?</span> |  |
| 40 | `SECTORS9`<span class="ty">smallint?</span> |  |
| 41 | `SECTORS10`<span class="ty">smallint?</span> |  |
| 42 | `SECTORS11`<span class="ty">smallint?</span> |  |
| 43 | `SECTORS12`<span class="ty">smallint?</span> |  |
| 44 | `SECTORS13`<span class="ty">smallint?</span> |  |
| 45 | `SECTORS14`<span class="ty">smallint?</span> |  |
| 46 | `SECTORS15`<span class="ty">smallint?</span> |  |
| 47 | `SECTORS16`<span class="ty">smallint?</span> |  |
| 48 | `SECTORS17`<span class="ty">smallint?</span> |  |
| 49 | `SECTORS18`<span class="ty">smallint?</span> |  |
| 50 | `SECTORS19`<span class="ty">smallint?</span> |  |
| 51 | `SECTORS20`<span class="ty">smallint?</span> |  |
| 52 | `SECTORS21`<span class="ty">smallint?</span> |  |
| 53 | `SECTORS22`<span class="ty">smallint?</span> |  |
| 54 | `SECTORS23`<span class="ty">smallint?</span> |  |
| 55 | `SECTORS24`<span class="ty">smallint?</span> |  |
| 56 | `SECTORS25`<span class="ty">smallint?</span> |  |
| 57 | `SECTORS26`<span class="ty">smallint?</span> |  |
| 58 | `SECTORS27`<span class="ty">smallint?</span> |  |
| 59 | `SECTORS28`<span class="ty">smallint?</span> |  |
| 60 | `SECTORS29`<span class="ty">smallint?</span> |  |
| 61 | `SECTORS30`<span class="ty">smallint?</span> |  |
| 62 | `SECTORS31`<span class="ty">smallint?</span> |  |
| 63 | `SECTORS32`<span class="ty">smallint?</span> |  |
| 64 | `SECTORS33`<span class="ty">smallint?</span> |  |
| 65 | `SECTORS34`<span class="ty">smallint?</span> |  |
| 66 | `SECTORS35`<span class="ty">smallint?</span> |  |
| 67 | `SECTORS36`<span class="ty">smallint?</span> |  |
| 68 | `SECTORS37`<span class="ty">smallint?</span> |  |
| 69 | `SECTORS38`<span class="ty">smallint?</span> |  |
| 70 | `SECTORS39`<span class="ty">smallint?</span> |  |
| 71 | `SECTORS40`<span class="ty">smallint?</span> |  |
| 72 | `SECTORS41`<span class="ty">smallint?</span> |  |
| 73 | `SECTORS42`<span class="ty">smallint?</span> |  |
| 74 | `SECTORS43`<span class="ty">smallint?</span> |  |
| 75 | `SECTORS44`<span class="ty">smallint?</span> |  |
| 76 | `SECTORS45`<span class="ty">smallint?</span> |  |
| 77 | `SECTORS46`<span class="ty">smallint?</span> |  |
| 78 | `SECTORS47`<span class="ty">smallint?</span> |  |
| 79 | `SECTORS48`<span class="ty">smallint?</span> |  |
| 80 | `SECTORS49`<span class="ty">smallint?</span> |  |
| 81 | `SECTORS50`<span class="ty">smallint?</span> |  |
| 82 | `TEXTINCTR`<span class="ty">smallint?</span> | Türkçe ek açıklama (metin) var<span class="en">Has attached turkish text</span> |
| 83 | `TEXTINCENG`<span class="ty">smallint?</span> | İngilizce ek açıklama (metin) var<span class="en">Has attached english text</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIESHOP_I1 | evet | `LOGICALREF` |
| CAPIESHOP_I2 | evet | `NR` |
