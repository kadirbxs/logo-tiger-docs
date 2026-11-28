---
hide:
  - navigation
---

# L_LDOCFOLD

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_LDOCFOLD</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>2</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FOLDERNAME`<span class="ty">varchar(101)?</span> | Klasör adı<span class="en">Folder name</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| LDOCFOLD_I1 | evet | `LOGICALREF` |
| LDOCFOLD_I2 | evet | `FOLDERNAME` |
