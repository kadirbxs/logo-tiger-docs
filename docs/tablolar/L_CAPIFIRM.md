---
hide:
  - navigation
---

# L_CAPIFIRM

<p class="lede">Firma tanımları<span class="en">Company definitions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIFIRM</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>239</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Company number</span> |
| 3 | `NAME`<span class="ty">varchar(61)?</span> | Firma adı<span class="en">Company name</span> |
| 4 | `TITLE`<span class="ty">varchar(51)?</span> | Firma unvanı<span class="en">Company title</span> |
| 5 | `STREET`<span class="ty">varchar(51)?</span> | Sokak<span class="en">Street</span> |
| 6 | `ROAD`<span class="ty">varchar(51)?</span> | Cadde<span class="en">Avenue</span> |
| 7 | `DOORNR`<span class="ty">varchar(51)?</span> | Kapı numarası<span class="en">Door number</span> |
| 8 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt<span class="en">District</span> |
| 9 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 10 | `COUNTRY`<span class="ty">varchar(21)?</span> | Ülke<span class="en">Country</span> |
| 11 | `ZIPCODE`<span class="ty">varchar(11)?</span> | Posta kodu<span class="en">Postal code</span> |
| 12 | `PHONE1`<span class="ty">varchar(16)?</span> | Telefon 1<span class="en">Phone 1</span> |
| 13 | `PHONE2`<span class="ty">varchar(16)?</span> | Telefon 2<span class="en">Phone 2</span> |
| 14 | `FAX`<span class="ty">varchar(16)?</span> | Faks numarası<span class="en">Fax number</span> |
| 15 | `TAXOFF`<span class="ty">varchar(51)?</span> | Vergi dairesi<span class="en">Tax office</span> |
| 16 | `TAXNR`<span class="ty">varchar(21)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 17 | `SECURNR`<span class="ty">varchar(51)?</span> | SGK sicil numarası<span class="en">Social security registration number</span> |
| 18 | `DIRECT`<span class="ty">varchar(81)?</span> |  |
| 19 | `CPANAME`<span class="ty">varchar(31)?</span> | Mali müşavir adı<span class="en">Accountant first name</span> |
| 20 | `CPASTREET`<span class="ty">varchar(51)?</span> | Mali müşavir adresi (sokak)<span class="en">Accountant address (street)</span> |
| 21 | `CPAROAD`<span class="ty">varchar(51)?</span> | Mali müşavir adresi (cadde)<span class="en">Accountant address (avenue)</span> |
| 22 | `CPADOORNR`<span class="ty">varchar(51)?</span> | Mali müşavir adresi (kapı numarası)<span class="en">Accountant address (door number)</span> |
| 23 | `CPADISTRICT`<span class="ty">varchar(51)?</span> | Mali müşavir adresi (semt)<span class="en">Accountant address (district)</span> |
| 24 | `CPACITY`<span class="ty">varchar(21)?</span> | Mali müşavir şehri<span class="en">Accountant city</span> |
| 25 | `CPAPHONE`<span class="ty">varchar(16)?</span> | Mali müşavir telefon numarası<span class="en">Accountant phone number</span> |
| 26 | `CPATAXOFF`<span class="ty">varchar(51)?</span> | Mali müşavir vergi dairesi<span class="en">Accountant tax office</span> |
| 27 | `CPATAXNR`<span class="ty">varchar(21)?</span> | Mali müşavir vergi numarası<span class="en">Accountant tax number</span> |
| 28 | `CPACHAMBNR`<span class="ty">varchar(21)?</span> | Mali müşavir oda sicil numarası<span class="en">Accountant chamber registration number</span> |
| 29 | `BEGMON`<span class="ty">smallint?</span> | Mali dönem başlangıç ayı<span class="en">Fiscal period start month</span> |
| 30 | `BEGDAY`<span class="ty">smallint?</span> | Mali dönem başlangıç günü<span class="en">Fiscal period start day</span> |
| 31 | `USEREXT`<span class="ty">int?</span> |  |
| 32 | `PERNR`<span class="ty">smallint?</span> |  |
| 33 | `COUNTOFLEG`<span class="ty">smallint?</span> |  |
| 34 | `CTABLE`<span class="ty">varchar(31)?</span> |  |
| 35 | `WORKDAYFLGS1`<span class="ty">smallint?</span> |  |
| 36 | `WORKDAYFLGS2`<span class="ty">smallint?</span> |  |
| 37 | `WORKDAYFLGS3`<span class="ty">smallint?</span> |  |
| 38 | `WORKDAYFLGS4`<span class="ty">smallint?</span> |  |
| 39 | `WORKDAYFLGS5`<span class="ty">smallint?</span> |  |
| 40 | `WORKDAYFLGS6`<span class="ty">smallint?</span> |  |
| 41 | `WORKDAYFLGS7`<span class="ty">smallint?</span> |  |
| 42 | `LOCALCTYP`<span class="ty">smallint?</span> | Yerel para birimi<span class="en">Local currency type</span> |
| 43 | `FIRMREPCURR`<span class="ty">smallint?</span> | Firma raporlama dövizi<span class="en">Company reporting currency</span> |
| 44 | `SEPEXCHTABLE`<span class="ty">smallint?</span> | Firmaya özel kur tablosu kullanılır<span class="en">Uses company-specific exchange rate table</span> |
| 45 | `VATROUNDMTD`<span class="ty">smallint?</span> | KDV yuvarlama yöntemi<span class="en">VAT rounding method</span> |
| 46 | `FIRMEUVATNUMBER`<span class="ty">varchar(21)?</span> | Firma AB KDV numarası<span class="en">Company EU VAT number</span> |
| 47 | `MAJVERSNR`<span class="ty">smallint?</span> | Ana sürüm numarası<span class="en">Major version number</span> |
| 48 | `MINVERSNR`<span class="ty">smallint?</span> | Alt sürüm numarası<span class="en">Minor version number</span> |
| 49 | `RELVERSNR`<span class="ty">smallint?</span> | Yayın sürüm numarası<span class="en">Release version number</span> |
| 50 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 51 | `ORGCHART`<span class="ty">int?</span> |  |
| 52 | `LOCALCALDR`<span class="ty">smallint?</span> |  |
| 53 | `FIRMLANG`<span class="ty">smallint?</span> | Firma dili<span class="en">Company language</span> |
| 54 | `TAXOFFCODE`<span class="ty">varchar(25)?</span> | Vergi dairesi kodu<span class="en">Tax office code</span> |
| 55 | `CNTRYCODE`<span class="ty">varchar(5)?</span> | Ülke kodu<span class="en">Country code</span> |
| 56 | `LONGPERIODS`<span class="ty">smallint?</span> |  |
| 57 | `LOGOID`<span class="ty">varchar(25)?</span> | Logo ID |
| 58 | `EMAILADDR`<span class="ty">varchar(31)?</span> | E-posta adresi<span class="en">E-mail address</span> |
| 59 | `WEBADDR`<span class="ty">varchar(41)?</span> | Web adresi<span class="en">Web address</span> |
| 60 | `MODDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 61 | `MODTIME`<span class="ty">int?</span> | Son değişiklik zamanı<span class="en">Last modification time</span> |
| 62 | `TRADEREGISNO`<span class="ty">varchar(21)?</span> | Ticaret sicil numarası<span class="en">Trade registry number</span> |
| 63 | `EMPLOYERNAME`<span class="ty">varchar(21)?</span> | İşveren adı<span class="en">Employer first name</span> |
| 64 | `EMPLOYERSURNAME`<span class="ty">varchar(21)?</span> | İşveren soyadı<span class="en">Employer surname</span> |
| 65 | `EMPLOYERIDTCNO`<span class="ty">varchar(21)?</span> | İşveren T.C. kimlik numarası<span class="en">Employer turkish national ID number</span> |
| 66 | `EMPLOYEREMAIL`<span class="ty">varchar(51)?</span> | İşveren e-posta adresi<span class="en">Employer e-mail address</span> |
| 67 | `FIRMYTLSTATUS`<span class="ty">smallint?</span> | Firma YTL dönüşüm durumu<span class="en">Company YTL conversion status</span> |
| 68 | `YTLSOURCEFIRM`<span class="ty">smallint?</span> | YTL dönüşümünde kaynak firma<span class="en">Source company of the YTL conversion</span> |
| 69 | `ZUSATZNO`<span class="ty">varchar(4)?</span> |  |
| 70 | `TAXOFFSTATECD`<span class="ty">varchar(13)?</span> |  |
| 71 | `TAXOFFSTATENM`<span class="ty">varchar(41)?</span> |  |
| 72 | `STATECODE`<span class="ty">varchar(13)?</span> | Eyalet kodu<span class="en">State code</span> |
| 73 | `STATENAME`<span class="ty">varchar(41)?</span> | Eyalet adı<span class="en">State name</span> |
| 74 | `CPAOCCUPATION`<span class="ty">varchar(51)?</span> | Mali müşavir mesleği<span class="en">Accountant occupation</span> |
| 75 | `CPAEXTENSION`<span class="ty">varchar(17)?</span> |  |
| 76 | `CPAEMAIL`<span class="ty">varchar(51)?</span> | Mali müşavir e-posta adresi<span class="en">Accountant e-mail address</span> |
| 77 | `CPASURNAME`<span class="ty">varchar(31)?</span> | Mali müşavir soyadı<span class="en">Accountant last name</span> |
| 78 | `CPAIDTCNO`<span class="ty">varchar(21)?</span> | Mali müşavir T.C. kimlik numarası<span class="en">Accountant national ID number</span> |
| 79 | `ACCOFFICECODE`<span class="ty">varchar(17)?</span> |  |
| 80 | `ADVANCEDPRODUCT`<span class="ty">smallint?</span> |  |
| 81 | `BAGKURNR`<span class="ty">varchar(11)?</span> | Bağ-Kur numarası<span class="en">Bag-Kur number</span> |
| 82 | `USERNAME`<span class="ty">varchar(31)?</span> | Kullanıcı adı<span class="en">User name</span> |
| 83 | `DBNAME`<span class="ty">varchar(81)?</span> | Veritabanı adı<span class="en">Database name</span> |
| 84 | `PASSWORD`<span class="ty">varchar(31)?</span> | Şifre<span class="en">Password</span> |
| 85 | `ACTAREA`<span class="ty">smallint?</span> | Faaliyet alanı<span class="en">Field of activity</span> |
| 86 | `SECTOR`<span class="ty">smallint?</span> | Sektör<span class="en">Sector</span> |
| 87 | `SRCCRITERIA`<span class="ty">varchar(51)?</span> |  |
| 88 | `CONSCODEREF`<span class="ty">int?</span> |  |
| 89 | `TCELLAPPID`<span class="ty">varchar(81)?</span> | Turkcell uygulama kimliği<span class="en">Turkcell application ID</span> |
| 90 | `TCELLAPPPW`<span class="ty">varchar(32)?</span> | Turkcell uygulama şifresi<span class="en">Turkcell application password</span> |
| 91 | `DNCNSTLEN`<span class="ty">smallint?</span> |  |
| 92 | `USESERVERDATE`<span class="ty">smallint?</span> | Sunucu tarihi kullanılır<span class="en">Uses server date</span> |
| 93 | `USECHANGELOG`<span class="ty">smallint?</span> | Değişiklik günlüğü kullanılır<span class="en">Change log enabled</span> |
| 94 | `MOBUSERNAME`<span class="ty">varchar(31)?</span> | Mobil kullanıcı adı<span class="en">Mobile user name</span> |
| 95 | `MOBPASSWORD`<span class="ty">varchar(31)?</span> | Mobil kullanıcı şifresi<span class="en">Mobile user password</span> |
| 96 | `MOBFIRMALIAS`<span class="ty">varchar(31)?</span> | Mobil firma takma adı<span class="en">Mobile company alias</span> |
| 97 | `ACCEPTEINV`<span class="ty">smallint?</span> | E-Fatura kullanıcısı<span class="en">E-Invoice user</span> |
| 98 | `EINVOICEID`<span class="ty">varchar(41)?</span> |  |
| 99 | `PROFILEID`<span class="ty">varchar(41)?</span> |  |
| 100 | `USECOMMONPARAM`<span class="ty">smallint?</span> |  |
| 101 | `PASSIVE`<span class="ty">smallint?</span> | Pasif<span class="en">Passive (inactive)</span> |
| 102 | `USERCODE`<span class="ty">varchar(25)?</span> | E-Beyanname kullanıcı kodu<span class="en">E-Declaration user code</span> |
| 103 | `PAROLE`<span class="ty">varchar(25)?</span> | E-Beyanname parolası<span class="en">E-Declaration passphrase</span> |
| 104 | `PASSWORDTAXDECL`<span class="ty">varchar(25)?</span> | E-Beyanname şifresi<span class="en">E-Declaration password</span> |
| 105 | `FIRMEMAILADDR`<span class="ty">varchar(51)?</span> | Firma e-posta adresi<span class="en">Company e-mail address</span> |
| 106 | `FIRMTYPE`<span class="ty">smallint?</span> |  |
| 107 | `NACECODE`<span class="ty">varchar(65)?</span> | NACE kodu<span class="en">NACE code</span> |
| 108 | `CPACOUNTRY`<span class="ty">varchar(21)?</span> | Mali müşavir ülkesi<span class="en">Accountant country</span> |
| 109 | `CPAZIPCODE`<span class="ty">varchar(11)?</span> | Mali müşavir posta kodu<span class="en">Accountant postal code</span> |
| 110 | `CPAFAXNR`<span class="ty">varchar(16)?</span> | Mali müşavir faks numarası<span class="en">Accountant fax number</span> |
| 111 | `CPACNTRYCODE`<span class="ty">varchar(5)?</span> | Mali müşavir ülke kodu<span class="en">Accountant country code</span> |
| 112 | `USEEBOOK`<span class="ty">smallint?</span> | E-Defter kullanılır<span class="en">Uses e-Ledger</span> |
| 113 | `CONTRACTDESC`<span class="ty">varchar(51)?</span> | Mali müşavir sözleşme açıklaması<span class="en">Accountant contract description</span> |
| 114 | `CONTRACTTYPE`<span class="ty">varchar(51)?</span> | Mali müşavir sözleşme türü<span class="en">Accountant contract type</span> |
| 115 | `CONTRACTDATE`<span class="ty">datetime?</span> | Mali müşavir sözleşme tarihi<span class="en">Accountant contract date</span> |
| 116 | `CONTRACTNUMBER`<span class="ty">varchar(51)?</span> | Mali müşavir sözleşme numarası<span class="en">Accountant contract number</span> |
| 117 | `HASHVERS`<span class="ty">varchar(51)?</span> |  |
| 118 | `TIMESTAMPUSER`<span class="ty">varchar(31)?</span> | Zaman damgası kullanıcı adı<span class="en">Timestamp user name</span> |
| 119 | `TIMESTAMPPASS`<span class="ty">varchar(31)?</span> | Zaman damgası şifresi<span class="en">Timestamp password</span> |
| 120 | `TIMESTAMPSERVER`<span class="ty">varchar(201)?</span> | Zaman damgası sunucu adresi<span class="en">Timestamp server address</span> |
| 121 | `USEPROXY`<span class="ty">smallint?</span> | Proxy sunucu kullanılır<span class="en">Uses proxy server</span> |
| 122 | `PTIMESTAMPUSER`<span class="ty">varchar(31)?</span> | Proxy sunucu kullanıcı adı<span class="en">Proxy server user name</span> |
| 123 | `PTIMESTAMPPASS`<span class="ty">varchar(31)?</span> | Proxy sunucu şifresi<span class="en">Proxy server password</span> |
| 124 | `PTIMESTAMPHOST`<span class="ty">varchar(201)?</span> | Proxy sunucu adresi<span class="en">Proxy server address</span> |
| 125 | `PTIMESTAMPPORT`<span class="ty">int?</span> | Proxy sunucu portu<span class="en">Proxy server port</span> |
| 126 | `JGPERIODNR`<span class="ty">int?</span> |  |
| 127 | `JGCOMPANYNR`<span class="ty">int?</span> |  |
| 128 | `DEDUCTLIMIT`<span class="ty">float?</span> | Tevkifat limiti<span class="en">Withholding limit</span> |
| 129 | `JGHRFIRMCODE`<span class="ty">varchar(61)?</span> |  |
| 130 | `JGPASSWORD`<span class="ty">varchar(51)?</span> |  |
| 131 | `TIMESTAMPAPPPTH`<span class="ty">varchar(201)?</span> | Zaman damgası uygulama yolu<span class="en">Timestamp application path</span> |
| 132 | `TIMESTAMPPORT`<span class="ty">int?</span> | Zaman damgası sunucu portu<span class="en">Timestamp server port</span> |
| 133 | `JGUSERNAME`<span class="ty">varchar(51)?</span> |  |
| 134 | `JGSERVERURL`<span class="ty">varchar(201)?</span> |  |
| 135 | `ISYMMCONTRACTMADE`<span class="ty">smallint?</span> | YMM sözleşmesi yapıldı<span class="en">Certified public accountant (YMM) contract made</span> |
| 136 | `YMMNAME`<span class="ty">varchar(31)?</span> | Yeminli mali müşavir adı<span class="en">Sworn financial advisor first name</span> |
| 137 | `YMMSURNAME`<span class="ty">varchar(31)?</span> | Yeminli mali müşavir soyadı<span class="en">Sworn financial advisor last name</span> |
| 138 | `ISEBOOKKEPTBYFIRM`<span class="ty">smallint?</span> | E-Defter firma tarafından tutulur<span class="en">E-Ledger kept by the company</span> |
| 139 | `EARCENTPASS`<span class="ty">varchar(51)?</span> | E-Arşiv entegratör şifresi<span class="en">E-Archive integrator password</span> |
| 140 | `EARCENTDEFADDR`<span class="ty">varchar(251)?</span> | E-Arşiv entegratör varsayılan adresi<span class="en">E-Archive integrator default address</span> |
| 141 | `CPATITLE`<span class="ty">smallint?</span> |  |
| 142 | `LASTCONTROLNO`<span class="ty">int?</span> |  |
| 143 | `LASTJOURNALNO`<span class="ty">int?</span> | Son yevmiye numarası<span class="en">Last journal number</span> |
| 144 | `LASTGLOBLINENO`<span class="ty">int?</span> |  |
| 145 | `YMMCONTNUMBER`<span class="ty">varchar(51)?</span> | Yeminli mali müşavir sözleşme numarası<span class="en">Sworn financial advisor contract number</span> |
| 146 | `YMMCONTDESC`<span class="ty">varchar(51)?</span> | Yeminli mali müşavir sözleşme açıklaması<span class="en">Sworn financial advisor contract description</span> |
| 147 | `YMMCONTTYPE`<span class="ty">varchar(51)?</span> | Yeminli mali müşavir sözleşme türü<span class="en">Sworn financial advisor contract type</span> |
| 148 | `YMMCONTDATE`<span class="ty">int?</span> | Yeminli mali müşavir sözleşme tarihi<span class="en">Sworn financial advisor contract date</span> |
| 149 | `EARCENTUSER`<span class="ty">varchar(51)?</span> | E-Arşiv entegratör kullanıcı adı<span class="en">E-Archive integrator user name</span> |
| 150 | `MERSISNO`<span class="ty">varchar(51)?</span> | MERSİS numarası<span class="en">MERSIS (central registry) number</span> |
| 151 | `OFFICALTITLE`<span class="ty">varchar(255)?</span> | Resmi unvan<span class="en">Official title</span> |
| 152 | `USEEARCHIVE`<span class="ty">smallint?</span> | E-Arşiv kullanılır<span class="en">Uses e-Archive</span> |
| 153 | `EBOOKCONTTYPE`<span class="ty">smallint?</span> |  |
| 154 | `POSTLABELCODE`<span class="ty">varchar(101)?</span> | E-Fatura posta kutusu etiketi<span class="en">E-Invoice mailbox (receiver) label</span> |
| 155 | `SENDERLABELCODE`<span class="ty">varchar(101)?</span> | Gönderici birim etiketi<span class="en">Sender unit label</span> |
| 156 | `EINVCONTTYPE`<span class="ty">smallint?</span> |  |
| 157 | `EBOOKSTARTDATE`<span class="ty">datetime?</span> | E-Defter başlangıç tarihi<span class="en">E-Ledger start date</span> |
| 158 | `EBOOKCURRTYPE`<span class="ty">smallint?</span> | E-Defter döviz türü<span class="en">E-Ledger currency type</span> |
| 159 | `EARCENTSEND`<span class="ty">smallint?</span> |  |
| 160 | `FAXEMAILADDR`<span class="ty">varchar(51)?</span> | Faks e-posta adresi<span class="en">Fax e-mail address</span> |
| 161 | `INTSALESADDR`<span class="ty">varchar(101)?</span> | İnternet satışı web adresi<span class="en">Internet sale web address</span> |
| 162 | `FAXUSERNAME`<span class="ty">varchar(51)?</span> | Faks servisi kullanıcı adı<span class="en">Fax service user name</span> |
| 163 | `FAXUSERKEY`<span class="ty">varchar(51)?</span> | Faks servisi kullanıcı anahtarı<span class="en">Fax service user key</span> |
| 164 | `BACKUPEBOOKS`<span class="ty">smallint?</span> |  |
| 165 | `EINVCUSTOM`<span class="ty">smallint?</span> |  |
| 166 | `EINVOICETYPSGK`<span class="ty">smallint?</span> | SGK fatura tipi<span class="en">Social security (SGK) invoice type</span> |
| 167 | `TAXPAYERCODE`<span class="ty">varchar(101)?</span> |  |
| 168 | `TAXPAYERNAME`<span class="ty">varchar(101)?</span> |  |
| 169 | `YMMPHONE`<span class="ty">varchar(16)?</span> | Yeminli mali müşavir telefon numarası<span class="en">Sworn financial advisor phone number</span> |
| 170 | `YMMFAXNR`<span class="ty">varchar(16)?</span> | Yeminli mali müşavir faks numarası<span class="en">Sworn financial advisor fax number</span> |
| 171 | `YMMEMAIL`<span class="ty">varchar(51)?</span> | Yeminli mali müşavir e-posta adresi<span class="en">Sworn financial advisor e-mail address</span> |
| 172 | `USEEDESPATCH`<span class="ty">smallint?</span> | E-İrsaliye kullanılır<span class="en">Uses e-Despatch</span> |
| 173 | `POSTLABELCODEDESP`<span class="ty">varchar(101)?</span> | E-İrsaliye posta kutusu etiketi<span class="en">E-Despatch mailbox (receiver) label</span> |
| 174 | `SENDERLABELCODEDESP`<span class="ty">varchar(101)?</span> | E-İrsaliye gönderici birim etiketi<span class="en">E-Despatch sender unit label</span> |
| 175 | `YMMCHAMBNR`<span class="ty">varchar(21)?</span> | Yeminli mali müşavir oda sicil numarası<span class="en">Sworn financial advisor chamber registration number</span> |
| 176 | `YMMTCNO`<span class="ty">varchar(21)?</span> | Yeminli mali müşavir T.C. kimlik numarası<span class="en">Sworn financial advisor national ID number</span> |
| 177 | `YMMTAXNR`<span class="ty">varchar(21)?</span> | Yeminli mali müşavir vergi numarası<span class="en">Sworn financial advisor tax number</span> |
| 178 | `SHAALGORITHM`<span class="ty">smallint?</span> |  |
| 179 | `LIQUIDATIONTYP`<span class="ty">smallint?</span> | Tasfiye türü<span class="en">Liquidation type</span> |
| 180 | `GETCPAFROMDIV`<span class="ty">smallint?</span> | Mali müşavir bilgileri işyerinden alınır<span class="en">Accountant information taken from the division</span> |
| 181 | `LIQUIDATEDFIRM`<span class="ty">smallint?</span> | Tasfiye edilmiş firma<span class="en">Liquidated company</span> |
| 182 | `LIQUIDATINGDATE`<span class="ty">int?</span> | Tasfiye tarihi<span class="en">Liquidation date</span> |
| 183 | `USEETRADESMANINV`<span class="ty">smallint?</span> | E-Serbest meslek makbuzu kullanılır<span class="en">Uses e-Self-employment receipt</span> |
| 184 | `USEEPRODUCERREC`<span class="ty">smallint?</span> | E-Müstahsil makbuzu kullanılır<span class="en">Uses e-Producer receipt</span> |
| 185 | `CPAKDSPASSWORD`<span class="ty">varchar(51)?</span> |  |
| 186 | `CPAUSERNAME`<span class="ty">varchar(51)?</span> |  |
| 187 | `EMUTENTSEND`<span class="ty">smallint?</span> |  |
| 188 | `PASSWORDTAXDECL2`<span class="ty">varchar(25)?</span> |  |
| 189 | `EMUTENTUSER`<span class="ty">varchar(51)?</span> | E-Mutabakat entegratör kullanıcı adı<span class="en">E-Reconciliation integrator user name</span> |
| 190 | `EMUTENTDEFADDR`<span class="ty">varchar(251)?</span> | E-Mutabakat entegratör varsayılan adresi<span class="en">E-Reconciliation integrator default address</span> |
| 191 | `EMUTENTPASS`<span class="ty">varchar(51)?</span> | E-Mutabakat entegratör şifresi<span class="en">E-Reconciliation integrator password</span> |
| 192 | `CPATCKN`<span class="ty">smallint?</span> |  |
| 193 | `USEPAPERINV`<span class="ty">smallint?</span> |  |
| 194 | `SHPAGNCOD`<span class="ty">varchar(13)?</span> | Taşıyıcı kodu<span class="en">Shipping agent code</span> |
| 195 | `PAROLE2`<span class="ty">varchar(25)?</span> |  |
| 196 | `USERCODE2`<span class="ty">varchar(25)?</span> |  |
| 197 | `MMGIBCLIENTID`<span class="ty">varchar(21)?</span> |  |
| 198 | `MMGIBBOOKINTEG`<span class="ty">smallint?</span> |  |
| 199 | `WEBNAVISVCURL`<span class="ty">varchar(201)?</span> |  |
| 200 | `MMGIBBOOKTYPE`<span class="ty">smallint?</span> |  |
| 201 | `GETWHREXCHCUR`<span class="ty">smallint?</span> |  |
| 202 | `EXCHCURRTYPE`<span class="ty">smallint?</span> |  |
| 203 | `ISCCCLIENT`<span class="ty">smallint?</span> |  |
| 204 | `ETURMOBTOKEN`<span class="ty">varchar(251)?</span> |  |
| 205 | `EMAILSERVERADDR`<span class="ty">varchar(255)?</span> | E-posta sunucu adresi<span class="en">E-mail server address</span> |
| 206 | `EMAILADDRSMTP`<span class="ty">varchar(255)?</span> | SMTP e-posta adresi<span class="en">SMTP e-mail address</span> |
| 207 | `ORDCOMMITMENT`<span class="ty">smallint?</span> |  |
| 208 | `CARGOUSERNAME`<span class="ty">varchar(256)?</span> | Kargo entegrasyonu kullanıcı adı<span class="en">Cargo integration user name</span> |
| 209 | `CARGOPASSWORD`<span class="ty">varchar(256)?</span> | Kargo entegrasyonu şifresi<span class="en">Cargo integration password</span> |
| 210 | `EMAILUSERNAME`<span class="ty">varchar(255)?</span> | E-posta kullanıcı adı<span class="en">E-mail user name</span> |
| 211 | `SSLTYPE`<span class="ty">smallint?</span> | SSL türü<span class="en">SSL type</span> |
| 212 | `USEFIRMEMAIL`<span class="ty">smallint?</span> |  |
| 213 | `USETLS`<span class="ty">smallint?</span> | TLS kullanılır<span class="en">Uses TLS</span> |
| 214 | `EMAILPASS`<span class="ty">varchar(255)?</span> | E-posta şifresi<span class="en">E-mail password</span> |
| 215 | `EMAILSERVERPORT`<span class="ty">int?</span> | E-posta sunucu portu<span class="en">E-mail server port</span> |
| 216 | `UETDSDEFADDR`<span class="ty">varchar(251)?</span> | U-ETDS varsayılan adresi<span class="en">U-ETDS default address</span> |
| 217 | `MMGIBWORKTYPE`<span class="ty">smallint?</span> |  |
| 218 | `UETDSPASS`<span class="ty">varchar(51)?</span> | U-ETDS şifresi<span class="en">U-ETDS password</span> |
| 219 | `UETDSUSER`<span class="ty">smallint?</span> |  |
| 220 | `UETDSUSERNAME`<span class="ty">varchar(51)?</span> | U-ETDS kullanıcı adı<span class="en">U-ETDS user name</span> |
| 221 | `PAYERUSERNAME`<span class="ty">varchar(256)?</span> |  |
| 222 | `FLOWADDR`<span class="ty">varchar(256)?</span> |  |
| 223 | `USEOFFICIALFIRMTITLE`<span class="ty">smallint?</span> | Resmi unvan kullanılır<span class="en">Uses official title</span> |
| 224 | `ESVCENTAPIKEY`<span class="ty">varchar(51)?</span> |  |
| 225 | `PAYERPASSWORD`<span class="ty">varchar(256)?</span> |  |
| 226 | `PAYERWHNR`<span class="ty">smallint?</span> |  |
| 227 | `B2BUSERNAME2`<span class="ty">varchar(1)?</span> |  |
| 228 | `B2BPASSWORD1`<span class="ty">varchar(255)?</span> |  |
| 229 | `B2BPASSWORD2`<span class="ty">varchar(1)?</span> |  |
| 230 | `B2BADDRESS1`<span class="ty">varchar(255)?</span> |  |
| 231 | `B2BADDRESS2`<span class="ty">varchar(1)?</span> |  |
| 232 | `B2BUSERNAME1`<span class="ty">varchar(255)?</span> |  |
| 233 | `GIBTOKEN`<span class="ty">varchar(251)?</span> | GİB erişim belirteci (token)<span class="en">GIB access token</span> |
| 234 | `TAXPAYERGROUP`<span class="ty">smallint?</span> |  |
| 235 | `AITOKEN`<span class="ty">varchar(255)?</span> |  |
| 236 | `PAASTENANTID`<span class="ty">varchar(255)?</span> |  |
| 237 | `PAASCOMPANYID`<span class="ty">varchar(255)?</span> |  |
| 238 | `KOBI`<span class="ty">smallint?</span> | KOBİ<span class="en">Small and medium-sized enterprise (SME)</span> |
| 239 | `EYDEP`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIFIRM_I1 | evet | `LOGICALREF` |
| CAPIFIRM_I2 | evet | `NR` |
| CAPIFIRM_I3 |  | `NAME` |
