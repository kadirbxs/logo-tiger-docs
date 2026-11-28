---
hide:
  - navigation
---

# L_CAPIRIGHT

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIRIGHT</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TYP`<span class="ty">smallint?</span> |  |
| 3 | `OWNER`<span class="ty">smallint?</span> |  |
| 4 | `ID`<span class="ty">smallint?</span> |  |
| 5 | `ITEM`<span class="ty">smallint?</span> |  |
| 6 | `RIGHTS`<span class="ty">image?</span> | Yetki bilgileri<span class="en">Rights data</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIRIGHT_I1 | evet | `LOGICALREF` |
| CAPIRIGHT_I2 | evet | `TYP`, `OWNER`, `ID`, `ITEM` |
