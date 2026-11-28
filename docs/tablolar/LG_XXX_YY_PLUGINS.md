---
hide:
  - navigation
---

# PLUGINS

<p class="lede">Eklentiler<span class="en">Plug-ins</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PLUGINS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INUSE`<span class="ty">smallint?</span> | Kullanımda<span class="en">In use</span> |
| 3 | `PLGID`<span class="ty">smallint?</span> | Eklenti numarası<span class="en">Plug-in ID</span> |
| 4 | `PLGNAME`<span class="ty">varchar(25)?</span> | Eklenti adı<span class="en">Plug-in name</span> |
| 5 | `DESCRIPTION`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 6 | `VERSION`<span class="ty">varchar(11)?</span> | Sürüm<span class="en">Version</span> |
| 7 | `AUTHOR`<span class="ty">varchar(25)?</span> | Yazar<span class="en">Author</span> |
| 8 | `LIBNAME`<span class="ty">varchar(25)?</span> | Kütüphane adı<span class="en">Library name</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PLUGINS_I1 | evet | `LOGICALREF` |
| I021_06_PLUGINS_I2 | evet | `PLGID` |
