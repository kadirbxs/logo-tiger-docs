---
hide:
  - navigation
---

# L_CAPIDRIGHT

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPIDRIGHT</dd></div>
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
| 6 | `ACSKEY`<span class="ty">varchar(33)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPIDRIGHT_I1 | evet | `LOGICALREF` |
| CAPIDRIGHT_I2 |  | `TYP`, `OWNER`, `ID`, `ITEM` |
