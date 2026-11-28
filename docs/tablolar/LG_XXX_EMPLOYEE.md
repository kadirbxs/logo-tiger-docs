---
hide:
  - navigation
---

# EMPLOYEE

<p class="lede">Çalışanlar<span class="en">Employees</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_EMPLOYEE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>54</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Çalışan kodu<span class="en">Employee code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Çalışan açıklaması<span class="en">Employee description</span> |
| 4 | `FACTORYDIVNR`<span class="ty">smallint?</span> | Fabrika işyeri<span class="en">Plant division</span> |
| 5 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 6 | `CALENDARREF`<span class="ty">int?</span> | Takvim referansı<span class="en">Calendar reference</span> |
| 7 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 8 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 9 | `PERSCARDREF`<span class="ty">int?</span> | Çalışan kartı referansı (İK)<span class="en">Personnel card reference (HR)</span> |
| 10 | `APPROVED`<span class="ty">smallint?</span> | Onay bilgisi<span class="en">Approval info</span> |
| 11 | `OPERATIONTIME`<span class="ty">float?</span> | Günlük çalışma saati<span class="en">Daily work hour</span> |
| 12 | `HOURLYSTDCOST`<span class="ty">float?</span> | Saatlik maliyet<span class="en">Hourly cost</span> |
| 13 | `HOURLYSTDRPCOST`<span class="ty">float?</span> | Saatlik maliyet (RD)<span class="en">Hourly cost reporting currency</span> |
| 14 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 15 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 16 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 17 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 18 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 19 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 20 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 21 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 22 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 23 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 24 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 25 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 26 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 27 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 28 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 29 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 30 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 31 | `IMAGEINC`<span class="ty">smallint?</span> | Resim içeriyor<span class="en">Contains image</span> |
| 32 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 33 | `SHFTGRPREF`<span class="ty">int?</span> | Vardiya tarafından kullanılan çalışan grubu referansı<span class="en">Employee group reference used by shift</span> |
| 34 | `EMPNAME`<span class="ty">varchar(51)?</span> | Çalışan adı<span class="en">Employee first name</span> |
| 35 | `EMPSURNAME`<span class="ty">varchar(51)?</span> | Çalışan soyadı<span class="en">Employee surname</span> |
| 36 | `TCKNO`<span class="ty">varchar(16)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |
| 37 | `BIRTHDATE`<span class="ty">datetime?</span> | Doğum tarihi<span class="en">Date of birth</span> |
| 38 | `BLOODGRP`<span class="ty">varchar(9)?</span> | Kan grubu<span class="en">Blood group</span> |
| 39 | `REGISTERCODE`<span class="ty">varchar(17)?</span> | Sicil numarası<span class="en">Registration number</span> |
| 40 | `SOCIALSECNO`<span class="ty">varchar(21)?</span> | Sosyal güvenlik numarası<span class="en">Social security number</span> |
| 41 | `ADDR1`<span class="ty">varchar(51)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 42 | `ADDR2`<span class="ty">varchar(51)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 43 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt<span class="en">District</span> |
| 44 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 45 | `TOWN`<span class="ty">varchar(51)?</span> | İlçe<span class="en">Town</span> |
| 46 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 47 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 48 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 49 | `COUNTRY`<span class="ty">varchar(41)?</span> | Ülke<span class="en">Country</span> |
| 50 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 51 | `TELNRS1`<span class="ty">varchar(16)?</span> | Telefon numarası 1<span class="en">Phone number 1</span> |
| 52 | `TELNRS2`<span class="ty">varchar(16)?</span> | Telefon numarası 2<span class="en">Phone number 2</span> |
| 53 | `EMAILADDR`<span class="ty">varchar(251)?</span> | E-posta adresi<span class="en">E-mail address</span> |
| 54 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `SHFTGRPREF` | [EMPGROUP](LG_XXX_EMPGROUP.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_EMPLOYEE_I1 | evet | `LOGICALREF` |
| I021_EMPLOYEE_I2 | evet | `CODE` |
| I021_EMPLOYEE_I3 |  | `NAME` |
| I021_EMPLOYEE_I4 | evet | `ACTIVE`, `CODE` |
| I021_EMPLOYEE_I5 |  | `ACTIVE`, `NAME` |
