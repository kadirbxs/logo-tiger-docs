---
hide:
  - navigation
---

# L_CAPISIGN

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPISIGN</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>39</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SIGN`<span class="ty">varchar(51)?</span> |  |
| 3 | `VERS`<span class="ty">int?</span> |  |
| 4 | `KEY1`<span class="ty">smallint?</span> |  |
| 5 | `KEY2`<span class="ty">smallint?</span> |  |
| 6 | `KEY3`<span class="ty">smallint?</span> |  |
| 7 | `KEY4`<span class="ty">smallint?</span> |  |
| 8 | `WEBACC`<span class="ty">varchar(31)?</span> |  |
| 9 | `WEBSERVER`<span class="ty">varchar(255)?</span> |  |
| 10 | `MTYPE`<span class="ty">smallint?</span> |  |
| 11 | `OTHERPRGPATH`<span class="ty">varchar(81)?</span> |  |
| 12 | `ESLIBRARY`<span class="ty">smallint?</span> |  |
| 13 | `NOTUSEHINT`<span class="ty">smallint?</span> |  |
| 14 | `USESITEBTERM`<span class="ty">smallint?</span> |  |
| 15 | `LCONNUSER`<span class="ty">varchar(31)?</span> |  |
| 16 | `LCONNUSERPASS`<span class="ty">varchar(32)?</span> |  |
| 17 | `WEBLINK`<span class="ty">varchar(255)?</span> |  |
| 18 | `EMAILSERVERADDR`<span class="ty">varchar(255)?</span> | E-posta sunucu adresi<span class="en">E-mail server address</span> |
| 19 | `EMAILADDR`<span class="ty">varchar(255)?</span> | E-posta adresi<span class="en">E-mail address</span> |
| 20 | `EMAILUSERNAME`<span class="ty">varchar(255)?</span> | E-posta kullanıcı adı<span class="en">E-mail user name</span> |
| 21 | `EMAILPASS`<span class="ty">varchar(255)?</span> | E-posta şifresi<span class="en">E-mail password</span> |
| 22 | `EMAILSERVERPORT`<span class="ty">int?</span> | E-posta sunucu portu<span class="en">E-mail server port</span> |
| 23 | `USETLS`<span class="ty">smallint?</span> | TLS kullanılır<span class="en">Uses TLS</span> |
| 24 | `SSLTYPE`<span class="ty">smallint?</span> |  |
| 25 | `LDBBACKUPWEBSRVURL`<span class="ty">varchar(201)?</span> |  |
| 26 | `LDBBACKUPEXECAVREG`<span class="ty">smallint?</span> |  |
| 27 | `LDBBACKUPREPORTLINK`<span class="ty">varchar(201)?</span> |  |
| 28 | `MAXDOPNR`<span class="ty">smallint?</span> |  |
| 29 | `TIGERHR`<span class="ty">smallint?</span> |  |
| 30 | `LDBBACKUPDATASETNAME`<span class="ty">varchar(201)?</span> |  |
| 31 | `LDBBACKUPUSERPASS`<span class="ty">varchar(32)?</span> |  |
| 32 | `LDBBACKUPUSER`<span class="ty">varchar(201)?</span> |  |
| 33 | `LDBBACKUPDOMAIN`<span class="ty">varchar(201)?</span> |  |
| 34 | `LDBBACKUPDATASETID`<span class="ty">varchar(201)?</span> |  |
| 35 | `LDBBACKUPDOMAINIP`<span class="ty">varchar(51)?</span> |  |
| 36 | `TIGERHRABSENCE`<span class="ty">smallint?</span> |  |
| 37 | `LICCHECKDATE`<span class="ty">datetime?</span> | Lisans kontrol tarihi<span class="en">License check date</span> |
| 38 | `EBEYANNAMEVERS`<span class="ty">int?</span> | E-Beyanname sürümü<span class="en">E-Declaration version</span> |
| 39 | `EBOOKVERS`<span class="ty">int?</span> | E-Defter sürümü<span class="en">E-Ledger version</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPISIGN_I1 | evet | `LOGICALREF` |
