---
hide:
  - navigation
---

# L_CAPIDMCONN

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIDMCONN</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 3 | `CONNTYPE`<span class="ty">smallint?</span> |  |
| 4 | `USERNAME`<span class="ty">varchar(31)?</span> | Kullanıcı adı<span class="en">User name</span> |
| 5 | `PASSWORD`<span class="ty">varchar(32)?</span> | Şifre<span class="en">Password</span> |
| 6 | `ROOTDIR`<span class="ty">varchar(81)?</span> | Kök dizin<span class="en">Root directory</span> |
| 7 | `WORKSPACE`<span class="ty">varchar(81)?</span> |  |
| 8 | `SAVEROOTDIR`<span class="ty">varchar(81)?</span> | Kayıt kök dizini<span class="en">Save root directory</span> |
| 9 | `BASEURL`<span class="ty">varchar(81)?</span> | Temel URL adresi<span class="en">Base URL</span> |
| 10 | `PORT`<span class="ty">varchar(31)?</span> | Port |
| 11 | `WEBLINK`<span class="ty">varchar(255)?</span> |  |
| 12 | `TYPEOFUSE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIDMCONN_I1 | evet | `LOGICALREF` |
| CAPIDMCONN_I2 | evet | `NR` |
