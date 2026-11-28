---
hide:
  - navigation
---

# L_USERWINPREF

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_USERWINPREF</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 3 | `FORMID`<span class="ty">smallint?</span> | Form numarası<span class="en">Form ID</span> |
| 4 | `TYP`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| USERWINPREF_I1 | evet | `LOGICALREF` |
| USERWINPREF_I2 |  | `USERNR`, `FORMID`, `TYP` |
