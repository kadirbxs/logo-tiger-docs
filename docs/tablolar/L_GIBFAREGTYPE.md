---
hide:
  - navigation
---

# L_GIBFAREGTYPE

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GIBFAREGTYPE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GIBCODE`<span class="ty">varchar(21)?</span> | GİB kodu<span class="en">Revenue administration (GIB) code</span> |
| 3 | `NOTIFNO`<span class="ty">varchar(21)?</span> |  |
| 4 | `ITEMNO`<span class="ty">varchar(21)?</span> |  |
| 5 | `GIBDEF`<span class="ty">varchar(256)?</span> | GİB açıklaması<span class="en">Revenue administration (GIB) description</span> |
| 6 | `RATE`<span class="ty">float?</span> | Oran<span class="en">Rate</span> |
| 7 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GIBFAREGTYPE_I1 | evet | `LOGICALREF` |
