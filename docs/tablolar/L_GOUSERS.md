---
hide:
  - navigation
---

# L_GOUSERS

<p class="lede">Kullanıcı oturum kayıtları<span class="en">User login records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GOUSERS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `USRNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 3 | `TERMNR`<span class="ty">smallint?</span> |  |
| 4 | `LLOGINDATE`<span class="ty">int?</span> | Son giriş tarihi<span class="en">Last login date</span> |
| 5 | `LLOGINTIME`<span class="ty">int?</span> | Son giriş saati<span class="en">Last login time</span> |
| 6 | `LLOGOUTDATE`<span class="ty">int?</span> | Son çıkış tarihi<span class="en">Last logout date</span> |
| 7 | `LLOGOUTTIME`<span class="ty">int?</span> | Son çıkış saati<span class="en">Last logout time</span> |
| 8 | `ABNTERMS`<span class="ty">int?</span> |  |
| 9 | `TDEFERRORS`<span class="ty">int?</span> |  |
| 10 | `APPNAME`<span class="ty">varchar(129)?</span> | Uygulama adı<span class="en">Application name</span> |
| 11 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GOUSERS_I1 |  | `USRNR`, `TERMNR`, `FIRMNR` |
| GOUSERS_I2 |  | `TERMNR`, `USRNR` |
| GOUSERS_I3 | evet | `LOGICALREF` |
