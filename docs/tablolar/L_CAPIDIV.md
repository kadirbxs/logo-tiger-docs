---
hide:
  - navigation
---

# L_CAPIDIV

<p class="lede">İşyeri tanımları<span class="en">Branch (division) definitions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIDIV</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>127</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `NR`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division number</span> |
| 4 | `NAME`<span class="ty">varchar(61)?</span> | İşyeri adı<span class="en">Division name</span> |
| 5 | `STREET`<span class="ty">varchar(51)?</span> | Sokak<span class="en">Street</span> |
| 6 | `ROAD`<span class="ty">varchar(51)?</span> | Cadde<span class="en">Avenue</span> |
| 7 | `DOORNR`<span class="ty">varchar(51)?</span> | Kapı numarası<span class="en">Door number</span> |
| 8 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt<span class="en">District</span> |
| 9 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 10 | `COUNTRY`<span class="ty">varchar(21)?</span> | Ülke<span class="en">Country</span> |
| 11 | `ZIPCODE`<span class="ty">varchar(11)?</span> | Posta kodu<span class="en">Postal code</span> |
| 12 | `PHONE`<span class="ty">varchar(16)?</span> | Telefon<span class="en">Phone</span> |
| 13 | `FAX`<span class="ty">varchar(16)?</span> | Faks numarası<span class="en">Fax number</span> |
| 14 | `TAXOFF`<span class="ty">varchar(51)?</span> | Vergi dairesi<span class="en">Tax office</span> |
| 15 | `TAXNR`<span class="ty">varchar(21)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 16 | `SECURNR`<span class="ty">varchar(51)?</span> | SGK işyeri sicil numarası<span class="en">Social security workplace registration number</span> |
| 17 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 18 | `USEREXT`<span class="ty">int?</span> |  |
| 19 | `TAXOFFCODE`<span class="ty">varchar(25)?</span> | Vergi dairesi kodu<span class="en">Tax office code</span> |
| 20 | `CNTRYCODE`<span class="ty">varchar(5)?</span> | Ülke kodu<span class="en">Country code</span> |
| 21 | `MODDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 22 | `MODTIME`<span class="ty">int?</span> | Son değişiklik zamanı<span class="en">Last modification time</span> |
| 23 | `ISKURNR`<span class="ty">varchar(51)?</span> | İŞKUR işyeri numarası<span class="en">ISKUR (employment agency) workplace number</span> |
| 24 | `FOUNDDATE`<span class="ty">datetime?</span> | Kuruluş tarihi<span class="en">Foundation date</span> |
| 25 | `ISKURDEPT`<span class="ty">varchar(51)?</span> | İŞKUR birimi<span class="en">ISKUR (employment agency) unit</span> |
| 26 | `INDSECTOR`<span class="ty">varchar(51)?</span> |  |
| 27 | `LOGOID`<span class="ty">varchar(25)?</span> | Logo ID |
| 28 | `SGKUSERNAME`<span class="ty">varchar(33)?</span> | SGK kullanıcı adı<span class="en">SSI user name</span> |
| 29 | `SGKUSERCODE`<span class="ty">varchar(33)?</span> | SGK kullanıcı kodu<span class="en">SSI user code</span> |
| 30 | `SGKSYSPASS`<span class="ty">varchar(33)?</span> | SGK sistem şifresi<span class="en">SSI system password</span> |
| 31 | `DIVPASSWORD`<span class="ty">varchar(33)?</span> | SGK işyeri şifresi<span class="en">Social security workplace password</span> |
| 32 | `ISKURTCKNO`<span class="ty">varchar(33)?</span> | İŞKUR kullanıcısı T.C. kimlik numarası<span class="en">ISKUR (employment agency) user turkish national ID number</span> |
| 33 | `ISKURPASS`<span class="ty">varchar(33)?</span> | İŞKUR şifresi<span class="en">ISKUR (employment agency) password</span> |
| 34 | `CSGBWORKCODE`<span class="ty">varchar(6)?</span> | ÇSGB işkolu kodu<span class="en">Ministry of labour line-of-business code</span> |
| 35 | `CSGBFILENO`<span class="ty">varchar(21)?</span> | ÇSGB dosya numarası<span class="en">Ministry of labour file number</span> |
| 36 | `PASSIVE`<span class="ty">smallint?</span> | Pasif<span class="en">Passive (inactive)</span> |
| 37 | `EBOOKFIRMNAME`<span class="ty">varchar(61)?</span> | E-Defter firma adı<span class="en">E-Ledger company name</span> |
| 38 | `EBOOKFIRMTITLE`<span class="ty">varchar(51)?</span> | E-Defter firma unvanı<span class="en">E-Ledger company title</span> |
| 39 | `EBOOKCURRTYPE`<span class="ty">smallint?</span> | E-Defter döviz türü<span class="en">E-Ledger currency type</span> |
| 40 | `INTSALESADDR`<span class="ty">varchar(101)?</span> | İnternet satışı web adresi<span class="en">Internet sale web address</span> |
| 41 | `EBOOKSTARTDATE`<span class="ty">datetime?</span> | E-Defter başlangıç tarihi<span class="en">E-Ledger start date</span> |
| 42 | `EBOOKDIVNAME`<span class="ty">varchar(61)?</span> | E-Defter işyeri adı<span class="en">E-Ledger division name</span> |
| 43 | `EARCENTSEND`<span class="ty">smallint?</span> |  |
| 44 | `LASTCONTROLNO`<span class="ty">int?</span> |  |
| 45 | `LASTJOURNALNO`<span class="ty">int?</span> | Son yevmiye numarası<span class="en">Last journal number</span> |
| 46 | `LASTGLOBLINENO`<span class="ty">int?</span> |  |
| 47 | `EARCENTUSER`<span class="ty">varchar(51)?</span> | E-Arşiv entegratör kullanıcı adı<span class="en">E-Archive integrator user name</span> |
| 48 | `EARCENTPASS`<span class="ty">varchar(51)?</span> | E-Arşiv entegratör şifresi<span class="en">E-Archive integrator password</span> |
| 49 | `EARCENTDEFADDR`<span class="ty">varchar(251)?</span> | E-Arşiv entegratör varsayılan adresi<span class="en">E-Archive integrator default address</span> |
| 50 | `WEBADD`<span class="ty">varchar(41)?</span> | Web adresi<span class="en">Web address</span> |
| 51 | `EMAILADDR`<span class="ty">varchar(51)?</span> | E-posta adresi<span class="en">E-mail address</span> |
| 52 | `FIRMTYPE`<span class="ty">smallint?</span> |  |
| 53 | `USEEINV`<span class="ty">smallint?</span> | E-Fatura kullanılır<span class="en">Uses e-Invoice</span> |
| 54 | `POSTLABELCODE`<span class="ty">varchar(101)?</span> | E-Fatura posta kutusu etiketi<span class="en">E-Invoice mailbox (receiver) label</span> |
| 55 | `SENDERLABELCODE`<span class="ty">varchar(101)?</span> | Gönderici birim etiketi<span class="en">Sender unit label</span> |
| 56 | `NACECODE`<span class="ty">varchar(65)?</span> | NACE kodu<span class="en">NACE code</span> |
| 57 | `TITLE`<span class="ty">varchar(51)?</span> | İşyeri unvanı<span class="en">Division title</span> |
| 58 | `EBOOKFILENO`<span class="ty">smallint?</span> | E-Defter dosya numarası<span class="en">E-Ledger file number</span> |
| 59 | `USEEARCHIVE`<span class="ty">smallint?</span> | E-Arşiv kullanılır<span class="en">Uses e-Archive</span> |
| 60 | `USEEBOOK`<span class="ty">smallint?</span> | E-Defter kullanılır<span class="en">Uses e-Ledger</span> |
| 61 | `TRADEREGISNO`<span class="ty">varchar(21)?</span> | Ticaret sicil numarası<span class="en">Trade registry number</span> |
| 62 | `MERSISNO`<span class="ty">varchar(51)?</span> | MERSİS numarası<span class="en">MERSIS (central registry) number</span> |
| 63 | `BACKUPEBOOKS`<span class="ty">smallint?</span> |  |
| 64 | `EINVCUSTOM`<span class="ty">smallint?</span> |  |
| 65 | `CPACONTRACTDATE`<span class="ty">datetime?</span> | Mali müşavir sözleşme tarihi<span class="en">Accountant contract date</span> |
| 66 | `CPACONTRACTTYPE`<span class="ty">varchar(51)?</span> | Mali müşavir sözleşme türü<span class="en">Accountant contract type</span> |
| 67 | `CPAISEBOOKKEPTBYFIRM`<span class="ty">smallint?</span> | E-Defter firma tarafından tutulur<span class="en">E-Ledger kept by the company</span> |
| 68 | `CPACONTRACTNUMBER`<span class="ty">varchar(51)?</span> | Mali müşavir sözleşme numarası<span class="en">Accountant contract number</span> |
| 69 | `CPACONTRACTDESC`<span class="ty">varchar(51)?</span> | Mali müşavir sözleşme açıklaması<span class="en">Accountant contract description</span> |
| 70 | `CPACOUNTRY`<span class="ty">varchar(21)?</span> | Mali müşavir ülkesi<span class="en">Accountant country</span> |
| 71 | `CPACNTRYCODE`<span class="ty">varchar(5)?</span> | Mali müşavir ülke kodu<span class="en">Accountant country code</span> |
| 72 | `CPAFAXNR`<span class="ty">varchar(16)?</span> | Mali müşavir faks numarası<span class="en">Accountant fax number</span> |
| 73 | `CPAZIPCODE`<span class="ty">varchar(11)?</span> | Mali müşavir posta kodu<span class="en">Accountant postal code</span> |
| 74 | `CPAISYMMCONTRACTMADE`<span class="ty">smallint?</span> | YMM sözleşmesi yapıldı<span class="en">Certified public accountant (YMM) contract made</span> |
| 75 | `CPAYMMCONTDATE`<span class="ty">datetime?</span> | Yeminli mali müşavir sözleşme tarihi<span class="en">Sworn accountant contract date</span> |
| 76 | `CPAYMMSURNAME`<span class="ty">varchar(31)?</span> | Yeminli mali müşavir soyadı<span class="en">Sworn accountant last name</span> |
| 77 | `CPAYMMFAXNR`<span class="ty">varchar(16)?</span> | Yeminli mali müşavir faks numarası<span class="en">Sworn accountant fax number</span> |
| 78 | `CPAYMMCONTNUMBER`<span class="ty">varchar(51)?</span> | Yeminli mali müşavir sözleşme numarası<span class="en">Sworn accountant contract number</span> |
| 79 | `CPAYMMEMAIL`<span class="ty">varchar(51)?</span> | Yeminli mali müşavir e-posta adresi<span class="en">Sworn accountant e-mail address</span> |
| 80 | `CPAYMMCONTDESC`<span class="ty">varchar(51)?</span> | Yeminli mali müşavir sözleşme açıklaması<span class="en">Sworn accountant contract description</span> |
| 81 | `CPAYMMNAME`<span class="ty">varchar(31)?</span> | Yeminli mali müşavir adı<span class="en">Sworn accountant first name</span> |
| 82 | `CPAYMMPHONE`<span class="ty">varchar(16)?</span> | Yeminli mali müşavir telefon numarası<span class="en">Sworn accountant phone number</span> |
| 83 | `CPAYMMCONTTYPE`<span class="ty">varchar(51)?</span> | Yeminli mali müşavir sözleşme türü<span class="en">Sworn accountant contract type</span> |
| 84 | `CPAPASSWORDTAXDECL`<span class="ty">varchar(25)?</span> | E-Beyanname şifresi<span class="en">E-Declaration password</span> |
| 85 | `CPASURNAME`<span class="ty">varchar(31)?</span> | Mali müşavir soyadı<span class="en">Accountant last name</span> |
| 86 | `CPANAME`<span class="ty">varchar(31)?</span> | Mali müşavir adı<span class="en">Accountant first name</span> |
| 87 | `CPAROAD`<span class="ty">varchar(21)?</span> | Mali müşavir adresi (cadde)<span class="en">Accountant address (avenue)</span> |
| 88 | `CPASTREET`<span class="ty">varchar(21)?</span> | Mali müşavir adresi (sokak)<span class="en">Accountant address (street)</span> |
| 89 | `CPAIDTCNO`<span class="ty">varchar(21)?</span> | Mali müşavir T.C. kimlik numarası<span class="en">Accountant national ID number</span> |
| 90 | `TAXPAYERCODE`<span class="ty">varchar(101)?</span> |  |
| 91 | `EINVOICETYPSGK`<span class="ty">smallint?</span> | SGK fatura tipi<span class="en">Social security (SGK) invoice type</span> |
| 92 | `CPATITLE`<span class="ty">smallint?</span> |  |
| 93 | `TAXPAYERNAME`<span class="ty">varchar(101)?</span> |  |
| 94 | `CPADOORNR`<span class="ty">varchar(21)?</span> | Mali müşavir adresi (kapı numarası)<span class="en">Accountant address (door number)</span> |
| 95 | `CPAEMAIL`<span class="ty">varchar(51)?</span> | Mali müşavir e-posta adresi<span class="en">Accountant e-mail address</span> |
| 96 | `CPACHAMBNR`<span class="ty">varchar(21)?</span> | Mali müşavir oda sicil numarası<span class="en">Accountant chamber registration number</span> |
| 97 | `CPAPAROLE`<span class="ty">varchar(25)?</span> | E-Beyanname parolası<span class="en">E-Declaration passphrase</span> |
| 98 | `CPAUSERCODE`<span class="ty">varchar(25)?</span> | E-Beyanname kullanıcı kodu<span class="en">E-Declaration user code</span> |
| 99 | `CPATAXNR`<span class="ty">varchar(21)?</span> | Mali müşavir vergi numarası<span class="en">Accountant tax number</span> |
| 100 | `CPACITY`<span class="ty">varchar(21)?</span> | Mali müşavir şehri<span class="en">Accountant city</span> |
| 101 | `CPADISTRICT`<span class="ty">varchar(21)?</span> | Mali müşavir adresi (semt)<span class="en">Accountant address (district)</span> |
| 102 | `CPATAXOFF`<span class="ty">varchar(51)?</span> | Mali müşavir vergi dairesi<span class="en">Accountant tax office</span> |
| 103 | `CPAPHONE`<span class="ty">varchar(16)?</span> | Mali müşavir telefon numarası<span class="en">Accountant phone number</span> |
| 104 | `SENDERLABELCODEDESP`<span class="ty">varchar(101)?</span> | E-İrsaliye gönderici birim etiketi<span class="en">E-Despatch sender unit label</span> |
| 105 | `POSTLABELCODEDESP`<span class="ty">varchar(101)?</span> | E-İrsaliye posta kutusu etiketi<span class="en">E-Despatch mailbox (receiver) label</span> |
| 106 | `USEEDESPATCH`<span class="ty">smallint?</span> | E-İrsaliye kullanılır<span class="en">Uses e-Despatch</span> |
| 107 | `EARCHIVETYPE`<span class="ty">smallint?</span> | E-Arşiv türü<span class="en">E-Archive type</span> |
| 108 | `USEETRADESMANINV`<span class="ty">smallint?</span> | E-Serbest meslek makbuzu kullanılır<span class="en">Uses e-Self-employment receipt</span> |
| 109 | `USEEPRODUCERREC`<span class="ty">smallint?</span> | E-Müstahsil makbuzu kullanılır<span class="en">Uses e-Producer receipt</span> |
| 110 | `LOCBRANCHCODE`<span class="ty">varchar(11)?</span> |  |
| 111 | `LOCBRANCHADDRESSNR`<span class="ty">varchar(11)?</span> |  |
| 112 | `PROPERTYSTATUS`<span class="ty">smallint?</span> |  |
| 113 | `USEPAPERINV`<span class="ty">smallint?</span> |  |
| 114 | `TRADEREGCODE`<span class="ty">smallint?</span> |  |
| 115 | `LOCATIONTYPE`<span class="ty">smallint?</span> |  |
| 116 | `EMPLOYERSURNAME`<span class="ty">varchar(21)?</span> | İşveren soyadı<span class="en">Employer surname</span> |
| 117 | `EMPLOYERIDTCNO`<span class="ty">varchar(21)?</span> | İşveren T.C. kimlik numarası<span class="en">Employer turkish national ID number</span> |
| 118 | `EMPLOYEREMAIL`<span class="ty">varchar(51)?</span> | İşveren e-posta adresi<span class="en">Employer e-mail address</span> |
| 119 | `EMPLOYERNAME`<span class="ty">varchar(21)?</span> | İşveren adı<span class="en">Employer first name</span> |
| 120 | `ISCCCLIENT`<span class="ty">smallint?</span> |  |
| 121 | `USEOFFICIALFIRMTITLE`<span class="ty">smallint?</span> | Resmi unvan kullanılır<span class="en">Uses official title</span> |
| 122 | `EBOOKFIRMOFFTITLE`<span class="ty">varchar(255)?</span> | E-Defter firma resmi unvanı<span class="en">E-Ledger company official title</span> |
| 123 | `TAXPAYERGROUP`<span class="ty">smallint?</span> |  |
| 124 | `GIBTOKEN`<span class="ty">varchar(251)?</span> | GİB erişim belirteci (token)<span class="en">GIB access token</span> |
| 125 | `REGIONCODE`<span class="ty">int?</span> |  |
| 126 | `EYDEP`<span class="ty">smallint?</span> |  |
| 127 | `KOBI`<span class="ty">smallint?</span> | KOBİ<span class="en">Small and medium-sized enterprise (SME)</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIDIV_I1 | evet | `LOGICALREF` |
| CAPIDIV_I2 | evet | `FIRMNR`, `NR` |
| CAPIDIV_I3 |  | `FIRMNR`, `NAME` |
