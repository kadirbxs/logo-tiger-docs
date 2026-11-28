---
hide:
  - navigation
---

# L_USERSDEF

<p class="lede">Kullanıcı varsayılan firma/işyeri/ambar tanımları<span class="en">User default company/branch/warehouse settings</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_USERSDEF</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 3 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 4 | `DIVNR`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 5 | `DEPTNR`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 6 | `FACTNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 7 | `WHNR`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 8 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| USERSDEF_I1 | evet | `LOGICALREF` |
