---
hide:
  - navigation
---

# L_CAPIWEBCONN

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIWEBCONN</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 3 | `USERNAME`<span class="ty">varchar(31)?</span> | Kullanıcı adı<span class="en">User name</span> |
| 4 | `PASSWORD`<span class="ty">varchar(32)?</span> | Şifre<span class="en">Password</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIWEBCONN_I1 | evet | `LOGICALREF` |
| CAPIWEBCONN_I2 | evet | `NR` |
