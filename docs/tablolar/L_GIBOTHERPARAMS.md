---
hide:
  - navigation
---

# L_GIBOTHERPARAMS

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GIBOTHERPARAMS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GIBCODE`<span class="ty">varchar(21)?</span> | GİB kodu<span class="en">Revenue administration (GIB) code</span> |
| 3 | `GIBDEF`<span class="ty">varchar(256)?</span> | GİB açıklaması<span class="en">Revenue administration (GIB) description</span> |
| 4 | `FCTYPE`<span class="ty">smallint?</span> |  |
| 5 | `RATE`<span class="ty">float?</span> | Oran<span class="en">Rate</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GIBOTHERPARAMS_I1 | evet | `LOGICALREF` |
