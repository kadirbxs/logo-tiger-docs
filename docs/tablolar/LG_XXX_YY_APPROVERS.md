---
hide:
  - navigation
---

# APPROVERS

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_APPROVERS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `APPROVALREF`<span class="ty">int?</span> | Onay referansı<span class="en">Approval reference</span> |
| 3 | `USERNAME`<span class="ty">varchar(21)?</span> | Kullanıcı adı<span class="en">User name</span> |
| 4 | `EXPLAIN`<span class="ty">varchar(251)?</span> | Açıklama<span class="en">Explanation</span> |
| 5 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 6 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 7 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 8 | `USERID`<span class="ty">int?</span> | Kullanıcı kimliği<span class="en">User ID</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_APPROVERS_I1 | evet | `LOGICALREF` |
| I021_06_APPROVERS_I2 | evet | `APPROVALREF`, `USERID` |
