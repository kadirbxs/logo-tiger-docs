---
hide:
  - navigation
---

# L_CAPIPROG

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIPROG</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>16</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 3 | `PROGID`<span class="ty">smallint?</span> |  |
| 4 | `SERIAL`<span class="ty">int?</span> |  |
| 5 | `VERSION`<span class="ty">smallint?</span> | Sürüm<span class="en">Version</span> |
| 6 | `KEYCHG`<span class="ty">smallint?</span> |  |
| 7 | `KEYPERD`<span class="ty">smallint?</span> |  |
| 8 | `KEYWARN`<span class="ty">smallint?</span> |  |
| 9 | `MINKEYLEN`<span class="ty">smallint?</span> | Asgari şifre uzunluğu<span class="en">Minimum password length</span> |
| 10 | `MINALPHALEN`<span class="ty">smallint?</span> | Şifrede bulunması gereken asgari harf sayısı<span class="en">Minimum number of letters in password</span> |
| 11 | `MINNUMLEN`<span class="ty">smallint?</span> | Şifrede bulunması gereken asgari rakam sayısı<span class="en">Minimum number of digits in password</span> |
| 12 | `LASTKEYUSE`<span class="ty">smallint?</span> |  |
| 13 | `TYP`<span class="ty">smallint?</span> |  |
| 14 | `MAXFAILEDLOGINS`<span class="ty">smallint?</span> | İzin verilen azami hatalı giriş denemesi sayısı<span class="en">Maximum number of failed login attempts</span> |
| 15 | `FORCEUPLOWERCASE`<span class="ty">smallint?</span> |  |
| 16 | `SUPERVISORCHK`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIPROG_I1 | evet | `LOGICALREF` |
| CAPIPROG_I2 | evet | `PROGID`, `TYP` |
