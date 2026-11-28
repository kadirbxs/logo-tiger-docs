---
hide:
  - navigation
---

# L_GIBDOCTYPE

<p class="lede">GİB belge türleri<span class="en">Revenue Administration (GIB) document types</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GIBDOCTYPE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GIBCODE`<span class="ty">varchar(21)?</span> | GİB kodu<span class="en">Revenue administration (GIB) code</span> |
| 3 | `GIBDEF`<span class="ty">varchar(101)?</span> | GİB açıklaması<span class="en">Revenue administration (GIB) description</span> |
| 4 | `SIMPLEMETHOD`<span class="ty">smallint?</span> |  |
| 5 | `IDACCOUNT`<span class="ty">smallint?</span> |  |
| 6 | `SELFEMP`<span class="ty">smallint?</span> |  |
| 7 | `FCTYPE`<span class="ty">smallint?</span> |  |
| 8 | `SERIALREQUIRED`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GIBDOCTYPE_I1 | evet | `LOGICALREF` |
