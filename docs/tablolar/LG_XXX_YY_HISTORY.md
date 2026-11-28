---
hide:
  - navigation
---

# HISTORY

<p class="lede">Kayıt değişiklik geçmişi<span class="en">Record modification history</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_HISTORY</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TABLEID`<span class="ty">int?</span> |  |
| 3 | `DATAREF`<span class="ty">int?</span> |  |
| 4 | `MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 5 | `MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 6 | `MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 7 | `MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 8 | `MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 9 | `USERNAME`<span class="ty">varchar(21)?</span> | Kullanıcı adı<span class="en">User name</span> |
| 10 | `MODIFTXT`<span class="ty">varchar(201)?</span> | Değişiklik açıklaması<span class="en">Modification text</span> |
| 11 | `DATAGUID`<span class="ty">varchar(37)?</span> |  |
| 12 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_HISTORY_I1 | evet | `LOGICALREF` |
| I021_06_HISTORY_I2 | evet | `TABLEID`, `DATAREF`, `LOGICALREF` |
| I021_06_HISTORY_I3 |  | `MODIFIEDDATE`, `MODIFIEDHOUR`, `MODIFIEDMIN`, `MODIFIEDSEC` |
| I021_06_HISTORY_I4 |  | `DATAGUID` |
