---
hide:
  - navigation
---

# COLLECTOFFER

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_COLLECTOFFER</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CMDREF`<span class="ty">int?</span> |  |
| 3 | `CLREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 4 | `CLCODE`<span class="ty">varchar(17)?</span> | Cari hesap kodu<span class="en">Account code</span> |
| 5 | `CLDEFINITION`<span class="ty">varchar(201)?</span> | Cari hesap unvanı<span class="en">Account title</span> |
| 6 | `CLEMAILADDR`<span class="ty">varchar(251)?</span> | Cari hesap e-posta adresi<span class="en">Account e-mail address</span> |
| 7 | `PROCESSINSTANCEID`<span class="ty">varchar(251)?</span> |  |
| 8 | `SENDINGSTATUS`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_COLLECTOFFER_I1 | evet | `LOGICALREF` |
