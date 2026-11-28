---
hide:
  - navigation
---

# RULEHISTORY

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_RULEHISTORY</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `APPROVALREF`<span class="ty">int?</span> | Onay referansı<span class="en">Approval reference</span> |
| 3 | `RULEREF`<span class="ty">int?</span> | Kural referansı<span class="en">Rule reference</span> |
| 4 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 5 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 6 | `ACTION_`<span class="ty">smallint?</span> |  |
| 7 | `EVENT`<span class="ty">smallint?</span> | Olay<span class="en">Event</span> |
| 8 | `DOCTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 9 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_RULEHISTORY_I1 | evet | `LOGICALREF` |
| I021_06_RULEHISTORY_I2 |  | `DOCTYPE`, `APPROVALREF` |
