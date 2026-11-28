---
hide:
  - navigation
---

# L_GIBSUBRECTYPE

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GIBSUBRECTYPE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GIBCODE`<span class="ty">varchar(21)?</span> | GİB kodu<span class="en">Revenue administration (GIB) code</span> |
| 3 | `GIBDEF`<span class="ty">varchar(256)?</span> | GİB açıklaması<span class="en">Revenue administration (GIB) description</span> |
| 4 | `FCTYPE`<span class="ty">smallint?</span> |  |
| 5 | `RECGIBCODE`<span class="ty">varchar(21)?</span> |  |
| 6 | `GIBID`<span class="ty">varchar(31)?</span> |  |
| 7 | `GIBCLIENTID`<span class="ty">varchar(21)?</span> |  |
| 8 | `GIBRECTYPREF`<span class="ty">int?</span> | GİB kayıt türü referansı<span class="en">GIB record type reference</span> |
| 9 | `GIBUPDATE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GIBSUBRECTYPE_I1 | evet | `LOGICALREF` |
