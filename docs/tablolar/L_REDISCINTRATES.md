---
hide:
  - navigation
---

# L_REDISCINTRATES

<p class="lede">Reeskont faiz oranları<span class="en">Rediscount interest rates</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_REDISCINTRATES</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CRTYPE`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 3 | `RATEDATE`<span class="ty">datetime?</span> | Oran tarihi<span class="en">Rate date</span> |
| 4 | `RATE`<span class="ty">float?</span> | Oran<span class="en">Rate</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| REDISCINTRATES_I1 | evet | `LOGICALREF` |
| REDISCINTRATES_I2 | evet | `CRTYPE`, `RATEDATE` |
