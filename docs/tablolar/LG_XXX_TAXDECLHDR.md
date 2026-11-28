---
hide:
  - navigation
---

# TAXDECLHDR

<p class="lede">Vergi beyannameleri<span class="en">Tax declarations</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_TAXDECLHDR</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>116</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TYP`<span class="ty">smallint?</span> |  |
| 3 | `TAXDECLNO`<span class="ty">varchar(9)?</span> |  |
| 4 | `TAXOFFCODE`<span class="ty">varchar(7)?</span> | Vergi dairesi kodu<span class="en">Tax office code</span> |
| 5 | `PERIODTYP`<span class="ty">smallint?</span> |  |
| 6 | `PERIOD`<span class="ty">smallint?</span> |  |
| 7 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 8 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 9 | `BEGDT`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 10 | `ENDDT`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 11 | `PAYERINF_TAXIDNR`<span class="ty">varchar(12)?</span> |  |
| 12 | `PAYERINF_NAME`<span class="ty">varchar(31)?</span> |  |
| 13 | `PAYERINF_SURNAME`<span class="ty">varchar(31)?</span> |  |
| 14 | `PAYERINF_EMAILADD`<span class="ty">varchar(61)?</span> |  |
| 15 | `PAYERINF_CITYTELCD`<span class="ty">varchar(4)?</span> |  |
| 16 | `PAYERINF_TELNR`<span class="ty">varchar(11)?</span> |  |
| 17 | `PAYERINF_IDENNR`<span class="ty">varchar(12)?</span> |  |
| 18 | `PAYERINF_TRDREGISNR`<span class="ty">varchar(21)?</span> |  |
| 19 | `PAYERINF_BAGKURNR`<span class="ty">varchar(11)?</span> |  |
| 20 | `AGENTINF_TAXIDNR`<span class="ty">varchar(12)?</span> | Beyannameyi düzenleyenin vergi kimlik numarası<span class="en">Declaration preparer tax ID number</span> |
| 21 | `AGENTINF_NAME`<span class="ty">varchar(31)?</span> | Beyannameyi düzenleyenin adı<span class="en">Declaration preparer first name</span> |
| 22 | `AGENTINF_SURNAME`<span class="ty">varchar(31)?</span> | Beyannameyi düzenleyenin soyadı<span class="en">Declaration preparer last name</span> |
| 23 | `AGENTINF_EMAILADD`<span class="ty">varchar(61)?</span> | Beyannameyi düzenleyenin e-posta adresi<span class="en">Declaration preparer e-mail address</span> |
| 24 | `AGENTINF_CITYTELCD`<span class="ty">varchar(4)?</span> | Beyannameyi düzenleyenin telefon alan kodu<span class="en">Declaration preparer phone area code</span> |
| 25 | `AGENTINF_TELNR`<span class="ty">varchar(11)?</span> | Beyannameyi düzenleyenin telefon numarası<span class="en">Declaration preparer phone number</span> |
| 26 | `AGENTINF_IDENNR`<span class="ty">varchar(12)?</span> | Beyannameyi düzenleyenin T.C. kimlik numarası<span class="en">Declaration preparer national ID number</span> |
| 27 | `AGENTINF_TRDREGISNR`<span class="ty">varchar(21)?</span> | Beyannameyi düzenleyenin ticaret sicil numarası<span class="en">Declaration preparer trade register number</span> |
| 28 | `AGENTINF_BAGKURNR`<span class="ty">varchar(11)?</span> | Beyannameyi düzenleyenin Bağ-Kur numarası<span class="en">Declaration preparer Bag-Kur number</span> |
| 29 | `PERINF_TAXIDNR`<span class="ty">varchar(12)?</span> |  |
| 30 | `PERINF_NAME`<span class="ty">varchar(31)?</span> |  |
| 31 | `PERINF_SURNAME`<span class="ty">varchar(31)?</span> |  |
| 32 | `PERINF_EMAILADD`<span class="ty">varchar(61)?</span> |  |
| 33 | `PERINF_CITYTELCD`<span class="ty">varchar(4)?</span> |  |
| 34 | `PERINF_TELNR`<span class="ty">varchar(11)?</span> |  |
| 35 | `PERINF_IDENNR`<span class="ty">varchar(12)?</span> |  |
| 36 | `PERINF_TRDREGISNR`<span class="ty">varchar(21)?</span> |  |
| 37 | `PERINF_BAGKURNR`<span class="ty">varchar(11)?</span> |  |
| 38 | `PREPINF_TAXIDNR`<span class="ty">varchar(12)?</span> | Düzenleyen vergi kimlik numarası<span class="en">Preparer tax ID number</span> |
| 39 | `PREPINF_NAME`<span class="ty">varchar(31)?</span> | Düzenleyen adı<span class="en">Preparer first name</span> |
| 40 | `PREPINF_SURNAME`<span class="ty">varchar(31)?</span> | Düzenleyen soyadı<span class="en">Preparer last name</span> |
| 41 | `PREPINF_EMAILADD`<span class="ty">varchar(61)?</span> | Düzenleyen e-posta adresi<span class="en">Preparer e-mail address</span> |
| 42 | `PREPINF_CITYTELCD`<span class="ty">varchar(4)?</span> | Düzenleyen telefon alan kodu<span class="en">Preparer phone area code</span> |
| 43 | `PREPINF_TELNR`<span class="ty">varchar(11)?</span> | Düzenleyen telefon numarası<span class="en">Preparer phone number</span> |
| 44 | `PREPINF_IDENNR`<span class="ty">varchar(12)?</span> | Düzenleyen T.C. kimlik numarası<span class="en">Preparer national ID number</span> |
| 45 | `PREPINF_TRDREGISNR`<span class="ty">varchar(21)?</span> | Düzenleyen ticaret sicil numarası<span class="en">Preparer trade registry number</span> |
| 46 | `PREPINF_BAGKURNR`<span class="ty">varchar(11)?</span> | Düzenleyen Bağ-Kur numarası<span class="en">Preparer Bag-Kur number</span> |
| 47 | `SENDINF_TAXIDNR`<span class="ty">varchar(12)?</span> | Beyannameyi gönderenin vergi kimlik numarası<span class="en">Declaration sender tax ID number</span> |
| 48 | `SENDINF_NAME`<span class="ty">varchar(31)?</span> | Beyannameyi gönderenin adı<span class="en">Declaration sender name</span> |
| 49 | `SENDINF_SURNAME`<span class="ty">varchar(31)?</span> | Beyannameyi gönderenin soyadı<span class="en">Declaration sender surname</span> |
| 50 | `SENDINF_EMAILADD`<span class="ty">varchar(61)?</span> | Beyannameyi gönderenin e-posta adresi<span class="en">Declaration sender e-mail address</span> |
| 51 | `SENDINF_CITYTELCD`<span class="ty">varchar(4)?</span> | Beyannameyi gönderenin telefon alan kodu<span class="en">Declaration sender phone area code</span> |
| 52 | `SENDINF_TELNR`<span class="ty">varchar(11)?</span> | Beyannameyi gönderenin telefon numarası<span class="en">Declaration sender phone number</span> |
| 53 | `SENDINF_IDENNR`<span class="ty">varchar(12)?</span> | Beyannameyi gönderenin T.C. kimlik numarası<span class="en">Declaration sender turkish ID number</span> |
| 54 | `SENDINF_TRDREGISNR`<span class="ty">varchar(21)?</span> | Beyannameyi gönderenin ticaret sicil numarası<span class="en">Declaration sender trade registry number</span> |
| 55 | `SENDINF_BAGKURNR`<span class="ty">varchar(11)?</span> | Beyannameyi gönderenin Bağ-Kur numarası<span class="en">Declaration sender Bag-Kur number</span> |
| 56 | `YMMINF_TAXIDNR`<span class="ty">varchar(12)?</span> | Yeminli mali müşavir vergi kimlik numarası<span class="en">Sworn financial advisor tax ID number</span> |
| 57 | `YMMINF_NAME`<span class="ty">varchar(31)?</span> | Yeminli mali müşavir adı<span class="en">Sworn financial advisor first name</span> |
| 58 | `YMMINF_SURNAME`<span class="ty">varchar(31)?</span> | Yeminli mali müşavir soyadı<span class="en">Sworn financial advisor last name</span> |
| 59 | `YMMINF_EMAILADD`<span class="ty">varchar(61)?</span> | Yeminli mali müşavir e-posta adresi<span class="en">Sworn financial advisor e-mail address</span> |
| 60 | `YMMINF_CITYTELCD`<span class="ty">varchar(4)?</span> | Yeminli mali müşavir telefon alan kodu<span class="en">Sworn financial advisor phone area code</span> |
| 61 | `YMMINF_TELNR`<span class="ty">varchar(11)?</span> | Yeminli mali müşavir telefon numarası<span class="en">Sworn financial advisor phone number</span> |
| 62 | `YMMINF_IDENNR`<span class="ty">varchar(12)?</span> | Yeminli mali müşavir T.C. kimlik numarası<span class="en">Sworn financial advisor national ID number</span> |
| 63 | `YMMINF_TRDREGISNR`<span class="ty">varchar(21)?</span> | Yeminli mali müşavir sicil numarası<span class="en">Sworn financial advisor registration number</span> |
| 64 | `YMMINF_BAGKURNR`<span class="ty">varchar(11)?</span> | Yeminli mali müşavir Bağ-Kur numarası<span class="en">Sworn financial advisor Bag-Kur number</span> |
| 65 | `TAXDECLCHK`<span class="ty">smallint?</span> |  |
| 66 | `TAXDECLID`<span class="ty">smallint?</span> |  |
| 67 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 68 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 69 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 70 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 71 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 72 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 73 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 74 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 75 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 76 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 77 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 78 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 79 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 80 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 81 | `OTHSERVTOT`<span class="ty">float?</span> |  |
| 82 | `WORKERCNT`<span class="ty">smallint?</span> |  |
| 83 | `ACTIVITYSUB`<span class="ty">varchar(201)?</span> | Faaliyet konusu<span class="en">Business activity</span> |
| 84 | `ACTIVITYSUB2`<span class="ty">varchar(201)?</span> | Faaliyet konusu (devamı)<span class="en">Business activity (continued)</span> |
| 85 | `PCTRIALTYP`<span class="ty">smallint?</span> |  |
| 86 | `TRANSFERSTATUS`<span class="ty">smallint?</span> |  |
| 87 | `BMAILTO`<span class="ty">varchar(251)?</span> |  |
| 88 | `BMAILCC`<span class="ty">varchar(251)?</span> |  |
| 89 | `BMAILBCC`<span class="ty">varchar(251)?</span> |  |
| 90 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 91 | `TCVRGNO`<span class="ty">varchar(201)?</span> |  |
| 92 | `PATSAHDURUM`<span class="ty">smallint?</span> |  |
| 93 | `TAXDECLRADIO`<span class="ty">smallint?</span> |  |
| 94 | `TAXDECLSGKCHK`<span class="ty">smallint?</span> |  |
| 95 | `TAXDECLAPHBCHK`<span class="ty">smallint?</span> |  |
| 96 | `TAXDECLBRANCHN`<span class="ty">varchar(11)?</span> |  |
| 97 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 98 | `TAXDECLM19`<span class="ty">smallint?</span> |  |
| 99 | `TAXDECLM20`<span class="ty">smallint?</span> |  |
| 100 | `KISTREASON`<span class="ty">smallint?</span> |  |
| 101 | `BYNTYP`<span class="ty">smallint?</span> |  |
| 102 | `KISTDT`<span class="ty">int?</span> |  |
| 103 | `TAXDECLVERS`<span class="ty">smallint?</span> | Beyanname sürümü<span class="en">Tax declaration version</span> |
| 104 | `BEGMONTH`<span class="ty">smallint?</span> | Başlangıç ayı<span class="en">Start month</span> |
| 105 | `REFNUMBER`<span class="ty">varchar(51)?</span> | Referans numarası<span class="en">Reference number</span> |
| 106 | `PENALTYACTTYPE`<span class="ty">smallint?</span> |  |
| 107 | `SPECAPVTYPE`<span class="ty">smallint?</span> |  |
| 108 | `DECLID`<span class="ty">int?</span> |  |
| 109 | `REASON`<span class="ty">varchar(256)?</span> |  |
| 110 | `NOTIFYDATE`<span class="ty">int?</span> |  |
| 111 | `SPECAPVLATE`<span class="ty">smallint?</span> |  |
| 112 | `CORRECTDECLDESC`<span class="ty">varchar(201)?</span> | Düzeltme beyannamesi açıklaması<span class="en">Corrective declaration explanation</span> |
| 113 | `CORRECTDECL`<span class="ty">smallint?</span> | Düzeltme beyannamesi<span class="en">Corrective declaration</span> |
| 114 | `SPECAPVRSRV`<span class="ty">smallint?</span> |  |
| 115 | `SPECAPVEXPL`<span class="ty">smallint?</span> |  |
| 116 | `SPECAPVVOL`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_TAXDECLHDR_I1 | evet | `LOGICALREF` |
| I021_TAXDECLHDR_I2 | evet | `TYP`, `TAXDECLNO` |
| I021_TAXDECLHDR_I3 |  | `TYP`, `BEGDT` |
