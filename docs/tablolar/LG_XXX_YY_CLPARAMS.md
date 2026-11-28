---
hide:
  - navigation
---

# CLPARAMS

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CLPARAMS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CLREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 3 | `HEADERREF`<span class="ty">int?</span> | Parametre başlığı referansı<span class="en">Parameter header reference</span> |
| 4 | `PARAMTYPE`<span class="ty">smallint?</span> |  |
| 5 | `PARAMNR`<span class="ty">smallint?</span> |  |
| 6 | `PARAMVAL1`<span class="ty">int?</span> |  |
| 7 | `PARAMSTR1`<span class="ty">varchar(51)?</span> |  |
| 8 | `PARAMSTR2`<span class="ty">varchar(201)?</span> |  |
| 9 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CLPARAMS_I1 | evet | `LOGICALREF` |
| I021_06_CLPARAMS_I2 |  | `CLREF`, `HEADERREF` |
