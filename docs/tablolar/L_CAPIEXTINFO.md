---
hide:
  - navigation
---

# L_CAPIEXTINFO

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIEXTINFO</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 3 | `TYP`<span class="ty">smallint?</span> |  |
| 4 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `DEFAULT_`<span class="ty">smallint?</span> | Varsayılan<span class="en">Default</span> |
| 6 | `USERNAME`<span class="ty">varchar(31)?</span> | Kullanıcı adı<span class="en">User name</span> |
| 7 | `PASSWORD`<span class="ty">varchar(31)?</span> | Şifre<span class="en">Password</span> |
| 8 | `SUBSCRIBER`<span class="ty">varchar(31)?</span> |  |
| 9 | `SENDERDEF`<span class="ty">varchar(51)?</span> |  |
| 10 | `COUNTRYTYPE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIEXTINFO_I1 | evet | `LOGICALREF` |
