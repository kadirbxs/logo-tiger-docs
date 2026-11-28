---
hide:
  - navigation
---

# L_LDOCITEM

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_LDOCITEM</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FOLDERID`<span class="ty">int?</span> | Klasör numarası<span class="en">Folder ID</span> |
| 3 | `DOCUMENTNAME`<span class="ty">varchar(101)?</span> | Belge adı<span class="en">Document name</span> |
| 4 | `DOCUMENTDESC`<span class="ty">varchar(101)?</span> | Belge açıklaması<span class="en">Document description</span> |
| 5 | `DOCUMENTTYPE`<span class="ty">varchar(21)?</span> | Belge türü<span class="en">Document type</span> |
| 6 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| LDOCITEM_I1 | evet | `LOGICALREF` |
| LDOCITEM_I2 | evet | `FOLDERID`, `DOCUMENTNAME` |
