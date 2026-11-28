---
hide:
  - navigation
---

# L_TEXTFAV

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_TEXTFAV</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INFO`<span class="ty">varchar(201)?</span> |  |
| 3 | `USERNR`<span class="ty">int?</span> | Kullanıcı numarası<span class="en">User number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| TEXTFAV_I1 | evet | `LOGICALREF` |
