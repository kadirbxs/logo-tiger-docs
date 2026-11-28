---
hide:
  - navigation
---

# L_GIBDOCLINETYPEREL

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GIBDOCLINETYPEREL</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GIBBOOKTYPE`<span class="ty">smallint?</span> |  |
| 3 | `GIBDOCTYPREF`<span class="ty">int?</span> | GİB belge türü referansı<span class="en">GIB document type reference</span> |
| 4 | `GIBLINETYPREF`<span class="ty">int?</span> | GİB satır türü referansı<span class="en">GIB line type reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GIBDOCLINETYPEREL_I1 | evet | `LOGICALREF` |
